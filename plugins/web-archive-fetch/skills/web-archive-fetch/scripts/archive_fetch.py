#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.45,<2"]
# ///
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Paweł Wilk
"""
archive_fetch.py — pobieranie i crawlowanie zasobów WWW w przeglądarce
z archiwizacją każdej kopii oraz sidecarem JSON.

Kontrakt
--------
Wejście:  jeden lub więcej URL-i (http/https) + opcje CLI (zob. --help).
Efekt:    każdy pobrany zasób trafia do
              <root>/<host>[_<port>]/<segmenty ścieżki>/<nazwa>
          a obok niego powstaje sidecar
              <nazwa>-<sha256 zawartości>
          z metadanymi w JSON (schemat "web-archive-sidecar/1").
Wyjście:  na stdout po jednej linii JSON na zdarzenie
          ({"event": "saved" | "exported" | "skipped" | "error" | "human_review" | "awaiting_human", ...}); diagnostyka na stderr.
Kod wyjścia: 0 — wszystkie URL-e startowe pobrane i zapisane;
             1 — choć jeden URL startowy lub zapis (w tym eksport) zakończył się błędem;
             2 — błąd użycia.

Inwarianty
----------
* URL-e są używane dokładnie w podanej postaci: skrypt nigdy nie dodaje
  parametrów śledzących (utm_*, ref itp.) ani ich nie usuwa.
* Zawartość zapisywana jest bajt w bajt tak, jak zwrócił ją serwer
  (po zdjęciu Content-Encoding); SHA-256 liczone jest z tych bajtów.
* Nic nie jest nadpisywane bezśladowo: inna treść pod tą samą ścieżką
  przenosi poprzednią wersję do .versions/<nazwa>/<sha256>, a ponowne
  pobranie identycznej treści dopisuje poprzedni rekord do previous_fetches.
* Zapisy są atomowe (plik tymczasowy + rename).
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import math
from contextlib import contextmanager
import os
import re
import sys
import tempfile
import time
from collections import deque
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qsl, urldefrag, urljoin, urlsplit
from urllib.robotparser import RobotFileParser

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import sync_playwright

SCHEMA = "web-archive-sidecar/1"
DEFAULT_PORTS = {"http": 80, "https": 443}
# 255 (limit nazwy pliku) - 1 ("-") - 64 (hex SHA-256) - 6 (".@file") - zapas
MAX_NAME_BYTES = 180
VERSIONS_DIR = ".versions"
REDACTED_HEADERS = frozenset({"set-cookie"})
HTML_TYPES = frozenset({"text/html", "application/xhtml+xml"})

# ---------------------------------------------------------------------------
# Warstwa 1: czyste funkcje — mapowanie URL → ścieżka, czas, nagłówki, HTML
# ---------------------------------------------------------------------------

_UNSAFE = re.compile(r"[^A-Za-z0-9._~%!$&'()+,;=\-]")


def _pct(match: re.Match) -> str:
    return "".join(f"%{b:02X}" for b in match.group(0).encode("utf-8"))


def _fit(name: str, limit: int = MAX_NAME_BYTES) -> str:
    """Skraca zbyt długą nazwę, doklejając skrót SHA-256 pełnej nazwy."""
    if len(name.encode("utf-8")) <= limit:
        return name
    return name[: limit - 17] + "~" + hashlib.sha256(name.encode()).hexdigest()[:16]


# Nazwy zarezerwowane w Windows (także z dowolnym rozszerzeniem, bez względu na wielkość liter).
_WIN_RESERVED = re.compile(r"^(CON|PRN|AUX|NUL|COM[0-9¹²³]|LPT[0-9¹²³]|CONIN\$|CONOUT\$)(\.|$)", re.I)


def sanitize_segment(segment: str) -> str:
    """Segment ścieżki → nazwa pliku/katalogu przenośna między macOS, Linuksem i Windows.

    * znaki spoza zbioru bezpiecznego (w tym < > : " / \\ | ? * i spacja) są
      kodowane procentowo (UTF-8); istniejące sekwencje %XX zostają — wynik jest ASCII;
    * wiodąca kropka → %2E (brak plików ukrytych, brak kolizji z .versions);
    * końcowa kropka → %2E (Windows po cichu ją obcina);
    * nazwy zarezerwowane Windows (CON, NUL, COM1…) → pierwsza litera jako %XX.
    """
    s = _UNSAFE.sub(_pct, segment)
    if s.startswith("."):
        s = "%2E" + s[1:]
    if s.endswith("."):
        s = s[:-1] + "%2E"
    if _WIN_RESERVED.match(s):
        s = f"%{ord(s[0]):02X}" + s[1:]
    return _fit(s)


def is_html(content_type: str | None) -> bool:
    return (content_type or "").split(";")[0].strip().lower() in HTML_TYPES


def check_content(headers: dict, status: int, body: bytes) -> None:
    """Reject clear MIME conflicts before publishing either copy. Not a file parser."""
    if status in (204, 205, 304):
        return
    mime = headers.get("content-type", "").partition(";")[0].strip().lower()
    if status == 206 and not headers.get("content-range", "").startswith("bytes 0-"):
        return  # The signature need not occur in a later byte range.
    prefix = body[:1024].removeprefix(b"\xef\xbb\xbf").lstrip()
    html = re.match(rb"<(?:!doctype\s+html|html|head|body|embed|iframe)\b", prefix, re.I)
    signatures = {
        "application/pdf": b"%PDF-", "application/x-pdf": b"%PDF-",
        "image/png": b"\x89PNG\r\n\x1a\n", "image/jpeg": b"\xff\xd8\xff",
        "image/gif": (b"GIF87a", b"GIF89a"), "image/tiff": (b"II*\0", b"MM\0*"),
        "application/zip": (b"PK\x03\x04", b"PK\x05\x06", b"PK\x07\x08"),
        "application/postscript": b"%!",
    }
    signature = signatures.get(mime)
    if mime.startswith(("application/vnd.openxmlformats-officedocument.",
                        "application/vnd.oasis.opendocument.")):
        signature = signatures["application/zip"]
    if signature and not prefix.startswith(signature):
        raise ValueError(f"content-type mismatch: missing {mime} signature")
    if html and (mime.startswith(("image/", "audio/", "video/", "font/")) or
                 (mime.startswith("application/") and mime not in HTML_TYPES and
                  mime not in {"application/xml", "application/octet-stream"} and
                  not mime.endswith("+xml"))):
        raise ValueError(f"content-type mismatch: HTML received for {mime}")


def host_dir(url: str) -> str:
    p = urlsplit(url)
    host = (p.hostname or "_nohost").lower().replace(":", "_")  # IPv6
    if p.port and p.port != DEFAULT_PORTS.get(p.scheme):
        host = f"{host}_{p.port}"
    return sanitize_segment(host)


def local_parts(url: str, content_type: str | None) -> list[str]:
    """URL → [host, katalog…, nazwa]. Fragment (#…) jest pomijany.

    Pusta nazwa (ścieżka kończąca się '/') → 'index.html' dla HTML, inaczej
    'index'. Query string jest doklejany do nazwy jako '%3F<query>'.
    Puste segmenty ('//') są pomijane.
    """
    p = urlsplit(url)
    segments = p.path.split("/") if p.path else [""]
    dirs = [sanitize_segment(s) for s in segments[1:-1] if s]
    base = segments[-1] or ("index.html" if is_html(content_type) else "index")
    if p.query:
        base = f"{base}?{p.query}"
    return [host_dir(url), *dirs, sanitize_segment(base)]


def iso_utc(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def parse_http_date(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        dt = parsedate_to_datetime(value.strip())
    except (TypeError, ValueError, IndexError):
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def parse_any_date(value: str) -> str | None:
    """Data z meta tagu → ISO 8601. Daty bez strefy zostają bez strefy (nie zgadujemy)."""
    v = value.strip()
    try:
        dt = datetime.fromisoformat(v.replace("Z", "+00:00"))
        return iso_utc(dt) if dt.tzinfo else dt.isoformat()
    except ValueError:
        dt = parse_http_date(v)
        return iso_utc(dt) if dt else None


def cache_expiry(headers: dict, fetched_at: datetime) -> tuple[str | None, str | None]:
    """Moment wygaśnięcia cache wg RFC 9111: max-age ma pierwszeństwo przed Expires."""
    cc = headers.get("cache-control") or ""
    m = re.search(r"(?:^|,)\s*max-age\s*=\s*\"?(\d+)", cc, re.I)
    if m:
        max_age = int(m.group(1))
        date = parse_http_date(headers.get("date"))
        if date:
            return iso_utc(date + timedelta(seconds=max_age)), "http-header:cache-control:max-age"
        age_raw = (headers.get("age") or "").strip()
        age = int(age_raw) if age_raw.isdigit() else 0
        return iso_utc(fetched_at + timedelta(seconds=max_age - age)), "http-header:cache-control:max-age"
    if "expires" in headers:
        dt = parse_http_date(headers["expires"])
        # Nieparsowalne Expires (np. "0") oznacza wg RFC "już wygasło".
        return (iso_utc(dt), "http-header:expires") if dt else (None, "http-header:expires:invalid")
    return None, None


def charset_from_content_type(content_type: str | None) -> str | None:
    m = re.search(r"charset\s*=\s*['\"]?([\w.:-]+)", content_type or "", re.I)
    return m.group(1) if m else None


def decode_html(body: bytes, content_type: str | None) -> str:
    charset = charset_from_content_type(content_type)
    if not charset:
        m = re.search(rb"<meta[^>]+charset\s*=\s*['\"]?([\w.:-]+)", body[:4096], re.I)
        charset = m.group(1).decode("ascii", "ignore") if m else None
    for enc in (charset, "utf-8"):
        if enc:
            try:
                return body.decode(enc, errors="replace")
            except LookupError:
                continue
    return body.decode("utf-8", errors="replace")


HEAD_TAGS = frozenset(
    {"html", "head", "title", "meta", "link", "style", "script", "base", "noscript", "template"}
)

# (atrybut, wartość) w kolejności priorytetu — źródła daty modyfikacji w <head>
LAST_MODIFIED_META = (
    ("http-equiv", "last-modified"),
    ("property", "article:modified_time"),
    ("property", "og:updated_time"),
    ("itemprop", "datemodified"),
    ("name", "last-modified"),
    ("name", "dcterms.modified"),
    ("name", "dc.date.modified"),
    ("name", "revised"),
    ("name", "date"),
)


class HeadParser(HTMLParser):
    """Zbiera <meta>, <link> i <title> z <head> (także z niejawnego head)."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_head = True
        self.in_title = False
        self.title_parts: list[str] | None = None
        self.metas: list[dict] = []
        self.links: list[dict] = []

    def handle_starttag(self, tag, attrs):
        if not self.in_head:
            return
        if tag not in HEAD_TAGS:  # <body> lub treść → koniec head
            self.in_head = False
            return
        a = {k.lower(): (v if v is not None else "") for k, v in attrs}
        if tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            self.links.append(a)
        elif tag == "title" and self.title_parts is None:
            self.in_title, self.title_parts = True, []

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False
        elif tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title and self.title_parts is not None:
            self.title_parts.append(data)


def extract_html_head(text: str) -> tuple[dict, tuple[str, str] | None]:
    """HTML → (metadane head, (źródło, surowa data modyfikacji) | None)."""
    p = HeadParser()
    try:
        p.feed(text)
        p.close()
    except Exception as e:  # parser stdlib bywa kapryśny na śmieciowym HTML
        print(f"warning: HTML head parse incomplete: {e}", file=sys.stderr)

    def meta_content(attr: str, value: str) -> str | None:
        for m in p.metas:
            if m.get(attr, "").strip().lower() == value:
                return m.get("content")
        return None

    charset = next((m["charset"].strip() for m in p.metas if m.get("charset")), None)
    if charset is None:
        charset = charset_from_content_type(meta_content("http-equiv", "content-type"))

    canonical = next(
        (l.get("href") for l in p.links if "canonical" in l.get("rel", "").lower().split()),
        None,
    )
    last_modified = next(
        ((f"html-meta:{a}={v}", c) for a, v in LAST_MODIFIED_META if (c := meta_content(a, v))),
        None,
    )
    title = " ".join("".join(p.title_parts).split()) if p.title_parts is not None else None
    return {
        "title": title,
        "meta_charset": charset,
        "meta_keywords": meta_content("name", "keywords"),
        "meta_generator": meta_content("name", "generator"),
        "meta_itemprop_keywords": meta_content("itemprop", "keywords"),
        "canonical": canonical,
        "links": p.links,
    }, last_modified


@dataclass(frozen=True)
class Stamp:
    """Zegar UTC do datowania, monotoniczny do obliczania odstępów."""

    utc: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    ns: int = field(default_factory=time.monotonic_ns)

    def elapsed_ms(self, end: Stamp) -> int:
        return (end.ns - self.ns) // 1_000_000


def timestamp(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


@dataclass
class Fetched:
    """Wartość: wynik jednego pobrania (bez stanu przeglądarki)."""

    requested_url: str
    url: str
    status: int
    headers: dict
    body: bytes
    started: Stamp
    finished: Stamp
    method: str
    redirect_chain: list = field(default_factory=list)
    links: list = field(default_factory=list)
    text: str | None = None
    rendered_at: Stamp | None = None
    view_url: str | None = None
    body_source: str = "context-request"


def build_record(f: Fetched, agent: dict) -> dict:
    """Fetched → rekord sidecara (bez local_path i previous_fetches)."""
    p = urlsplit(f.url)
    ct = f.headers.get("content-type")
    html, lm_meta = (None, None)
    if is_html(ct):
        html, lm_meta = extract_html_head(decode_html(f.body, ct))

    lm_raw = f.headers.get("last-modified")
    if lm_raw:
        dt = parse_http_date(lm_raw)
        last_modified, lm_source = (iso_utc(dt) if dt else None), "http-header:last-modified"
    elif lm_meta:
        lm_source, lm_raw = lm_meta
        last_modified = parse_any_date(lm_raw)
    else:
        last_modified = lm_source = None

    expires, expires_source = cache_expiry(f.headers, f.finished.utc)
    local = f.finished.utc.astimezone()
    return {
        "schema": SCHEMA,
        "url": f.url,
        "requested_url": f.requested_url,
        "redirect_chain": f.redirect_chain,
        "scheme": p.scheme,
        "domain": p.hostname,
        "port": p.port,
        "path": p.path or "/",
        "query": p.query or None,
        "local_path": None,
        "size": len(f.body),
        "sha256": hashlib.sha256(f.body).hexdigest(),
        "fetched_at_local": local.isoformat(timespec="milliseconds"),
        "fetched_at_timezone": local.tzname(),
        "fetched_at_utc": timestamp(f.finished.utc),
        "fetch_started_at_utc": timestamp(f.started.utc),
        "fetch_duration_ms": f.started.elapsed_ms(f.finished),
        **({"render_duration_ms": f.started.elapsed_ms(f.rendered_at)} if f.rendered_at else {}),
        "last_modified": last_modified,
        "last_modified_raw": lm_raw,
        "last_modified_source": lm_source,
        "etag": f.headers.get("etag"),
        "cache_expires": expires,
        "cache_expires_source": expires_source,
        "http_status": f.status,
        "content_type": ct,
        "fetch_method": f.method,
        "body_source": f.body_source,
        **({"view_url": f.view_url} if f.view_url else {}),
        "user_agent": agent["user_agent"],
        "browser_version": agent["browser_version"],
        "browser": agent["browser"],
        "http_headers": {
            k: ("[redacted]" if k in REDACTED_HEADERS else v) for k, v in sorted(f.headers.items())
        },
        "html": html,
        "previous_fetches": [],
    }


# ---------------------------------------------------------------------------
# Warstwa 2: magazyn — jedyne miejsce mutacji systemu plików
# ---------------------------------------------------------------------------


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def atomic_write(path: Path, data: bytes, *, exclusive: bool = False) -> None:
    fd, tmp = tempfile.mkstemp(prefix=".tmp-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        if exclusive:
            os.link(tmp, path)  # Publikacja bez zastąpienia istniejącego pliku.
            os.unlink(tmp)
        else:
            os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def ensure_dirs(root: Path, parts: list[str]) -> Path:
    """Tworzy katalogi; gdy nazwę zajmuje plik, katalog dostaje sufiks '.@dir'."""
    cur = root
    for part in parts:
        cand = cur / part
        if cand.exists() and not cand.is_dir():
            cand = cur / f"{part}.@dir"
        cand.mkdir(exist_ok=True)
        cur = cand
    return cur


@contextmanager
def archive_lock(root: Path):
    """Serializuje zapisy procesów do jednego lokalnego archiwum."""
    with (root / ".archive.lock").open("a+b") as lock:
        if os.name == "nt":
            import msvcrt
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(lock, fcntl.LOCK_EX)
        yield  # Zamknięcie pliku zwalnia blokadę również po wyjątku.


def store(root: Path, parts: list[str], body: bytes, record: dict,
          text: str | None = None, rendered_at: Stamp | None = None) -> tuple[Path, Path]:
    """Najpierw utrwal reprezentacje, potem rekord, na końcu opublikuj bieżący plik."""
    with archive_lock(root):
        if text is not None:
            data = text.encode("utf-8")
            digest = hashlib.sha256(data).hexdigest()
            path = root / ".rendered" / (digest + ".txt")
            path.parent.mkdir(exist_ok=True)
            if not path.exists():
                atomic_write(path, data)
            record["rendered"] = {
                "text_path": path.relative_to(root).as_posix(),
                "text_sha256": digest,
                "captured_at_utc": timestamp((rendered_at or Stamp()).utc),
            }
        return store_locked(root, parts, body, record)


def store_locked(root: Path, parts: list[str], body: bytes, record: dict) -> tuple[Path, Path]:
    directory = ensure_dirs(root, parts[:-1])
    name = parts[-1]
    target = directory / name
    if target.is_dir():  # nazwę zajmuje katalog
        name = f"{name}.@file"
        target = directory / name
    digest = record["sha256"]

    record["local_path"] = target.relative_to(root).as_posix()
    sidecar = directory / f"{name}-{digest}"
    if sidecar.exists():
        prev = json.loads(sidecar.read_text("utf-8"))
        if not isinstance(prev, dict) or prev.get("sha256") != digest:
            raise ValueError(f"invalid sidecar: {sidecar}")
        history = prev.pop("previous_fetches", [])
        if not isinstance(history, list):
            raise ValueError(f"invalid history: {sidecar}")
        record["previous_fetches"] = [*history, prev]

    # W razie przerwania zapisu każdy istniejący rekord nadal wskazuje
    # na treść dostępną pod nazwą bieżącą lub w .versions/.
    old = sha256_file(target) if target.exists() else None
    versions = directory / VERSIONS_DIR / name
    if old != digest:
        versions.mkdir(parents=True, exist_ok=True)
        if old and not (versions / old).exists():
            try:
                os.link(target, versions / old)
            except OSError:
                atomic_write(versions / old, target.read_bytes())
        atomic_write(versions / digest, body)
    atomic_write(sidecar, (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode())
    if old != digest:
        os.replace(versions / digest, target)
    return target, sidecar


# ---------------------------------------------------------------------------
# Warstwa 3: pobieranie — Playwright
# ---------------------------------------------------------------------------


def request_fetch(context, url: str, timeout_ms: int) -> Fetched:
    """Pobranie przez APIRequestContext kontekstu przeglądarki (wspólne cookies i UA).

    Używane wyłącznie dla robots.txt.
    """
    started = Stamp()
    current, chain = url, []
    while True:
        r = context.request.get(current, timeout=timeout_ms, max_redirects=0,
                                fail_on_status_code=False)
        try:
            headers = {k.lower(): v for k, v in r.headers.items()}
            if r.status in (301, 302, 303, 307, 308) and headers.get("location"):
                if len(chain) >= 20:
                    raise PlaywrightError("too many redirects")
                chain.append(r.url)
                current = urljoin(r.url, headers["location"])
                if urlsplit(current).scheme not in DEFAULT_PORTS:
                    raise PlaywrightError("unsupported redirect scheme")
                continue
            return Fetched(url, r.url, r.status, headers, r.body(), started, Stamp(),
                           "playwright:context-request", chain)
        finally:
            r.dispose()


def redirects(response) -> list[str]:
    chain = []
    r = response.request.redirected_from
    while r is not None:
        chain.append(r.url)
        r = r.redirected_from
    return chain[::-1]


def review_reason(status: int, text: str | None) -> str | None:
    """Sugestia dla użytkownika. Sam status ani treść nie rozstrzygają o dostępie."""
    if status in (401, 403):
        return f"http-{status}"
    if status == 429:
        return None  # Limit wymaga odczekania, nie innego trybu.
    excerpt = " ".join((text or "")[:1200].casefold().split())
    if excerpt.strip(" .:!") in {"captcha", "recaptcha", "human verification"}:
        return "possible-verification"
    cues = {
        "possible-verification": ("verify you are human", "verify you're human",
                                  "confirm you are human", "complete the captcha",
                                  "verify that you are human", "verify you’re human",
                                  "potwierdź, że jesteś człowiekiem", "rozwiąż captcha"),
        "possible-login": ("sign in to continue", "log in to continue",
                           "zaloguj się, aby kontynuować"),
    }
    return next((reason for reason, words in cues.items()
                 if any(word in excerpt for word in words)), None)


class ReviewStopped(Exception):
    """Użytkownik pominął stronę, zamknął okno lub przerwał przebieg."""


CONTROL_HTML = """<!doctype html><html lang="en"><meta charset="utf-8">
<title>Web Archive Fetch · Review</title>
<style>
body{background:#0c1c2b;color:#f2eee4;font:17px/1.6 system-ui;margin:8vh auto;
     max-width:42rem;padding:0 2rem}h1{font:2rem Georgia}p{overflow-wrap:anywhere}
button{font:inherit;margin:5px;padding:.5em 1em;border-radius:6px;cursor:pointer}
#save{background:#e8c587}#url{color:#e8c587}
</style>
<h1>Web Archive Fetch</h1><p id="url" dir="ltr"></p>
<p>Review the site in the other tab. Complete any interaction there yourself.
Return here when the content you want is visible in the original site tab.</p>
<p>Save archives the current response, headers and visible text. Check for private
data first. Skip leaves this page out. Stop ends the run.</p>
<button id="save">Save and continue</button><button id="skip">Skip</button>
<button id="stop">Stop</button>
<script>document.addEventListener("click", e => {
  if (e.isTrusted && e.target.tagName === "BUTTON" && !window.choice)
    window.choice = e.target.id;
});</script></html>"""


def human_review(page, url: str, seconds: int) -> None:
    """Panel w osobnej karcie. Nie wstrzykuj kontrolek ani callbacków w odwiedzaną stronę."""
    control = page.context.new_page()
    try:
        control.set_content(CONTROL_HTML)
        control.locator("#url").evaluate("(el, url) => el.textContent = url", url)
        page.bring_to_front()
        emit({"event": "awaiting_human", "url": url, "timeout_seconds": seconds,
              "action": "Review the site, then choose Save, Skip or Stop in the Web Archive Fetch tab."})
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            if control.is_closed() or page.is_closed():
                raise ReviewStopped("closed")
            choice = control.evaluate("window.choice")
            if choice == "save":
                return
            if choice in ("skip", "stop"):
                raise ReviewStopped(choice)
            control.wait_for_timeout(200)
        raise ReviewStopped("timeout")
    except PlaywrightError as error:
        raise ReviewStopped("closed") from error
    finally:
        if not control.is_closed():
            control.close()


def capture_documents(page, include_frames: bool):
    """Read Chromium document responses before a viewer can replace their bodies."""
    session = page.context.new_cdp_session(page)
    main_id = session.send("Page.getFrameTree")["frameTree"]["frame"]["id"]
    # Playwright exposes no public CDP request ID. Match only while resuming
    # a paused response, then retain it by Request identity across manual review.
    pending = {}
    captured = {}

    def paused(event):
        params = {"requestId": event["requestId"]}
        try:
            status = event.get("responseStatusCode", 0)
            main = event.get("frameId") == main_id
            if (not main and not include_frames) or status < 200 or 300 <= status < 400:
                return
            headers = {h["name"].lower(): h["value"] for h in event["responseHeaders"]}
            mime = headers.get("content-type", "").partition(";")[0].strip().lower()
            if mime in HTML_TYPES or mime == "text/event-stream" or status in (204, 205):
                return
            key = (main, event["request"]["url"], status)
            try:
                result = session.send("Fetch.getResponseBody", params)
                body = (base64.b64decode(result["body"]) if result["base64Encoded"]
                        else result["body"].encode("utf-8"))
                pending[key] = body if key not in pending else None
            except PlaywrightError:
                pending[key] = None
        finally:
            try:
                session.send("Fetch.continueRequest", params)
            except PlaywrightError:
                if not page.is_closed():
                    raise

    def bind(response):
        if response.request.is_navigation_request():
            main = response.frame == page.main_frame
            if main and not 300 <= response.status < 400:
                captured.clear()
            key = (main, response.url, response.status)
            if key in pending:
                captured[response.request] = pending.pop(key)

    page.on("response", bind)
    session.on("Fetch.requestPaused", paused)
    session.send("Fetch.enable", {"patterns": [
        {"urlPattern": "http*://*", "resourceType": "Document", "requestStage": "Response"}
    ]})
    return captured


def response_bytes(response, captured):
    if response.request not in captured:
        return response.body(), "response"
    body = captured[response.request]
    if body is None:
        raise PlaywrightError("Missing or ambiguous CDP document body")
    return body, "cdp-fetch"


def navigate(context, url: str, opts, name: str) -> tuple[Fetched, list[Fetched]]:
    page = context.new_page()
    seen: list = []
    documents = []
    starts, ends = {}, {}

    def on_request(request):
        # Kolejne odpowiedzi 3xx należą do jednego pomiaru.
        previous = request.redirected_from
        starts[request] = starts[previous] if previous in starts else Stamp()

    def on_finished(request):
        ends[request] = Stamp()

    def on_response(response):
        if (response.request.is_navigation_request() and response.frame == page.main_frame
                and not 300 <= response.status < 400):
            documents.append(response)
            seen.clear()  # Tylko zasoby ostatniego dokumentu po interakcji.
        elif opts.all_resources:
            # Chromium exposes the viewer's internal frame under the original
            # document URL. It has no HTTP headers and no network request.
            if response.request.is_navigation_request() and not response.headers:
                parent = response.frame.parent_frame
                if parent and parent.url.startswith("chrome-extension://"):
                    return
            seen.append(response)

    page.on("request", on_request)
    page.on("requestfinished", on_finished)
    page.on("response", on_response)
    downloads = []
    page.on("download", downloads.append)
    try:
        captured = (capture_documents(page, opts.all_resources)
                    if context.browser.browser_type.name == "chromium" else {})
        navigation = Stamp()
        download = None
        try:
            resp = page.goto(url, wait_until="commit" if opts.as_human else opts.wait,
                             timeout=opts.timeout_ms)
        except PlaywrightError as e:
            if opts.as_human or not any(msg in str(e) for msg in (
                    "Download is starting", "net::ERR_ABORTED")):
                raise
            # The download and response events may follow the navigation error.
            download = downloads[0] if downloads else page.wait_for_event(
                "download", timeout=opts.timeout_ms)
            if not documents or urldefrag(documents[-1].url)[0] != urldefrag(download.url)[0]:
                raise PlaywrightError("Download has no matching HTTP response")
            resp = documents[-1]
        if resp is None and not opts.as_human:
            raise PlaywrightError("No HTTP response for navigation")
        if opts.as_human:
            human_review(page, url, opts.human_timeout)
            if opts.wait != "commit":
                page.wait_for_load_state(opts.wait, timeout=opts.timeout_ms)
            if documents and any(d.url == documents[-1].url for d in downloads):
                raise PlaywrightError("Download cannot be reviewed as a document")
            if not documents or urlsplit(page.url).scheme not in DEFAULT_PORTS:
                raise PlaywrightError("No HTTP document available for review")
            resp = documents[-1]
            navigation = starts.get(resp.request, navigation)
        if download is not None:
            try:
                body = Path(download.path()).read_bytes()
            except OSError as e:
                raise PlaywrightError(f"Cannot read download: {e}") from e
            source = "download"
        else:
            body, source = response_bytes(resp, captured)

        # requestfinished może poprzedzać load/networkidle o wiele sekund.
        finished = ends.get(resp.request) or Stamp()
        chain = redirects(resp)
        headers = resp.all_headers()
        html_doc = is_html(headers.get("content-type"))
        text = None
        rendered_at = None
        if html_doc:
            try:
                text = page.evaluate("document.body ? document.body.innerText : ''")
                rendered_at = Stamp()
            except PlaywrightError as e:
                print(f"warning: no rendered text for {url}: {e}", file=sys.stderr)
        links = []
        if opts.collect_links and html_doc:
            try:
                links = page.eval_on_selector_all("a[href]", "els => els.map(e => e.href)")
            except PlaywrightError:
                links = []
        method = f"{name}:human" if opts.as_human else f"headless-{name}:navigation"
        main = Fetched(url, resp.url, resp.status, headers, body, navigation, finished,
                       method, chain, links, text, rendered_at, body_source=source)
        if opts.as_human:
            main.view_url = page.url

        subs: list[Fetched] = []
        if opts.all_resources:
            try:
                page.wait_for_load_state("networkidle", timeout=opts.timeout_ms)
            except PlaywrightError:
                pass
            sub_method = (f"{name}:human-subresource" if opts.as_human
                          else f"headless-{name}:subresource")
            for sub in list(seen):
                if sub is resp or sub.request.redirected_to is not None:
                    continue
                if not sub.url.startswith(("http://", "https://")) or 300 <= sub.status < 400:
                    continue
                try:
                    sub_body, sub_source = response_bytes(sub, captured)
                except PlaywrightError as e:
                    print(f"warning: no body for {sub.url}: {e}", file=sys.stderr)
                    continue
                end = ends.get(sub.request) or Stamp()
                start = starts.get(sub.request)
                if start is None:
                    print(f"warning: missing request start for {sub.url}", file=sys.stderr)
                    continue
                sub_chain = redirects(sub)
                requested = sub_chain[0] if sub_chain else sub.url
                subs.append(Fetched(requested, sub.url, sub.status, sub.all_headers(),
                                    sub_body, start, end, sub_method, sub_chain,
                                    body_source=sub_source))
        if opts.as_human and (resp is not documents[-1] or page.url != main.view_url):
            raise PlaywrightError("Page changed during capture. Review it again.")
        return main, subs
    finally:
        page.close()


class Robots:
    """Cache reguł robots.txt per origin (RFC 9309: 4xx → wolno, 5xx → nie wolno)."""

    def __init__(self, context, timeout_ms: int, sink):
        self.context, self.timeout_ms, self.sink, self.cache = context, timeout_ms, sink, {}

    def allowed(self, url: str) -> bool:
        p = urlsplit(url)
        origin = f"{p.scheme}://{p.netloc}"
        if origin not in self.cache:
            rp = RobotFileParser()
            try:
                f = request_fetch(self.context, origin + "/robots.txt", self.timeout_ms)
                self.sink(f)
                if f.status >= 500:
                    rp.disallow_all = True
                elif f.status >= 400:
                    rp.allow_all = True
                else:
                    rp.parse(f.body.decode("utf-8", "replace").splitlines())
            except PlaywrightError as e:
                print(f"warning: cannot read robots.txt for {origin}: {e}", file=sys.stderr)
                rp.disallow_all = True
            self.cache[origin] = rp
        return self.cache[origin].can_fetch("*", url)


# ---------------------------------------------------------------------------
# Warstwa 4: orkiestracja — CLI, kolejka crawla, raport zdarzeń
# ---------------------------------------------------------------------------


def long_path(path: Path) -> Path:
    """Windows: prefiks \\\\?\\ znosi limit MAX_PATH (260 znaków). Gdzie indziej bez zmian."""
    if os.name != "nt":
        return path
    s = str(path)
    if s.startswith("\\\\?\\"):
        return path
    if s.startswith("\\\\"):  # ścieżka UNC
        return Path("\\\\?\\UNC\\" + s[2:])
    return Path("\\\\?\\" + s)


def display_path(path: Path) -> str:
    s = str(path)
    if s.startswith("\\\\?\\UNC\\"):
        return "\\\\" + s[8:]
    return s[4:] if s.startswith("\\\\?\\") else s


def emit(event: dict) -> None:
    print(json.dumps(event, ensure_ascii=False), flush=True)


def in_scope(url: str, scope_host: str, scope: str) -> bool:
    p = urlsplit(url)
    host = (p.hostname or "").lower()
    if p.scheme not in ("http", "https"):
        return False
    return host == scope_host or (scope == "domain" and host.endswith("." + scope_host))


# Nazwa dystrybucji → silnik Playwrighta i opcjonalny kanał.
BROWSERS = {
    "chromium": ("chromium", None),
    "chrome": ("chromium", "chrome"),
    "edge": ("chromium", "msedge"),
    "firefox": ("firefox", None),
    "webkit": ("webkit", None),
}


def browser_choices(opts):
    if opts.channel is not None:
        channel = opts.channel or None
        name = {None: "chromium", "msedge": "edge"}.get(channel, channel)
        return [(name, "chromium", channel)]
    names = ("chrome", "chromium") if opts.as_human else ("chromium", "chrome")
    return [(name, *BROWSERS[name]) for name in ([opts.browser] if opts.browser else names)]


def launch(pw, opts):
    """Przełączaj tylko przed nawigacją, wyłącznie w trybie automatycznym."""
    choices = browser_choices(opts)
    for i, (name, engine, channel) in enumerate(choices):
        args = {"channel": channel} if channel else {}
        try:
            browser = getattr(pw, engine).launch(headless=not opts.as_human, **args)
        except PlaywrightError as error:
            reason = str(error).splitlines()[0]
            if i + 1 == len(choices):
                print(f"error: cannot launch browser {name}: {reason}", file=sys.stderr)
                raise
            print(f"warning: cannot launch {name}: {reason}. Trying {choices[i+1][0]}.",
                  file=sys.stderr)
            continue
        return browser, {"name": name, "engine": engine, "channel": channel,
                         "automation": "playwright", "headless": not opts.as_human,
                         "fallback_from": choices[0][0] if i else None}


def run(opts) -> int:
    root = long_path(Path(opts.root).expanduser().resolve())
    root.mkdir(parents=True, exist_ok=True)
    failures = 0

    for url in opts.urls:
        if any(k.lower().startswith("utm_") for k, _ in parse_qsl(urlsplit(url).query)):
            print(f"warning: {url} already contains utm_* parameters; fetching as given",
                  file=sys.stderr)

    with sync_playwright() as pw:
        browser, identity = launch(pw, opts)
        user_agent = opts.user_agent
        if not user_agent:
            probe = browser.new_context()
            user_agent = probe.new_page().evaluate("navigator.userAgent")
            probe.close()
        context = None if opts.as_human else browser.new_context(
            user_agent=user_agent, accept_downloads=True)
        agent = {"user_agent": user_agent, "browser_version": browser.version,
                 "browser": identity}

        def sink(f: Fetched, output: Path | None = None, review: str | None = None) -> bool:
            nonlocal failures
            try:
                check_content(f.headers, f.status, f.body)
                record = build_record(f, agent)
                if review:
                    record["review_reason"] = review
                parts = local_parts(f.url, f.headers.get("content-type"))
                target, sidecar = store(root, parts, f.body, record, f.text, f.rendered_at)
            except (OSError, ValueError, OverflowError) as e:
                failures += 1
                emit({"event": "error", "url": f.url, "error": f"store: {e}"})
                return False
            event = {
                "event": "saved",
                "browser": identity,
                "url": f.url,
                "requested_url": f.requested_url,
                "http_status": f.status,
                "http_ok": 200 <= f.status < 300,
                "content_type": record["content_type"],
                "size": record["size"],
                "sha256": record["sha256"],
                "file": display_path(target),
                "sidecar": display_path(sidecar),
                "fetch_method": f.method,
                "body_source": f.body_source,
            }
            for key in ("fetch_started_at_utc", "fetch_duration_ms", "render_duration_ms",
                        "view_url", "review_reason"):
                if key in record:
                    event[key] = record[key]
            if record["html"]:
                event["title"] = record["html"]["title"]
            if "rendered" in record:
                event["rendered"] = record["rendered"]
            if opts.text and f.text is not None:
                event["text"] = f.text
            emit(event)
            if output is not None:
                try:
                    if not event["http_ok"]:
                        raise ValueError(f"HTTP {f.status}")
                    if review:
                        raise ValueError(f"manual review suggested ({review}), file not exported")
                    output.parent.mkdir(parents=True, exist_ok=True)
                    atomic_write(output, f.body, exclusive=True)
                except (OSError, ValueError) as e:
                    failures += 1
                    emit({"event": "error", "url": f.url, "error": f"output: {e}"})
                    return False
                emit({"event": "exported", "url": f.url, "file": display_path(output),
                      "sha256": record["sha256"]})
            return True

        crawling = opts.depth > 0
        check_robots = crawling and not (opts.ignore_robots or opts.as_human)
        robots = Robots(context, opts.timeout_ms, sink) if check_robots else None
        reviews = []
        opts.collect_links = crawling
        queue = deque((u, 0, urlsplit(u).hostname) for u in dict.fromkeys(opts.urls))
        # Jawne adresy mogą wskazywać różne widoki SPA. Odkryte kotwice deduplikujemy.
        seen = {urldefrag(u)[0] for u in opts.urls}
        pages = 0

        while queue and pages < opts.max_pages:
            url, depth, scope_host = queue.popleft()
            if robots and depth > 0 and not robots.allowed(url):
                emit({"event": "skipped", "url": url, "reason": "robots.txt"})
                reviews.append({"url": url, "reason": "robots.txt", "depth": depth})
                continue
            if pages and opts.delay > 0:
                time.sleep(opts.delay)
            pages += 1
            try:
                if opts.as_human:
                    # Każda strona zaczyna w czystym kontekście. Nie przenoś stanu
                    # interakcji użytkownika do dalszych pobrań.
                    with browser.new_context(accept_downloads=False) as fresh:
                        main, subs = navigate(fresh, url, opts, identity["name"])
                else:
                    main, subs = navigate(context, url, opts, identity["name"])
            except ReviewStopped as e:
                emit({"event": "skipped", "url": url, "reason": str(e), "depth": depth})
                if str(e) != "skip":
                    return 1
                failures += depth == 0
                continue
            except PlaywrightError as e:
                failures += depth == 0
                emit({"event": "error", "url": url, "error": str(e).splitlines()[0]})
                continue
            reason = None if opts.as_human else review_reason(main.status, main.text)
            if reason:
                reviews.append({"url": url, "reason": reason, "depth": depth})
            sink(main, opts.output if depth == 0 else None, reason)
            for sub in subs:
                sink(sub)
            if not reason and main.status != 429 and depth < opts.depth:
                for link in main.links:
                    nxt = urldefrag(link)[0]
                    if nxt not in seen and in_scope(nxt, scope_host, opts.scope):
                        seen.add(nxt)
                        queue.append((nxt, depth + 1, scope_host))

        for url, depth, _ in queue:
            failures += depth == 0
            emit({"event": "skipped", "url": url, "reason": "max-pages reached", "depth": depth})
        if reviews:
            emit({"event": "human_review", "candidates": reviews})
        if context is not None:
            context.close()
        browser.close()
    return 1 if failures else 0


def parse_args(argv: list[str]):
    ap = argparse.ArgumentParser(
        description="Fetch/crawl web resources with Playwright and archive each copy "
        "with a SHA-256-named JSON sidecar.")
    ap.add_argument("urls", nargs="+", metavar="URL", help="http(s) URL, used verbatim")
    ap.add_argument("--root", default=os.environ.get("WEB_ARCHIVE_ROOT", "web-archive"),
                    help="archive root (default: $WEB_ARCHIVE_ROOT or ./web-archive)")
    ap.add_argument("-o", "--output", type=Path, metavar="FILE",
                    help="also save one starting URL to a new file outside the archive (2xx only)")
    ap.add_argument("--depth", type=int, default=0, help="crawl depth; 0 = only given URLs")
    ap.add_argument("--scope", choices=("host", "domain"), default="host",
                    help="crawl scope: same host, or host plus its subdomains")
    ap.add_argument("--max-pages", type=int, default=50, help="page navigation limit")
    ap.add_argument("--delay", type=float, default=1.0, help="seconds between navigations")
    ap.add_argument("--all-resources", action="store_true",
                    help="also archive subresources loaded by pages (CSS, JS, images…)")
    ap.add_argument("--text", action="store_true",
                    help="include rendered innerText of HTML pages in stdout events")
    ap.add_argument("--wait", choices=("commit", "domcontentloaded", "load", "networkidle"),
                    default="load", help="navigation readiness condition")
    ap.add_argument("--timeout", type=float, default=45.0, help="per-request timeout, seconds")
    selection = ap.add_mutually_exclusive_group()
    selection.add_argument("--browser", choices=BROWSERS,
                           help="pin browser (default: Chromium then Chrome, reversed with --as-human)")
    selection.add_argument("--channel", help="pin Chromium channel e.g. chrome, msedge or '' for bundled Chromium")
    ap.add_argument("--user-agent", help="override User-Agent (default: browser's own)")
    ap.add_argument("--as-human", action="store_true",
                    help="visible browser, manual review of each page, no robots.txt check")
    ap.add_argument("--human-timeout", type=int, default=600, metavar="SECONDS",
                    help="time for each manual review (default: 600)")
    ap.add_argument("--ignore-robots", action="store_true",
                    help="do not consult robots.txt while crawling (only on explicit user request)")
    opts = ap.parse_args(argv)
    if opts.human_timeout < 1:
        ap.error("--human-timeout must be positive")
    if opts.as_human and opts.user_agent:
        ap.error("--as-human uses the browser's own user agent")
    try:
        for u in opts.urls:
            parsed = urlsplit(u)
            if parsed.scheme not in DEFAULT_PORTS or not parsed.hostname:
                ap.error(f"expected a complete HTTP(S) URL: {u}")
            _ = parsed.port  # urlsplit waliduje port dopiero przy odczycie.
        if opts.output is not None:
            if len(opts.urls) != 1:
                ap.error("--output requires exactly one starting URL")
            dest = opts.output.expanduser()
            if dest.exists() or dest.is_symlink():
                ap.error("--output must be a new file")
            dest = dest.resolve()
            root = Path(opts.root).expanduser().resolve()
            if dest.is_relative_to(root) or root.is_relative_to(dest):
                ap.error("--output must be separate from --root")
            opts.output = long_path(dest)
    except (OSError, ValueError, RuntimeError) as e:
        ap.error(str(e))
    if opts.depth < 0 or opts.max_pages < 1:
        ap.error("--depth must be nonnegative and --max-pages positive")
    if not math.isfinite(opts.delay) or opts.delay < 0:
        ap.error("--delay must be finite and nonnegative")
    if not 0.001 <= opts.timeout <= 2147483:
        ap.error("--timeout must be between 0.001 and 2147483 seconds")
    opts.timeout_ms = int(opts.timeout * 1000)
    return opts


if __name__ == "__main__":
    # Konsola Windows bywa w cp1252/cp852 — wymuszamy UTF-8, by JSON z ensure_ascii=False nie padał.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    options = parse_args(sys.argv[1:])
    try:
        sys.exit(run(options))
    except (OSError, PlaywrightError, ValueError, OverflowError) as exc:
        emit({"event": "error", "url": None, "error": str(exc).splitlines()[0]})
        sys.exit(1)
