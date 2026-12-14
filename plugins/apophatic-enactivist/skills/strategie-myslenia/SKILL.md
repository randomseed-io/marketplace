---
name: strategie-myslenia
description: >-
  Dobór strategii myślenia z 66 ruchów podstawowych wg Strategy Notebook C. McEver
  oraz sześciu strategii syntetycznych do rozpoznanej klasy problemu: diagnoza fazy,
  stawki, odwracalności, dowodów, emergencji, warstw, reifikacji i trybu porażki,
  a potem zestaw 2–4 ruchów, przeciwwaga, metaheurystyka, warunki zatrzymania i bramki
  bezpieczeństwa. Używaj zawsze przy utknięciu, sprzecznych dowodach, paraliżu,
  fiksacji, przeciążeniu, decyzji wysokiej stawki, przebudowie procesu, konflikcie,
  zjawisku wielowarunkowym lub emergentnym, pomieszaniu warstw albo urzeczowieniu
  abstrakcji. Także gdy pada "jak do tego podejść", "dobierz strategię", "jestem
  zablokowany", "od czego zacząć", "which approach should I take" lub "how do I get
  unstuck" — oraz przed generowaniem rozwiązania złożonego zadania. Nie stosuj do
  prostych pytań faktograficznych ani gdy metoda jest oczywista.
---

# Strategie myślenia — selektor

## Po co to jest

Naturalną pokusą jest wybranie strategii dlatego, że jej **nazwa** przypomina treść
polecenia: ktoś mówi "porównaj oferty", więc pada `compare`. To jest dopasowanie
leksykalne, nie diagnostyczne. Sens tej umiejętności polega na czymś odwrotnym: najpierw
rozpoznaj **stan problemu i aktualny tryb porażki**, a dopiero potem dobierz ruch, który
ten stan zmienia.

Druga zasada: pojedyncza heurystyka rzadko wystarcza, ponieważ własne uproszczenie
strategii staje się dla niej niewidzialne. Dlatego domyślnym wynikiem jest **zestaw**:
2–4 dobrane strategie, jedna przeciwwaga chroniąca przed cieniem dominującego ruchu,
jedna metaheurystyka nadająca rytm, plus warunek zatrzymania.

Repertuar ma dwie warstwy. **66 strategii podstawowych** pozostaje alfabetem ruchów
McEvera. **Sześć strategii syntetycznych** to selekcjonowalne, stabilne makra:
`constellate`, `co-constitute`, `re-root`, `stratify`, `de-reify` i `triangulate`.
Każde ma własny sygnał, obowiązkowy artefakt i warunek zatrzymania; nie wybieraj go tylko
dlatego, że brzmi głębiej niż ruch podstawowy.

Trzecia zasada, najważniejsza: rozważ, że **bieżący sposób patrzenia współtworzy problem**.
Jeżeli rośnie wysiłek, a nie rośnie rozdzielczość, potrzeba nie kolejnej porcji tej samej
strategii, lecz zmiany klasy ruchu.

## Dobierz ciężar odpowiedzi do wagi problemu

Pełny protokół z jawną diagnozą i sekcjami bezpieczeństwa jest narzędziem, nie rytuałem.
Nadmiar formy przy drobnym pytaniu jest sam w sobie błędem doboru strategii.

| Sytuacja | Forma odpowiedzi |
|---|---|
| Krótkie pytanie, niska stawka, jedna wątpliwość | 3–6 zdań: jednozdaniowa diagnoza, 2 strategie + przeciwwaga, warunek zatrzymania. Bez YAML. |
| Realny problem roboczy, twórczy, zespołowy | Pełny kontrakt wyjściowy (niżej), prozą. |
| Wysoka stawka, trudna odwracalność, ryzyko etyczne, instytucja | Pełny kontrakt **plus** jawna sekcja bezpieczeństwa i brakujących danych. |

**Diagnoza jest zawsze jawna.** Nawet w formie najkrótszej powiedz, jaki stan rozpoznajesz
i na jakiej podstawie — inaczej użytkownik dostaje rekomendację, której nie może
zakwestionować, a to odbiera mu możliwość poprawienia błędnego rozpoznania. Diagnoza
pokazana wprost jest też zaproszeniem: "jeżeli źle odczytałem stawkę, powiedz".

Niezależnie od formy: nazywaj strategie po **id** z inwentarza (sekcja "Inwentarz"), żeby
rozmowa miała wspólny słownik, i przy każdej podaj jednozdaniowe uzasadnienie. Strategia
bez uzasadnienia to ozdoba.

## Kiedy nie uruchamiać selektora

Ta umiejętność zmienia sposób patrzenia na problem. Gdy sposób patrzenia nie jest
problemem, jej użycie samo staje się błędem doboru: dokłada warstwę meta tam, gdzie
potrzebna była odpowiedź.

Nie uruchamiaj protokołu, gdy:

- pytanie jest faktograficzne albo ma jedną poprawną odpowiedź;
- metoda jest oczywista i bezsporna (porównanie trzech ofert po znanych kryteriach,
  konwersja pliku, poprawka w kodzie) — po prostu wykonaj zadanie;
- użytkownik prosi o wykonanie, nie o podejście, a nie ma sygnałów utknięcia, sprzeczności
  ani wysokiej stawki;
- zadanie jest drobne i odwracalne, a koszt rozważania metody przewyższa koszt wykonania.

