# web-archive-fetch

A plugin that changes how an AI agent fetches web content. Whenever it downloads or
crawls a page or file, it:

1. **never adds `utm_source`** or other tracking parameters to URLs,
2. **loads resources through Playwright**, headless by default,
3. **archives each saved response and available rendered page text**, in a `domain/path` directory
   tree. Each file gets a JSON sidecar named `<file>-<sha256>` that records the URL,
   the fetch time (local and UTC), the size, the SHA-256, the ETag, `Last-Modified`,
   the cache expiry and, for HTML, metadata from the page's `<head>`.

It works on macOS, Windows and Linux. Author: [Paweł Wilk](https://randomseed.io).
Version 0.3.1. [MIT](LICENSE).

## One package, two platforms

| Runtime | Manifest it reads |
| :--- | :--- |
| Claude Code | `.claude-plugin/plugin.json` |
| OpenAI Codex | `.codex-plugin/plugin.json` |
| Any agent-plugins.org 1.0.0 host | `plugin.json` (root) |

The standalone ZIP also provides a single-entry marketplace (`.claude-plugin/marketplace.json`,
named `web-archive-fetch`), which both Claude Code and Codex read.

## Requirements

| What | Why | How to get it |
| :--- | :--- | :--- |
| [`uv`](https://docs.astral.sh/uv/) | runs the script and installs Playwright for it on the first run | `curl -LsSf https://astral.sh/uv/install.sh \| sh`, `brew install uv` or `winget install --id=astral-sh.uv -e` |
| a browser | page rendering | Playwright Chromium, Firefox or WebKit, installed Chrome or Edge |

You do not need to install Python packages yourself: `uv` reads the dependencies
declared in the script (PEP 723) and caches them.

## Browser selection

Headless runs try Playwright Chromium first, then installed Chrome. With `--as-human`
the order is reversed. Only launch failures trigger a switch, reported on stderr.
Pin a browser with `--browser chromium|chrome|edge|firefox|webkit` to disable fallback.
The older `--channel` option pins a Chromium channel instead (e.g. `msedge` or `''`).
Install the bundled browsers you need, for example
`uv run --with playwright playwright install chromium firefox webkit`.
WebKit runs separately from Safari. Do not assume iCloud Private Relay is active.

## Install

Unpack the archive, then register it as a marketplace and install from it:

```bash
mkdir -p ~/.local/share/randomseed
unzip -oq web-archive-fetch-0.3.1-universal.zip -d ~/.local/share/randomseed/web-archive-fetch
```

Claude Code:

```bash
claude plugin marketplace add ~/.local/share/randomseed/web-archive-fetch
claude plugin install web-archive-fetch@web-archive-fetch
```

OpenAI Codex:

```bash
codex plugin marketplace add ~/.local/share/randomseed/web-archive-fetch
codex plugin add web-archive-fetch@web-archive-fetch
```

To try it in Claude Code for one session only: `claude --plugin-dir web-archive-fetch-0.3.1-universal.zip`.

### Check that it works

```bash
uv run ~/.local/share/randomseed/web-archive-fetch/skills/web-archive-fetch/scripts/archive_fetch.py \
  --root /tmp/web-archive-test --text https://example.com/
```

Success is a line starting with `{"event": "saved"` and a test folder containing
`example.com/index.html` next to `example.com/index.html-<64 hex chars>`. The first run
takes a little longer while `uv` downloads Playwright.

## Using it

Ask the agent to fetch, download, crawl or archive something. Copies go to
`web-archive/` in the working directory unless you set `WEB_ARCHIVE_ROOT` or name a
folder. `skills/web-archive-fetch/SKILL.md` describes the archive layout, the filename
rules and every sidecar field. The script also runs by hand:

```bash
uv run <skill-dir>/scripts/archive_fetch.py --help
uv run <skill-dir>/scripts/archive_fetch.py --depth 1 --max-pages 20 https://example.com/
uv run <skill-dir>/scripts/archive_fetch.py --all-resources https://example.com/
```

### Archive and export in one run

Run from the skill directory. This archives the starting page and up to two
levels of linked pages. Only the starting response is also written to the
separate file, without metadata or history.

```bash
uv run scripts/archive_fetch.py --root ~/evidence --depth 2 --output ~/Downloads/page.html https://example.com/
```

Use a new filename outside the archive. Export requires one starting URL and
an HTTP 2xx response. A failed export leaves the archive intact. Set
`--all-resources` to include readable subresource bodies. By default depth is
zero and the archive root is `WEB_ARCHIVE_ROOT` or `./web-archive`.
HTML navigation also saves available rendered text in `.rendered/`.
Use `--text` to include it in JSON Lines. Check `http_ok` on each saved event.
A matching hash verifies local bytes against the record. It cannot certify
the origin or the time independently.

### Document capture

Chromium captures non-HTML documents such as PDFs before the built-in
viewer processes them. When a browser starts a download, the automatic
pass reads that file without requesting the URL again. The archive and
plain export use the same bytes after HTTP content decoding. The sidecar
records their source in `body_source`.

A clear conflict between the declared media type and the bytes (for example,
HTML served as a PDF) produces an error before writing either copy. Signature
checks cover selected formats and do not establish that a file is valid.

### Timing

Each saved event and its sidecar include `fetch_started_at_utc` and
`fetch_duration_ms` (including redirects). When rendered text is captured,
`render_duration_ms` measures elapsed time from navigation to text capture.
The two durations overlap. Do not add them together.

### Review selected pages in person

A normal run can end with a `human_review` event. It lists URLs skipped by
robots.txt and pages that may need attention (HTTP 401/403 or common English
and Polish prompts). These are suggestions. A page may be misclassified.
The agent offers a second pass and waits for your decision. A flagged page
is archived but not exported or followed during the first pass.

Run from the skill folder on a graphical desktop:

```bash
uv run scripts/archive_fetch.py --root ~/Evidence --as-human --human-timeout 600 https://example.com/
```

Interact with the website in its original tab. Switch to **Web Archive Fetch ·
Review** and choose **Save and continue**, **Skip**, or **Stop**. The script
never solves a CAPTCHA. Check the content for personal data before saving.
Each page opens in a fresh context. Closing either tab or reaching the timeout
ends the run. A page must open as a document for manual review.

Visible mode skips robots.txt checks. Use only where you have permission.
Robots META and X-Robots-Tag do not restrict archiving or link discovery.
Depth defaults to zero. With positive depth, review each page separately.
Saving preserves the final response and available visible text. The optional
plain export contains response bytes, not a rendered DOM. Manual waiting
can contribute to render duration.

## Troubleshooting

| Symptom | Fix |
| :--- | :--- |
| `uv: command not found` | Open a new terminal after installing `uv`, or check that its folder is on `PATH`. |
| `error: cannot launch browser` | Install the selected browser and check its Playwright version. |
| A site returns 403 / a CAPTCHA / a login page | Review the response. If authorized, request a manual pass with `--as-human`. |
| No `uv` and none allowed | Install Python 3.11+ and run `python -m pip install "playwright>=1.45,<2"`, then `python <skill-dir>/scripts/archive_fetch.py …`. |
| `/A` and `/a` end up in one file (macOS/Windows) | Expected on case-insensitive filesystems. The replaced content is kept in `.versions/`, and each sidecar's `url` says what it describes. |

## License

[MIT](LICENSE) © 2026 Paweł Wilk
