# Testy ablacyjne strategii syntetycznych

Czytaj ten plik przy zmianie repertuaru, reguł selektora albo znaczenia syntetyka. Test
został wykonany na samym repertuarze 66 strategii **przed** dodaniem nowych wpisów.

## Kryterium przyjęcia

Kompozycyjność nie dyskwalifikuje syntetyka — każdy z nich jest stabilnym makrem ruchów
podstawowych. Kandydat przechodzi, jeżeli ma łącznie:

1. sygnał wejścia odróżniający go od prostszego ruchu;
2. obowiązkowy artefakt, którego nie gwarantuje najlepszy substytut;
3. test rozróżniający albo bramkę bezpieczeństwa;
4. własny warunek zatrzymania;
5. near-miss, w którym selektor powinien go odrzucić.

„Luka częściowa” nie znaczy, że stary repertuar jest bezradny. Znaczy, że agent musi
wnieść kluczowy inwariant spoza semantyki wybranych identyfikatorów.

## Ablacja kandydatów

| Kandydat | Najlepszy substytut z 66 | Co znika po ablacji | Luka | Werdykt |
|---|---|---|---|---|
| `constellate` | `relate → hypothesize → chart → test` | jawne role warunków, minimalne konstelacje, near-missy i perturbacja układu | częściowa, materialna | strategia syntetyczna |
| `co-constitute` | `relate → question → define → separate → test` | zawieszenie uprzedniej tożsamości węzła i test „konstytuuje” versus „wpływa” | semantycznie mała, operacyjnie materialna | strategia syntetyczna |
| `re-root` | `interpret → diagram → compare → relate → check` | kilka lokalnych modeli całości, reguła doboru korzeni oraz inwarianty i koszty między nimi | częściowa, materialna | strategia syntetyczna |
| `stratify` | `separate → reduce/generalize → define → record` | iterowane abstrahowanie, zmiana roli abstrakt–konkret oraz ledger celu, straty i kontraktu | pełna | strategia syntetyczna |
| `de-reify` | `question → relate → hypothesize → retrieve → test` | abdukcja od zachowania rzeczy do gramatyk niższej warstwy z jawną nieodwracalnością | częściowa, materialna | strategia syntetyczna |
| `triangulate` | `check → compare → relate → record/test` | topologia lineage, różne modele błędu i zakaz mocnego claimu z pojedynczego śladu | częściowa, materialna | strategia syntetyczna |
| `emerge` | `separate → relate → generalize` | brak osobnego ruchu; emergencja opisuje zjawisko i ciężar dowodu | brak strategicznej | sygnał selektora |
| `correlate` | `relate → chart → compare/check` | tylko nazwany tryb badania współzmienności i lagów | brak strategicznej | tryb `triangulate` |
| `aspectualize` | `define → separate → compare → test` | obowiązek indeksowania pozornej sprzeczności przez warstwę, skalę, czas i aspekt | mała | protokół pomocniczy |
| `leave-a-drill-path` | `record → retrieve → check`, opcjonalnie `copy` | wspólny kontrakt proweniencji i rekonstrukcji na granicy abstrakcji | brak strategicznej | protokół pomocniczy |

## Przypadki pozytywne i kontrole negatywne