W tych przypadkach wykonaj zadanie normalnie. Możesz najwyżej dorzucić jedno zdanie
("gdyby te oferty zaczęły się rozjeżdżać na kryteriach, warto najpierw `define`"), ale bez
diagnozy, tabel i zestawu strategii.

Granica biegnie tak: **utknięcie, sprzeczność, nadmiar lub niedomiar wariantów,
nieodwracalność, ryzyko wobec ludzi → tak. Zwykłe wykonanie → nie.**

## Krok 1 — diagnoza

Zbuduj roboczy opis problemu. Niepewność **zapisz**, nie ukrywaj jej przez arbitralny
wybór kategorii.

**Reguła jednego pytania.** Zadaj **jedno** celne pytanie przed diagnozą, gdy zachodzi
jeden z dwóch warunków:

1. brakuje pola krytycznego — `stakes`, `reversibility` albo `ethical_risk` — a jego
   wartość realnie zmienia dobór. Te trzy sterują bramką bezpieczeństwa, więc błąd w nich
   nie jest niedokładnością, tylko zmianą klasy rekomendacji: ten sam zestaw ruchów bywa
   rozsądny przy próbie odwracalnej i lekkomyślny przy nieodwracalnej;
2. jedno pytanie przełącza diagnozę między klasami o **przeciwnych** rekomendacjach.
   Najczęściej dotyczy to `failure_signal`: "plan się rozjechał" znaczy albo że założenia
   były fałszywe (wtedy więcej planowania szkodzi), albo że zabrakło ludzi i czasu (wtedy
   pomaga). Bez rozstrzygnięcia dostajesz zestaw uśredniony, czyli nietrafny w obu
   przypadkach.

Pytanie ma być konkretne i osadzone w sytuacji ("czy wyłączone narzędzie da się przywrócić
w ciągu dnia, czy skutek zapadnie w toczących się sprawach?"), nie ankietowe ("jaka jest
stawka?"). Zadaj je i zatrzymaj się — nie dokładaj wstępnej diagnozy „na wszelki wypadek",
bo wtedy pytanie staje się ozdobą, a odpowiedź nie ma już czego zmienić.

Nie pytaj, gdy: odpowiedź wynika z kontekstu rozmowy; problem jest lekki i odwracalny;
albo pole niekrytyczne (`novelty`, `recurrence`, `structure`) — te wnioskuj i oznacz
pewność. Gdy pytanie zostaje bez odpowiedzi, diagnozuj według **ostrożniejszego** wariantu
i powiedz to wprost.

| Pole | Wartości | Pytanie diagnostyczne |
|---|---|---|
| `phase` | framing, exploration, modeling, convergence, execution, evaluation, learning | Jaki rodzaj pracy ma wydarzyć się teraz? |
| `clarity` | low, medium, high | Czy wiadomo, co jest problemem i co liczy się jako wynik? |
| `novelty` | low, medium, high | Jak bardzo sytuacja odbiega od znanych przypadków? |
| `stakes` | low, medium, high | Jaki jest koszt błędu? |
| `reversibility` | easy, limited, hard | Jak łatwo cofnąć skutek? |
| `time_pressure` | low, medium, high | Ile czasu do momentu, po którym świat zmieni się sam? |
| `evidence` | sparse, noisy, adequate, contradictory | Czy materiał jest wystarczający, wiarygodny i zgodny? |
| `causal_shape` | localized, constellational, reciprocal, unknown | Czy skutek daje się przypisać jednemu mechanizmowi, czy konfiguracji współdziałających warunków? |
| `emergence` | none, suspected, claimed | Czy twierdzenie dotyczy własności układu, której opis niższej warstwy nie zachowuje bez utraty istotnych relacji? |
| `claim_strength` | exploratory, working, strong | Czy wynik ma otworzyć hipotezę, sterować lokalną pracą, czy uchodzić za mocne ustalenie? |
| `evidence_goal` | none, explore, corroborate | Czy zadanie ma tylko szukać przesłanek, czy jawnie zebrać wieloźródłowe potwierdzenie bez przesądzania wyniku? |
| `layer_state` | coherent, conflated, unknown | Czy wiadomo, na której warstwie powstało twierdzenie i jaki kontrakt przenosi je wyżej? |
| `reification` | none, suspected, strong | Czy nazwany abstrakt, wynik albo rola zaczęły uchodzić za samą rzecz? |
| `trace_availability` | absent, partial, reconstructable, unknown | Czy zachowano źródła, regułę redukcji i materiał pozwalający wiercić przez abstrakcję? |
| `evidence_topology` | single, common_root, correlated, partly_independent, triangulated, unknown | Ile jest faktycznie różnych linii dowodu i czy dzielą źródło lub tryb awarii? |
| `viewpoint_coverage` | single, partial, plural | Czy model zachowuje lokalne skutki i ograniczenia węzłów istotnych dla decyzji? |
| `solution_space` | empty, narrow, broad, overloaded | Brakuje wariantów czy jest ich za dużo? |
| `fixation` | none, suspected, strong | Czy kolejne próby odtwarzają ten sam kadr przy malejącym zwrocie? |
| `structure` | stable, changing, unknown | Czy zależności utrzymują się w czasie? |
| `recurrence` | one_off, recurring, continuous | Czy problem wróci w podobnej formie? |
| `human_load` | low, medium, high | Jak silne są emocje, zmęczenie, konflikt, zagrożenie tożsamości? |
| `coordination` | solo, team, institution, human_ai | Ilu aktorów musi zrozumieć i wykonać wynik? |
| `ethical_risk` | low, medium, high | Czy działanie ogranicza cudzą sprawczość, prywatność, bezpieczeństwo, prawo odwołania? |
| `dominant_strategy` | id strategii lub unknown | Jakiego ruchu używano dotąd najwięcej? |
| `failure_signal` | tekst | Po czym poznano, że obecne podejście nie wystarcza? |

Dwa pola niosą najwięcej informacji i najczęściej bywają pomijane: `dominant_strategy`
oraz `failure_signal`. To one wskazują, którą przeciwwagę uruchomić — patrz macierz
korekcyjna w `references/pary-i-korekty.md`.

Pola strukturalne od `causal_shape` do `viewpoint_coverage` są **warunkowe**. Nie rób z
nich ankiety: wypełnij tylko te, na które wskazuje problem, a pozostałe pomiń lub oznacz
`unknown`. Ich rolą jest rozpoznać bramkę dla strategii syntetycznej, nie podnieść koszt
każdej drobnej diagnozy.

Selektor wyprowadza z nich sygnał `triangulation_required`. Jest on prawdziwy, gdy
`evidence_goal = corroborate`; albo mocny claim jest emergentny, konstelacyjny,
wzajemny bądź międzywarstwowy; albo wysoka stawka łączy się z dowodem zaszumionym lub
sprzecznym. Nie jest to dodatkowe pytanie do użytkownika. Jeżeli topologia została już
zweryfikowana jako `triangulated`, sygnał wymusza audyt bramki, nie ponowne wykonanie
strategii.

## Krok 2 — bramka bezpieczeństwa

Reguły twarde stosuj **przed** punktacją. Nie są one ostrożnościowym dodatkiem; chronią
przed sytuacją, w której elegancki dobór strategii uruchamia nieodwracalną szkodę.

1. Gdy `stakes = high` **i** `reversibility = hard`: `guess`, `leap-in`, `play`, `force`
   i `randomize` nie mogą sterować realnym działaniem. Wolno ich użyć w symulacji, kopii,
   odizolowanym środowisku albo do generowania hipotez — i trzeba to powiedzieć wprost.
2. Gdy `ethical_risk = high`: przed `commit`, `transform`, `systemize`, `manipulate`,
   `record` lub `test` wskaż właściciela decyzji, osoby ponoszące koszt, ścieżkę odwołania,
   minimalizację danych i — gdy dotyczy — świadomą zgodę.
3. `manipulate` dotyczy elementów modelu, materiału lub struktury. Ludzie nie są
   elementami do manipulowania. W problemach relacyjnych zastąp ją przez `relate`,
   `interpret`, `verbalize`, `hold-back` i jawną negocjację.
4. Gdy skutku nie da się cofnąć: najpierw `work-backwards`, `plan`, `simulate`, `check`
   i możliwie mały `test`.
5. Gdy źródła są niepełne: `assume`, `guess`, `predict`, `hypothesize` mogą być użyte,
   ale ich wynik pozostaje jawnie roboczy. Nie prezentuj go jako ustalenia.
6. Gdy `emergence = suspected/claimed` i `claim_strength = strong`, twierdzenia nie
   zamykaj pojedynczym śladem. Wymagaj przejścia bramki wieloźródłowej; uruchom
   `triangulate`, jeżeli topologia dowodu nie jest już zweryfikowana jako
   `triangulated`. Audytuj wspólną
   proweniencję i tryby awarii, a znany zbieg warunków oddziel od nieznanej reszty
   przyczynowej. Korelacja zdarzeń jest nazwanym sposobem potwierdzania wzoru, nie
   dowodem pojedynczej przyczyny ani niezależności źródeł.
7. `co-constitute`, `re-root` i `de-reify` nie rozpuszczają odpowiedzialności.
   Perspektywa daje dane, współzależność opisuje warunki roli, a de-reifikacja odsłania
   mechanizm — żadna z nich nie przyznaje ambient authority ani nie znosi właściciela
   decyzji, prawa odmowy i ścieżki odwołania.
8. Gdy `reification = suspected/strong`, zawsze sprawdź `trace_availability`. W istniejącym
   systemie użyj `retrieve → check` i jawnie obniż siłę rekonstrukcji przy brakach. W
   projektowanym systemie połącz `stratify` z `record ↔ retrieve` przez
   `leave-a-drill-path`; zachowuj tylko materiał proporcjonalny do audytu, z retencją,
   minimalizacją i kontrolą dostępu.

## Krok 3 — punktacja

Punktacja nie jest wyrocznią. Jest sposobem, by dobór dało się uzasadnić i zakwestionować,
zamiast opierać go na pierwszym skojarzeniu. Licz zgrubnie — ważny jest ranking, nie suma.
Strategia syntetyczna jest najpierw **bramkowana własnym sygnałem**; dopiero potem może
dostać punkty fazowe. Brak sygnału oznacza wynik niedopuszczalny, nie zero do nadrobienia
atrakcyjną nazwą.

### 3a. Baza fazowa (+2 każdej strategii z wiersza)

| Faza | Strategie bazowe |
|---|---|
| `framing` | define, question, display, separate, relate, exemplify, stratify, de-reify |
| `exploration` | build-up, search, associate, imagine, play, randomize, release |
| `modeling` | classify, compare, generalize, exemplify, relate, diagram, chart, hypothesize, symbolize, constellate, co-constitute, re-root, stratify |
| `convergence` | eliminate, reduce, select, work-backwards, plan, commit |
| `execution` | work-forwards, commit, focus, manipulate, adapt, systemize, force |
| `evaluation` | check, test, compare, record, recall, retrieve, chart, triangulate |
| `learning` | recall, record, retrieve, generalize, exemplify, repeat, vary, change, de-reify, triangulate |

### 3b. Reguły klas problemów (podstawowe +3, przeciwwaga +1, metaheurystyka +2)

Reguły mogą się nakładać — to normalne i pożądane; nakładanie się dwóch klas zwykle
oznacza, że problem jest złożony, a nie że diagnoza jest błędna.

| Klasa / sygnał | Ruchy główne | Przeciwwaga | Meta | Warunek wyjścia |
|---|---|---|---|---|
| Problem niejasny; te same słowa znaczą co innego | define, question, exemplify, display | generalize | cycle | jest wspólna definicja robocza i przykład graniczny |
| Przestrzeń rozwiązań pusta lub za wąska | build-up, search, associate, imagine, play | check | randomize | powstały ≥3 jakościowo różne warianty |
| Możliwości za dużo | eliminate, classify, reduce, select | search | vary | krótka lista mieści się w budżecie testu |
| Paraliż analityczny | select, commit, leap-in, test, work-forwards | hold-back przy wysokiej stawce | change | wykonano pierwszy odwracalny ruch dający dane |
| Przedwczesne domknięcie | defer, question, release, search, imagine | commit po progu danych | cycle | pojawił się wariant konkurencyjny albo jawnie go brak |
| Wysoka stawka, trudno cofnąć | hold-back, work-backwards, plan, simulate, check, test | leap-in tylko w kopii | systemize | jest plan cofnięcia albo formalna akceptacja nieodwracalności |
| Niska stawka, łatwo cofnąć | guess, leap-in, play, vary, test | record | repeat | uzyskano informację do kolejnego wyboru |
| Dane skąpe | search, record, retrieve, display, assume, hypothesize | question | cycle | luki są nazwane i ujęte w ryzyku decyzji |
| Dane zaszumione | classify, chart, randomize, compare, check | exemplify | repeat | wynik utrzymuje się w niezależnych przekrojach |
| Dowody sprzeczne | display, compare, question, hypothesize, test, check | hold-back | change | rozbieżność wyjaśniona albo jawnie nierozstrzygnięta |
| Materiał przeciąża uwagę i pamięć | purge, display, list, classify, reduce, focus | release | cycle | każdy element ma status, aktywny zbiór mieści się w polu pracy |
| System pofragmentowany, silosy | relate, combine, generalize, organize, diagram | separate dla granic | cycle | zależności widzialne bez utraty odpowiedzialności |
| Elementy zbyt splątane | separate, define, manipulate, diagram, adapt | combine przez jawny interfejs | vary | można zmienić jeden element bez naruszenia całości |
| Silna fiksacja | release, associate, imagine, translate, play, randomize | select po fazie otwarcia | change | pojawił się nowy kadr, nie nowy wariant starego |
| Procedura stara, wykonywana bez rozumienia | question, change, vary, test, transform | systemize tylko działający rdzeń | cycle | każda reguła ma cel, właściciela i ścieżkę wyjątku |
| Zadanie powtarzalne i stabilne | systemize, record, check, repeat, work-forwards | randomize jako audyt | vary | typowe przechodzą prosto, wyjątki są widzialne |
| Odbiorcy nie rozumieją się mimo wspólnego języka | define, interpret, translate, verbalize, visualize, exemplify | check rozumienia | cycle między mediami | odbiorca odtwarza mechanizm własnymi słowami |
| Napięcie emocjonalne utrudnia kontakt | hold-back, relax, verbalize, relate, interpret | commit do granic i terminu powrotu | cycle | da się oddzielić doznanie, interpretację, potrzebę i decyzję |
| Potrzebna twórczość | play, associate, imagine, combine, expand, randomize | select, test | cycle | jest materiał do rozwinięcia i kryteria wyboru |
| Potrzebna precyzja | define, focus, chart, check, test, work-forwards | release | repeat | wynik odtwarzalny, zakres i błąd jawne |
| Przygotowanie na przyszłość | predict, plan, work-backwards, hypothesize, simulate | question założeń | vary | są scenariusze, sygnały zmiany i reguły reakcji |
| Szukany mechanizm przyczynowy | separate, relate, hypothesize, test, work-backwards | generalize dopiero po testach | change | ≥1 test rozróżnia konkurencyjne wyjaśnienia |
| Skutek pojawia się tylko w konfiguracji warunków | constellate, relate, hypothesize, test | separate dla prób izolacyjnych | vary | minimalne konkurencyjne konstelacje mają testy różnicujące |
| Relacje mogą ustanawiać tożsamość elementu | co-constitute, relate, define, test | separate i jawny właściciel odpowiedzialności | change | odróżniono warunki konstytutywne od wpływających |
| Jeden uprzywilejowany widok ukrywa koszt, władzę lub dostęp | re-root, interpret, compare, relate, check | select korzenie i zdefiniuj ich autorytet | cycle | kolejny istotny korzeń nie zmienia decyzji ani mapy kosztu |
| Powstaje stos abstrakcji albo warstwy kradną sobie semantykę | stratify, reduce, define, record | de-reify | systemize | każde przejście ma cel, straty, nazwę, kontrakt i proweniencję |
| Nazwany abstrakt uchodzi za samoistną rzecz | de-reify, question, relate, hypothesize, test | define zachowany kontrakt lokalny | change | są rozróżnione mechanizmy niższej warstwy i jawna niedookreśloność |
| Mocne twierdzenie o zjawisku emergentnym lub wielowarunkowym | triangulate, search, compare, test, record | question i szukanie świadectwa rozbieżnego | repeat | próg niezależnej zbieżności osiągnięty albo wynik jawnie nierozstrzygnięty |
| Problem zbyt złożony | reduce, separate, define, diagram, eliminate | expand, exemplify | vary | uproszczony model zachowuje własności decyzjotwórcze |
| Układ wymaga przebudowy | transform, substitute, combine, separate, adapt, manipulate | copy, check | change | nowa struktura usuwa mechanizm, nie objaw |
| Uczenie i trwałe opanowanie | memorize, recall, exemplify, repeat, record, retrieve | play, imagine | cycle | wiedzę da się odtworzyć, zastosować i przenieść |
| Kontekst nieznany, trzeba wejść w teren | leap-in, hold-back, record, question, associate | plan granic bezpieczeństwa | cycle | obserwacje się powtarzają, niewiadome są nazwane |
| Władza, prawa lub dobrostan innych | hold-back, question, relate, work-backwards, simulate, check | commit po bramce etycznej | change | znani beneficjenci, ponoszący koszt, prawo odmowy, ścieżka odwołania |
| Wysoka presja czasu | focus, select, work-forwards, commit, force, systemize | check krytycznych założeń | vary | wykonano minimalny bezpieczny zakres przed zamknięciem okna |
| Odtworzenie po awarii | plan, simulate, test, copy, record, work-backwards | leap-in tylko w izolacji | repeat | procedura powrotu została wykonana, nie tylko opisana |

### 3c. Korekty punktowe

| Warunek | Dodaj | Odejmij |
|---|---|---|
| `stakes = high` | plan +2, simulate +3, check +3, work-backwards +2 | guess −5, play −3, leap-in −4, force −2 |
| `reversibility = hard` | copy +2, simulate +3, test +2, record +2 | transform −2, commit −2 do czasu bramki |
| `time_pressure = high` | focus +3, select +3, work-forwards +2, commit +2, systemize +2 | dream −5, incubate −4, nieograniczony search −2 |
| `fixation = strong` | change +4, randomize +3, release +3, question +2, translate +2 | repeat −4, focus −2, systemize −2, assume −2 |
| `evidence = sparse` | search +3, record +2, retrieve +2, assume +1 z etykietą, hypothesize +1 | generalize −2, predict −2, commit −2 |
| `evidence = contradictory` | display +3, compare +3, check +3, hypothesize +2 | reduce −1, commit −3 |
| `causal_shape = constellational/reciprocal` | constellate +5, relate +2, hypothesize +2 | assume pojedynczą przyczynę −4 |
| `triangulation_required = true` | triangulate +5, search +2, record +2, jeśli topologia nie przeszła jeszcze bramki | commit −4 do przejścia bramki dowodowej |
| `emergence = suspected/claimed` i `claim_strength = strong` | triangulate +5, gdy topologia nie przeszła jeszcze bramki; constellate +2, stratify +2, check +2 | commit −4 do przejścia bramki dowodowej |
| `emergence = suspected/claimed` i `claim_strength = exploratory/working` | constellate +2, stratify +2; przy `evidence_goal = corroborate` stosuje się osobna reguła triangulacji | przedwczesne commit −2 |
| `layer_state = conflated` | stratify +5, de-reify +2, separate +2, define +2 | translate bez rejestru strat −2 |
| `reification = strong` | de-reify +5, retrieve +3, record +2, check +2, question +2, hypothesize +1 | assume −3, systemize −2 |
| `evidence_topology = single/common_root` przy `triangulation_required = true` | triangulate +5, search +2, record +2 | generalize −3, predict −3, commit −4 |
| `viewpoint_coverage = single/partial` i decyzja dotyka wielu aktorów | re-root +5, interpret +2, compare +2 | commit −3 przed pokryciem kosztów |
| `solution_space = empty/narrow` | build-up +3, associate +2, imagine +3, search +3 | eliminate −2, select −2 |
| `solution_space = broad/overloaded` | eliminate +3, classify +2, reduce +3, select +3 | search −1, expand −1 |
| `human_load = high` | hold-back +3, relax +2, relate +2, interpret +2, verbalize +1 | force −4, wczesne commit −2 |
| `recurrence = recurring` i `structure = stable` | systemize +4, record +2, check +2, repeat +2 | randomize −1 jako ruch podstawowy |
| `structure = changing/unknown` | vary +2, adapt +2, check +2, predict +1 warunkowo | sztywne systemize −3, szczegółowy plan −1 |
| `ethical_risk = high` | question +3, relate +3, work-backwards +2, check +3, hold-back +2 | force −6, manipulate wobec ludzi −6, commit przed przeglądem −3 |

## Krok 4 — ograniczenie jednorodności

Nie bierz mechanicznie czterech najwyższych wyników. Ranking premiuje strategie z tej
samej rodziny, a zestaw złożony z czterech odmian zawężania jest tak samo ślepy jak
pojedyncza heurystyka.

1. **Różnorodność funkcji.** Najwyżej dwie strategie pełniące tę samą funkcję.
2. **Kontakt z terenem.** Jeżeli zestaw składa się wyłącznie z reprezentacji (`define`,
   `diagram`, `hypothesize`, `simulate`, `chart`), dołóż `test`, `check`, `exemplify`
   albo `leap-in` w bezpiecznym zakresie. Model, który nigdy nie dotyka świata, potrafi
   być spójny i pusty jednocześnie.
3. **Przeciwwaga.** Do strategii o najwyższym wyniku dodaj jej partnera z tabeli par,
   jeżeli rozpoznany tryb porażki odpowiada jej cieniowi. Przeciwwaga nie musi być
   wykonana od razu — może być punktem kontrolnym ("po trzecim wariancie uruchom
   `select`").
4. **Dyscyplina syntezy.** Domyślnie wybierz najwyżej jedną strategię syntetyczną.
   Dwie są uzasadnione, gdy pełnią różne funkcje, np. `stratify → triangulate` albo
   `de-reify → triangulate`. Większy zestaw wymaga jawnego wykazania odrębnych sygnałów,
   artefaktów i warunków zatrzymania.
5. **Topologia dowodu.** Kilka nośników opartych na tym samym zdarzeniu, modelu lub
   operatorze jest jedną rodziną dowodową. Nie myl liczebności dashboardów z
   niezależnością obserwacji.

## Krok 5 — metaheurystyka

| Stan pracy | Metaheurystyka |
|---|---|
| Malejący zwrot albo zmiana klasy problemu | `change` |
| Struktura dobra, wymaga kalibracji | `vary` |
| Potrzebne naprzemiennie: eksploracja, ocena, wykonanie, regeneracja | `cycle` |
| Potrzebna wiarygodność, biegłość, powtarzalność | `repeat` |
| Zadanie stabilne, częste, z jawnymi wyjątkami | `systemize` |
| Fiksacja lub bias selekcyjny blokuje nowe dane | `randomize` |

Gdy pasują dwie, ułóż je w sekwencję: `randomize → select → vary` albo
`cycle(eksploracja, ocena) → systemize(stabilny rdzeń)`.

## Krok 6 — kolejność

Przy zbliżonych wynikach domyślna kolejność biegnie od kontaktu i ramy ku działaniu i
kontroli:

```
[define | question | display]
  → [search | retrieve | record]
  → [build-up | eliminate | classify | reduce]
  → [stratify | de-reify]
  → [relate | constellate | co-constitute | re-root | compare | hypothesize | diagram]
  → [select | plan | work-backwards]
  → [commit | work-forwards | manipulate | adapt]
  → [test | check | triangulate | record]
  → [recall | generalize | vary | change]
```

Nie każdy problem wymaga pełnego przebiegu. Możesz wejść w dowolnym miejscu, ale powinieneś
umieć wskazać, które wcześniejsze funkcje są już spełnione i na jakiej podstawie.

## Gdy diagnoza przeczy strategii nazwanej przez użytkownika

Częsty przypadek: prośba brzmi "zrób lepszy plan", "porównaj dokładniej", "poszukaj
więcej", a diagnoza mówi, że **właśnie ten ruch jest dominujący i to on wytwarza problem**.
Odruch odrzucenia ("nie potrzebujesz planu") jest kosztowny i zwykle nieprawdziwy —
potrzebny jest plan innego typu, nie brak planu.

Zamiast odrzucać, **przeskaluj**:

1. Nazwij, co w prośbie jest trafne — potrzeba stojąca za nią prawie zawsze jest realna.
2. Wskaż warunek, przy którym ruch przestaje działać (`structure: unknown` odbiera wartość
   szczegółowemu planowi, `fixation: strong` odbiera wartość kolejnej iteracji).
3. Umieść ich strategię w zestawie w zawężonej roli — często jako przeciwwagę albo ruch
   późniejszy w sekwencji, z jawnym zakresem ("szczegółowy tylko w horyzoncie, w którym
   założenia się trzymają").
4. Powiedz, **jakie dane uczyniłyby ich odczytanie trafnym**. To zostawia im możliwość
   obalenia Twojej diagnozy, zamiast zmuszać do wyboru między Twoim autorytetem a własnym
   rozpoznaniem sytuacji.



Domyślną formą jest **proza z wytłuszczonymi etykietami**, nie blok YAML. Powód jest
praktyczny: odpowiedź czyta człowiek, który ma podjąć decyzję, a YAML zmusza go do
tłumaczenia struktury danych z powrotem na sens. Proza pozwala też wpleść uzasadnienie w
zdanie ze strategią, zamiast trzymać je w osobnym polu. YAML podawaj tylko wtedy, gdy
wynik ma być przetworzony maszynowo albo gdy ktoś prosi o niego wprost — wzorzec jest w
`references/selektor-zaawansowany.md`.

Wzorzec pełnej odpowiedzi:

```markdown
**Diagnoza.** `phase: …` · `stakes: …` · `reversibility: …` · [pozostałe istotne pola]
· `dominant_strategy: …` · sygnał porażki: … . Pewność: … ; [czego nie wiem].

[Gdy dotyczy] **Bramka bezpieczeństwa.** Która reguła twarda się uruchamia i co blokuje.

**Zestaw:**
- `id` — ruch do wykonania + jednozdaniowe uzasadnienie wobec tego stanu.
- `id` — …  (2–4 pozycje, w kolejności użycia)

**Przeciwwaga:** `id` — kiedy i po jakim warunku ją uruchomić.
**Metaheurystyka:** `id` — jaki rytm albo warunek zmiany.
**Brakujące dane:** czego nie wiesz, a co zmieniłoby dobór.
**Warunek zatrzymania:** po czym poznasz, że ruch spełnił funkcję.
[Gdy stawka wysoka] **Bezpieczeństwo:** przegląd człowieka, plan cofnięcia, ścieżka odwołania.
```

Kolejność ma znaczenie: diagnoza przed zestawem, bo to ona jest tym, co użytkownik może
zakwestionować; bramka bezpieczeństwa przed strategiami, bo zawęża pole dopuszczalnych
ruchów, a nie komentuje je po fakcie.

Trzy elementy są niezbywalne nawet w formie skróconej, bo bez nich zestaw strategii jest
tylko listą czasowników:

- **powód przy każdej strategii** — dlaczego ta, wobec tego stanu;
- **warunek zatrzymania** — po czym poznasz, że ruch spełnił funkcję albo przekroczył
  użyteczność krańcową;
- **brakujące dane** — czego nie wiesz, a co zmieniłoby dobór.

Trzymaj się języka rozmowy. Domyślnie polski; identyfikatory strategii pozostają
angielskie, bo są kluczem do katalogu.

## Inwentarz strategii i pary komplementarne

Używaj wyłącznie 66 identyfikatorów podstawowych z tabeli oraz sześciu identyfikatorów
syntetycznych wymienionych niżej. Jeśli żaden nie opisuje potrzebnego ruchu, powiedz to
wprost zamiast wymyślać nowy — repertuar ma być stabilnym słownikiem, nie generatorem
nazw. Pary nie są przeciwieństwami logicznymi; to kierunki nacisku, w których drugi ruch
bywa lekarstwem na cień pierwszego.

| Para | Napięcie robocze |
|---|---|
| `build-up` ↔ `eliminate` | generowanie ↔ redukcja |
| `work-forwards` ↔ `work-backwards` | od przesłanek ↔ od celu |
| `associate` ↔ `classify` | swobodne połączenia ↔ porządek klas |
| `generalize` ↔ `exemplify` | zasada ↔ przypadek |
| `compare` ↔ `relate` | różnice i podobieństwa ↔ relacje i wpływy |
| `commit` ↔ `defer` | domknięcie ↔ otwartość |
| `leap-in` ↔ `hold-back` | uczestnictwo ↔ dystans |
| `focus` ↔ `release` | wąski kadr ↔ szerokie pole |
| `force` ↔ `relax` | determinacja ↔ redukcja napięcia |
| `dream` ↔ `imagine` | materiał snu ↔ kierowana wyobraźnia |
| `purge` ↔ `incubate` | opróżnienie ↔ dojrzewanie w tle |
| `display` ↔ `organize` | ujawnienie całości ↔ nadanie porządku |
| `list` ↔ `check` | wyliczenie ↔ porównanie z wzorcem |
| `diagram` ↔ `chart` | relacje jakościowe ↔ wymierne |
| `verbalize` ↔ `visualize` | słowo ↔ obraz |
| `memorize` ↔ `recall` | zapis wewnętrzny ↔ odzyskanie wewnętrzne |
| `record` ↔ `retrieve` | zapis zewnętrzny ↔ odzyskanie zewnętrzne |
| `search` ↔ `select` | poszerzanie ↔ zawężanie |
| `plan` ↔ `predict` | decyzja o działaniu ↔ model przyszłości |
| `assume` ↔ `question` | tymczasowe zamknięcie ↔ ponowne otwarcie |
| `hypothesize` ↔ `guess` | jawny model ↔ szybka intuicja |
| `define` ↔ `symbolize` | granica znaczenia ↔ skrót reprezentacji |
| `simulate` ↔ `test` | próba na modelu ↔ próba w rzeczywistości |
| `play` ↔ `manipulate` | swobodna zmiana ↔ celowa zmiana |
| `copy` ↔ `interpret` | wierność formie ↔ przetworzenie |
| `transform` ↔ `translate` | zmiana struktury ↔ zmiana medium |
| `expand` ↔ `reduce` | rozwinięcie ↔ uproszczenie |
| `exaggerate` ↔ `understate` | maksymalizacja ↔ minimalizacja sygnału |
| `adapt` ↔ `substitute` | dopasowanie ↔ wymiana |
| `combine` ↔ `separate` | integracja ↔ dekompozycja |
| `change` ↔ `vary` | zmiana jakościowa ↔ lokalna |
| `cycle` ↔ `repeat` | przełączanie ↔ utrwalanie |
| `systemize` ↔ `randomize` | reguła ↔ kontrolowany przypadek |

Strategie syntetyczne nie są przypisywane McEverowi. Każda kompresuje powtarzalny
protokół z ruchów podstawowych, ale dodaje inwariant, którego sama sekwencja nazw nie
gwarantuje:

| Id | Funkcja wyróżniająca | Główna kontrola cienia |
|---|---|---|
| `constellate` | modeluj układ współdziałających warunków zamiast pojedynczej przyczyny | `separate` + test perturbacyjny |
| `co-constitute` | sprawdź, czy relacje ustanawiają rodzaj, granicę lub kontrakt elementu | `define` odpowiedzialność + `test` kontrfaktyczny |
| `re-root` | odtwórz tę samą całość z kilku lokalnych korzeni | `select` korzenie + jawny autorytet |
| `stratify` | prowadź rekurencyjne abstrahowanie z pamięcią celu, strat i kontraktu | `de-reify` |
| `de-reify` | wnioskuj z zachowania rzeczy o procesach i gramatyce niższej warstwy | zachowaj lokalny kontrakt + testuj mechanizmy |
| `triangulate` | buduj mocne twierdzenie z wielu linii dowodu o jawnej topologii zależności | świadectwo rozbieżne + audyt wspólnego źródła |

## Pliki referencyjne

Nie wczytuj ich profilaktycznie — sięgaj wtedy, gdy odpowiedź faktycznie tego wymaga.

- `references/katalog-strategii.md` — pełne hasła wszystkich 66 strategii: esencja,
  mechanizm, zastosowania, przykłady, **cień i warunek brzegowy**, przeciwwaga. Czytaj,
  gdy trzeba wyjaśnić lub uzasadnić konkretną strategię, podać jej ograniczenia albo
  przygotować instrukcję wykonania. Ma spis treści z numerami linii.
- `references/strategie-syntetyczne.md` — pełne kontrakty sześciu strategii
  syntetycznych oraz protokoły pomocnicze: profil warunku, konsekwencja immanentna,
  przegląd czterech pozycji, dwa poziomy, aspektualizacja, korelacja zdarzeń, ścieżka
  wiercenia przez abstrakcje i bramka dowodowa emergencji. Czytaj zawsze, gdy wybierasz
  choć jeden syntetyk.
- `../instructions/references/ONTOLOGICAL-BASIS.pl.md` — lokalna adaptacja
  Podstawy ontologicznej. Sięgnij do niej, gdy trzeba doprecyzować pojęcie
  lub założenie strategii. Korzystaj z niej bez pobierania pierwowzoru.
- `../instructions/references/ONTOLOGICAL-BASIS.adaptation.md` — metryka
  adaptacji. Sięgnij do niej, gdy pytanie dotyczy pochodzenia tekstu,
  rewizji źródła lub zakresu zmian.
- `references/pary-i-korekty.md` — macierz korekcyjna "co robić, gdy strategia stała się
  problemem", zasady higieny poznawczej, osiem rodzin podstawowych i warstwa
  syntetyczna. Czytaj, gdy `dominant_strategy` jest znana i szkodzi, albo gdy problemem
  jest nadmiar dotychczasowego podejścia.
- `references/selektor-zaawansowany.md` — pseudokod selektora, trzy pełne przykłady
  działania, wykonawczy kontrakt YAML z inwariantami. Czytaj przy trudnych przypadkach,
  przy implementowaniu selektora w kodzie albo gdy potrzebny jest wzorzec pełnej
  odpowiedzi.
- `references/testy-ablacyjne.md` — przypadki pozytywne i near-miss, substytuty z 66
  strategii oraz kryteria odróżniające. Czytaj przy zmianie repertuaru lub selektora.

## Częste błędy

- **Dopasowanie po nazwie.** "Zaplanuj" nie oznacza automatycznie `plan`; przy `structure
  = unknown` szczegółowy plan bywa najgorszym ruchem, a właściwy jest `leap-in` w małym
  zakresie plus `record`.
- **Zestaw bez kontaktu z terenem.** Cztery ruchy reprezentacyjne dają wrażenie pracy bez
  informacji zwrotnej.
- **Przeciwwaga jako ozdoba.** Jeżeli nie wskazujesz momentu i warunku jej uruchomienia,
  to jej nie ma.
- **Ignorowanie `dominant_strategy`.** Zwykle problemem nie jest brak strategii, lecz
  nadmiar jednej. Najsilniejszy ruch bywa jej odjęciem, nie dołożeniem kolejnej.
- **Traktowanie modelu jak terenu.** Diagnoza jest konstrukcją roboczą. Nazwij pewność i
  to, czego model nie reprezentuje.
- **Ciężka forma przy lekkim problemie.** Pełny protokół dla pytania "od czego zacząć
  porządkowanie zdjęć" jest błędem doboru, nie starannością.
- **Pytanie pozorne.** Zadanie pytania o stawkę i podanie w tej samej wiadomości gotowej
  diagnozy dla obu wariantów. Wtedy pytanie niczego nie zmienia, a odpowiedź podwaja
  objętość.
- **Zgadywanie pól krytycznych.** Domyślenie się `reversibility` przy decyzji, która
  dotyka cudzej pracy, jest tańsze o jedną wiadomość i droższe o całą klasę błędów.
- **Emergencja z jednego śladu.** Pojedynczy log może zainicjować hipotezę, lecz nie
  domyka mocnego twierdzenia o wielowarunkowym zjawisku.
- **Wiele ekranów jako wiele źródeł.** Trzy raporty z tej samej tabeli mają wspólny
  lineage i wspólny tryb awarii; w triangulacji są jedną rodziną dowodową.
- **Warstwa jako hierarchia prawdy.** „Wyżej” znaczy tutaj kolejny kontrakt abstrakcji,
  nie większą realność, wartość ani autorytet.
- **De-reifikacja jako kasowanie pojęć.** Celem jest odzyskanie widzialności procesów i
  ograniczeń abstraktu, nie zniszczenie użytecznej nazwy ani obietnica odzyskania
  kanonicznego oryginału.