| # | Przypadek | Oczekiwany wybór | Co ma powstać |
|---:|---|---|---|
| 1 | Awaria workera zachodzi tylko przy cold start, niemal wygasłej lease, retry queue i braku backpressure. | `constellate` | konkurencyjne konstelacje i fault injection rozróżniający interakcje |
| 2 | Latencja rośnie liniowo wraz z payloadem, a sweep potwierdza jedną zależność. | **odrzuć** `constellate`; `chart → hypothesize → test` | wykres, model liniowy i analiza reszt |
| 3 | „Uprawniony worker” istnieje tylko przez lease, registry, schema i admission. | `co-constitute` | relacyjny kontrakt tożsamości i kontrfakty usunięcia relacji |
| 4 | Dwa zespoły używają słowa „ready” w innych znaczeniach. | **odrzuć** `co-constitute`; `define → exemplify → check` | glosariusz i przypadki graniczne |
| 5 | Globalny wynik rośnie, lecz reviewerzy, providerzy i osoby poszkodowane widzą inne koszty. | `re-root` | lokalne modele, wspólne inwarianty, rozbieżności i mapa kosztu |
| 6 | Potrzebna jest zwykła lista interesariuszy i przepływów. | **odrzuć** `re-root`; `list → diagram` | lista i jedna wystarczająca mapa |
| 7 | `signal → observation → model claim → policy decision → public fact`; brak bajtów bywa mylony z brakiem zdarzenia. | `stratify`; helper `leave-a-drill-path` | ledger przejść, statusów, strat i źródeł; `missing` nie awansuje warstwy samoistnie |
| 8 | Monolit zawiera trzy niezależne funkcje o jawnych API. | **odrzuć** `stratify`; `separate → define → test` | granice funkcji i testy kontraktowe |
| 9 | `UserAccount` uchodzi za naturalną rzecz, choć zachowanie wskazuje na credential, membership, tenancy i capability. | `de-reify` | hipotezy procesów i gramatyk, testy różnicujące, zachowany kontrakt kompatybilności |
| 10 | Trzy dashboardy jednego streamu potwierdzają fraud, niezależny ledger i wywiad częściowo przeczą. | `triangulate` | graf lineage; dashboardy zapadnięte do jednej rodziny; rozbieżność jawna |
| 11 | Trzeba porównać bytes z kanonicznym checksumem. | **odrzuć** `triangulate`; `retrieve → check` | `{expected, actual, match}` |
| 12 | Indywidualna szybkość rośnie, lecz throughput układu spada przez kolejki i handoffy. | `stratify → constellate → triangulate` tylko jeśli wszystkie trzy bramki są realne | model warstw, konstelacja warunków i wieloźródłowe potwierdzenie; w lekkim przypadku wybierz mniejszy podzbiór |

## Regresje po integracji selektora

Te kontrole nie należą do ablacji sprzed zmiany. Zostały wykonane po włączeniu
syntetyków, aby chronić granice nowego kontraktu.

| Przypadek | Oczekiwany wynik |
|---|---|
| Emergentna hipoteza `exploratory`, pojedynczy ślad, `evidence_goal = explore` | nie wymagaj `triangulate`; zapisz dług dowodowy |
| Emergentna hipoteza `exploratory`, `evidence_goal = corroborate`, topologia `single/common_root` | wybierz `triangulate`, lecz nie podnoś siły claimu przed progiem |
| Nieemergentny claim średniej stawki z jawnym `evidence_goal = corroborate` | wybierz `triangulate`; cel dowodowy jest samodzielnym triggerem |
| Mocny claim o konstelacyjnym lub wzajemnym układzie warunków | wybierz `triangulate` po modelowaniu warunków, nawet bez etykiety emergencji |
| Jeden widok ukrywa decyzyjnie istotną władzę, formalne uprawnienie albo zależność bez zmiany kosztu lub dostępu | wybierz `re-root`; bramka nie może redukować lokalnej różnicy do ekonomii i dostępności |
| Mocny claim albo cel `corroborate`, topologia już zweryfikowana jako `triangulated` | audytuj lineage, tryby awarii i przejście bramki; nie uruchamiaj ruchu ponownie |
| Wysokostawkowy, deterministyczny checksum wobec kanonicznego digestu, dowód `adequate` | odrzuć `triangulate`; użyj `retrieve → check` |
| Nie ma dwóch bezpiecznych i funkcjonalnie różnych kandydatów | zwróć `insufficient_safe_strategy_set`; nie obchodź kontraktu 2–4 |

## Inwarianty regresyjne selektora

- `relate` wybieraj, gdy relacja zmienia zachowanie; `co-constitute`, gdy zmienia rodzaj,
  granicę albo kontrakt tożsamości.
- `separate` wybieraj dla dekompozycji jednego poziomu; `stratify`, gdy abstrakt staje
  się funkcjonalnym konkretem następnej warstwy.
- `check` wybieraj dla pojedynczego deterministycznego wzorca; `triangulate`, gdy siła
  claimu zależy od wielu źródeł i różnych modeli błędu.
- `de-reify` nie odzyskuje kanonicznego oryginału po redukcji wiele-do-jednego. Odtwarza
  kandydackie mechanizmy i zachowuje niedookreśloność.
- `record/retrieve/check` tworzą ścieżkę audytu. `memorize/recall` nie są dowodem ani
  substytutem zachowanego źródła.
- Emergentny claim może zostać zainicjowany pojedynczym śladem, lecz mocne potwierdzenie
  wymaga wielu źródeł; kilka reprezentacji wspólnego lineage nie jest wieloźródłowością.
