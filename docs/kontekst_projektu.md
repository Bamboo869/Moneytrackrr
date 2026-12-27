# Money Tracker – kontekst projektu (wiedza dla Projects)

## 1. Czym jest projekt
Money Tracker to jednoplikowa aplikacja HTML/CSS/JS do osobistych finansów. Działa w całości w przeglądarce (localStorage), bez backendu. Hostowana na Netlify (*.netlify.app). Używa jej użytkownik i jego partner. Język użytkownika: polski (strefa Europe/Warsaw). Aplikacja ma też wersję EN.

Aktualna wersja: **0.20** (v0.20: Google AdSense `ca-pub-6452210585951054` – meta tag + `site/ads.txt`; skrypt adsbygoogle.js ładowany dynamicznie (ostatni blok `<script>`) dopiero w widokach news/guides/reader, nigdy w trackerze; sloty: boczny w Aktualnościach 9044593339 (`#newsAd`), pod artykułem 2475490560 (bez tagu „Aplikacja”); ramka „Reklama” widoczna dopiero przy `data-ad-status=filled`; Auto ads WYŁĄCZONE; zgoda cookies = Google Privacy & messaging (certyfikowany CMP); regulamin pkt 4 uzupełniony o reklamy. v0.19.x: język z przeglądarki przy 1. wizycie, Cloudflare Web Analytics (auto), favicon, poprawki przewijania na telefonie. v0.19: Home – blok `.hm-hero` (nagłówek „emocjonalny”, CTA, 6 kafelków zalet `.hm-usp`), aktualizacje zwinięte do jednej linii `#hmUpdToggle` (rozwija `#homeUpdates`, `hidden`); poradnik instalacji PWA `t5` z ilustracjami `site/img/t_inst_*` (generowane z HTML w Playwright); po zmianie języka `setLang` odświeża `renderContent()` i otwarty artykuł (ostatni blok `<script>`); pasek czytania `spy()` = 100%, gdy koniec artykułu widoczny lub strona przewinięta do końca; `<title>` „Money Trackrr”. Hosting: **Cloudflare Workers** (statyczne pliki z `site/`, konfiguracja `wrangler.jsonc` w katalogu głównym repo, auto-deploy z GitHuba), domena **moneytrackrr.app** (Cloudflare); Netlify (money-trackrr.netlify.app) zatrzymany na v0.17 – skończyły się kredyty. v0.18: prawdziwe aktualności (4 newsy z 10–15.10.2026: ropa/Ormuz, inflacja+RPP, Fed/EBC, płaca minimalna 2027) i nowe poradniki (obligacje, długi + 4 poradniki do aplikacji ze zrzutami w `site/img/t_*.jpg`); dawne 3 „newsy” edukacyjne przeniesione do poradników; okładki i zdjęcia z Unsplash (hotlink `images.unsplash.com`, licencja Unsplash); źródła tekstów w `docs/artykuly/*.md` (pierwsza linia tytuł, druga lead, `---`, treść), wstrzykiwane do `DEFAULT_ARTICLES` skryptem `python3 docs/artykuly/build.py` uruchamianym z katalogu repo; nowe tagi Praca/Długi/Aplikacja w `TAG_STYLE` + EN; nagłówek strony „Money Trackrr” (zakładka i stopka nadal „Money Tracker”). v0.17: waluty PLN/EUR/USD – `S.currency`, `fmt()` i `curSuf()` zależne od waluty (w EN symbol przed kwotą: $1,234.56), etykiety „(zł)” podmieniane przez `label[data-lbl]`, okno przeliczenia po kursie NBP (fallback EUR 4,25 / USD 3,90) w module waluty, wybór waluty w kreatorze; Pieniążek: grupy zakupów bez stałych opłat, cel przyspieszany tylko powtarzalnymi zakupami. v0.16.2: reguła tempa kategorii w Pieniążku wymaga ≥3 operacji w miesiącu; odstęp ikony zakładek na komputerze; dane pokazowe w `showcase/` (generator w historii czatu). v0.16.1: na dotyku układarka okien przeciąga tylko za uchwyt ⠿ (`pointerType!==mouse`), kafelki w jednej kolumnie; lista operacji `.tx` zwarta z odstępami; propozycja samouczka tylko po pierwszej konfiguracji; `.tour` z-index 5500. v0.16: wersja mobilna – blok CSS `@media(max-width:700px)` na końcu `<style>` (dolny pasek z zakładek `.tabs`, nagłówek nieprzyklejony, kalendarz `minmax(0,1fr)`, karty 2 w rzędzie, okna jako arkusz od dołu, inputy 16px dla iOS) + skrypt: ikony zakładek `.ti/.tl`, `html[data-view]`, pływający przycisk `.m-fab` (otwiera `openDayModal(dziś)`), „pokaż wszystkie aktualizacje” na Home. Flaga powrotu po samouczku w localStorage `mt_tour_after` (sessionStorage bywał gubiony przy reload). v0.15.1: v0.15.1: część samouczka „Pokaż ustawienia” – `SET_STEPS()` z polem `st` (none/local/global) otwierającym odpowiednie okno ustawień, `el()` dla celów bez id; wzmianka o liniach w kalendarzu i personalizacji. v0.15: samouczek z Pieniążkiem – ostatni blok `<script>`, `startTour()`, kroki w `STEPS()` (pomijane, gdy okno ukryte), dane przykładowe `demoData()`; prawdziwe dane kopiowane do `mt_tour_backup` i przywracane skryptem w `<head>` przy następnym wczytaniu (koniec samouczka = reload); propozycja po kreatorze (owinięty `finishWiz`), przycisk w ustawieniach trackera `#btnTour`; `window.__coinSvg` z modułu Pieniążka. v0.14: v0.14: zgoda na regulamin jako przycisk `.terms-btn` (ukryty checkbox `#wzTerms`), gotowe układy `PRESETS` (simple/planner/full) + `applyPreset()` w kroku 2 kreatora, domyślnie Planista; Pieniążek ukryty podczas kreatora. v0.13.1: v0.13.1: ikona ustawień trackera po lewej stronie nagłówka, bez rezerwowania miejsca po prawej. v0.13: Pieniążek na Home, w Aktualnościach, Poradnikach i artykule – tylko zaprasza do trackera (`TEASE`, 3 teksty na sekcję, przycisk `data-coin-go` przenosi do trackera i otwiera porady); prawdziwe porady wyłącznie w trackerze; wpisy u12–u12.3 scalone w jeden wpis u13 na Home. v0.12.3: v0.12.3: porady wyłącznie kontekstowe – reguły a–h w `candidates()` (duża wpłata na cel, cel bez planu, duży zakup, mało do wypłaty, wpływ pensji, brak celu, udział rachunków, podsumowanie miesiąca); kategorie oszczędnościowe (`goal_savings`, `invest`) i rachunki wyłączone z prognoz tempa; przycisk `#btnLocalSettings` jako ikona ⚙️, stałe miejsce na monetę w nagłówku trackera. v0.12.2: moneta `.coin-dock` po prawej od całej strony (≥1420px w marginesie, `right:-64px`), porada w chmurce `.coin-bubble` w `.coin-bubble-slot` nakładanej na treść; śpiący Pieniążek (brak porad albo ukryty na dziś) z możliwością obudzenia; licznik dni z rzędu `S.coin.streak`; zamykanie kliknięciem obok i Esc; stan na `<html>` (klasy coin-on, coin-hint-on); odręczne dopiski czcionką Caveat (Google Fonts) przy monecie i przy „Buy me a coffee”. v0.12: „Pieniążek” – codzienna porada; ostatni blok `<script>`; sloty `.coin-slot` na Home i w trackerze; reguły w `candidates()`, stan w `S.coin`; teksty generowane funkcją `L(pl,en)` zamiast słownika; `render` owinięty, żeby odświeżać poradę). Wcześniej v0.11 (v0.11: PWA – `site/manifest.webmanifest`, `site/sw.js`, ikony w `site/icons/`, przycisk 📲 `#btnInstall`, klasa `body.is-offline` i `.offline-note` w Aktualnościach/Poradnikach/artykule; v0.10.1: przyklejony spis kropek – `stickyH()` uwzględnia `.hero`). Wcześniej v0.10 (v0.10: słownik EN dla czytnika artykułów, list i panelu autora/publikacji – dopisany blok `Object.assign(I18N_EN.exact,…)` + `I18N_EN.rx.push(…)` zaraz po definicji słownika; administrator w regulaminie: „Tommy”, e-mail nadal do uzupełnienia). Wcześniej v0.9: (plik `claude/money_tracker_v9.html` w projekcie, ok. 5050 linii, 8 bloków `<script>`). v0.9 = poprawka porównania z poprzednim okresem w oknach podsumowania (`deltaInfo`): przy |zmianie| ≥ 300% pokazuje krotność i różnicę kwotową (▲ ×151 (+4500,00 zł)), przy zmianie znaku samą różnicę kwotową.

**Repozytorium:** github.com/Bamboo869/Moneytrackrr (prywatne, gałąź `main`). Źródło prawdy dla kodu: `site/index.html` w repo (Netlify publikuje folder `site/`; `docs/` nie trafia na stronę) (aktualna wersja aplikacji), dokumentacja w `docs/`. Każda wersja = commit z opisem. Na początku nowego czatu: podłączyć repo (add_repo Bamboo869/Moneytrackrr), sklonować i pracować na `site/index.html`. Opublikowane treści (content.json, artykuly/, poradniki/, img/, sitemap.xml, rss.xml, robots.txt) też muszą leżeć w `site/`, inaczej wdrożenie z GitHuba je skasuje.

## 2. Funkcje (stan v0.9)
- Operacje: dodawanie, edycja, szybkie dodawanie, usuwanie z cofnięciem (undo), filtry, wyszukiwarka, import CSV.
- Kalendarz z kropkami kolorów kategorii; okno dnia z zwijaną sekcją „Zaplanowane”.
- Operacje planowane i cykliczne, przycisk „Zaksięguj teraz” (zielony ptaszek), automatyczne księgowanie, przypomnienia.
- Kategorie edytowalne i usuwalne, kolory propagują się do kalendarza i wykresów.
- Okna podsumowań powiązane z kategoriami (Saldo nieusuwalne), ikona (i) w prawym górnym rogu, porównanie z poprzednim okresem.
- Budżety, cele oszczędnościowe (cykliczne wpłaty, prognoza liczby miesięcy do celu), konta i przelewy (wybór ikony konta).
- Wykresy z własnym wyborem dnia/miesiąca/roku; okno średnich wydatków.
- 4 motywy: jasny, kremowy, ciemny, północny (przy pierwszym uruchomieniu żaden nie jest wybrany).
- Zwijanie i ukrywanie okien; ustawienia globalne vs lokalne.
- PL/EN dla całej strony; format daty `01.01.2026` lub „1 stycznia 2026”.
- Zakładki: Home (aktualności, aktualizacje, plany), Poradniki, Regulamin (brak odpowiedzialności, to nie bank).
- Panel autora: dodawanie/edycja artykułów i treści Home, publikacja jako ZIP.
- Pełne strony artykułów (aktualności, poradniki): okładki, galerie, spis treści w formie kropek z scroll-spy po lewej, reklama tylko w aktualnościach (lewa strona), sugestie po prawej. Ambicja: ruch 10 000+ odwiedzin miesięcznie.

## 3. Architektura
- Jeden plik HTML. Dane w localStorage:
  `money_tracker_tx_v3`, `money_tracker_rec_v3`, `mt_settings_v1`, `mt_cats_v1`/`mt_cats_v2`, `mt_cards_v1`, `mt_budgets_v1`, `mt_goals_v1`, `mt_accounts_v1`, `mt_transfers_v1`, `mt_content_draft`, `mt_admin_h` (hash SHA-256 hasła autora).
  sessionStorage: `mt_admin`. Obrazy: IndexedDB `mt_images`.
- Skrypty ładowane kolejno; późniejsze nadpisują wcześniejsze funkcje przez ponowne przypisanie (np. `render`, `openWallet`, `fillAccSelects`, `saveCat`, `bookRec`, `recRow`, `renderRecurring`, `openGuide`, `saveArticle`, `publishFiles`). Kolejność bloków: oryginał v3 → v4 (+i18n) → v5 → v6 → seeds (`DEFAULT_ARTICLES`) → v7 → v8.
- i18n: tłumaczenie węzłów tekstowych DOM i atrybutów przez MutationObserver; słownik `I18N_EN.exact` + `.rx`; funkcje `LANG`, `setLang`, `trStr`, `trWalk`, `trRestore`. `Date.prototype.toLocaleDateString` i `Intl.NumberFormat` są spatchowane pod język.
- Treści: obiekt `CONTENT` (artykuły `kind: news|guide`, cover, gallery, featured, pola EN; announcements, updates, plans, site{baseUrl, author, ad}). Wczytywany z `content.json` (fetch), szkic autora w localStorage. Wpisy updates/plans mają opcjonalne `titleEn`/`textEn`.
- Publikacja = pobierany ZIP (content.json, sitemap.xml, robots.txt, rss.xml, HTML artykułów w `/artykuly/` i `/poradniki/`, `/img/*.jpg`) przeciągany na Netlify. ZIP budowany własnym mini-writerem (`makeZip`, `crc32`).
- Czytnik artykułów: `mdFull` (markdown-lite: `## rozdział`, `![alt](img:id lub https)`), spis kropek + `spy()`, `stickyH()`, lightbox, `coverFor()` (gradient SVG wg tagu).
- Inne ważne funkcje: `recPaid(r,ym)` (sprawdza też przelewy), `goalForecast(g)`, `wireForm(f)`, stan czytnika `RD`, ustawienia wykresów `chartP`, ustawienia średnich `S.avg`, `defContent()`, `deltaInfo(c,val)`/`prevInView`/`prevLabel` (porównanie okresów), `APP_VERSION`.

## 4. Pułapki (nauczone na błędach)
1. Podgląd w sandboxowanym iframe blokuje wysyłanie formularzy (brak `allow-forms`) → formularze obsługuje `wireForm()` (click/Enter ręcznie). Nie wracać do natywnego `submit`.
2. localStorage może być zablokowany → shim + `safeSet`; zawsze try/catch.
3. Wstrzykiwanie kodu przed końcem dokumentu: używać `rindex('</body>')`, nigdy `replace('</body>')`, bo szablony artykułów zawierają `</body>`.
4. W template literalach pisać `<\/script>`, inaczej skrypt się ucina („Unexpected end of input”).
5. Menu/popovery: jeden `#floatMenu` w `body` (nie wewnątrz modala – były ucinane); zamykanie przy scrollu chronione znacznikiem `__fo`.
6. Okna mają stałą wysokość z suwakiem tylko przy przepełnieniu; pary okien równej wysokości (`align-self:stretch`, `max-height:640px`).
7. Przesuwanie dat na wykresach: `chShift` przycina dzień do końca miesiąca.
8. Po każdej zmianie sprawdzać składnię każdego bloku `<script>` (`node --check`) i testować w Chromium/Playwright. W testach Playwright najpierw zamknąć/ukryć kreator powitalny (zasłania stronę i rozmywa tło).
9. Nowe teksty UI zawsze dopisywać do słownika EN, inaczej wersja angielska zostaje po polsku.
10. `DEFAULT_UPDATES` działa tylko, gdy `content.json` (Netlify) i szkic autora nie mają własnej listy updates (`normContent` bierze niepustą listę z content.json). Po wdrożeniu nowej wersji dopisać wpis aktualizacji w panelu autora i opublikować, inaczej nie pojawi się na Home.
12. **Service worker:** przy każdej nowej wersji podbić `CACHE` w `site/sw.js` (np. `mt-v0.12`). Strategia „najpierw sieć” – nowa wersja ładuje się od razu, gdy jest internet; użytkownik dostaje toast „Dostępna nowa wersja – Odśwież”. SW działa tylko przez https/localhost (nie z pliku, nie w podglądzie). Test offline: lokalny `python3 -m http.server` + Playwright `context.set_offline(True)`.
14. **Nazwy funkcji w IIFE:** lokalna funkcja o nazwie globalnej (np. `go`) przesłania globalną – w v0.15 samouczek miał własne `go()` i nie przełączał widoku. Do globalnych funkcji z wnętrza modułów odwoływać się przez `window.go` albo nadawać lokalnym unikalne nazwy.
13. **Publikacja artykułów:** Netlify wdraża teraz z GitHuba (folder `site/`). Nie przeciągać ZIP-a z panelu na Netlify (nadpisałby sw.js/manifest i zniknąłby przy następnym commicie). Pliki z ZIP-a (bez index.html) wrzucić do `site/` w repo – do czasu backendu (Etap 2).
11. Stopka wersji ma swój wpis w słowniku EN („© Money Tracker · wersja X”) – podbijać oba.
15. **Wzorce tłumaczeń (`I18N_EN.rx`) a wydajność (v0.20.3):** wzorzec z kilkoma `(.+)` potrafił na długim tekście zawiesić stronę po angielsku na 6 s (komputer) do 26 s (telefon). Teraz `trStr` pomija wzorce dla tekstów dłuższych niż 240 znaków. Nowe wzorce pisać z klasami typu `[^:]+` zamiast `.+`, a po zmianach mierzyć ładowanie w wersji EN (Playwright z `locale='en-US'` i dławieniem CPU 4×).
18. **Stałe strony artykułów (v0.22, SEO):** `python3 docs/artykuly/build.py` po zbudowaniu `DEFAULT_ARTICLES` uruchamia `pages.py`, który generuje `site/a/<slug>/`, `site/en/a/<slugEn>/`, spisy (`/aktualnosci/`, `/poradniki/`, `/en/news/`, `/en/guides/`), `/o-nas/`, `/en/about/` i **nadpisuje `site/sitemap.xml`**. Teksty krótsze niż 1200 znaków dostają `noindex` i nie trafiają do mapy. `slugEn` jest dopisywany do danych aplikacji (link „stała strona” w czytniku). Katalogi `site/a` i `site/en/a` są czyszczone przy każdym generowaniu – nie edytować ich ręcznie. Reklama na stałych stronach tylko poza tagiem „Aplikacja”.
   **Wygląd stałych stron = czytnik z aplikacji:** style są automatycznie wycinane z aplikacji do `site/assets/reader.css` skryptem `python3 docs/artykuly/extract_css.py` (uruchomić po każdej zmianie wyglądu czytnika/motywów, potem `pages.py`). Skrypt stron to `docs/artykuly/reader_src.js` → `site/assets/reader.js` (kropki rozdziałów, pasek czytania, kopiowanie linku; kod dekoracji Halloween wklejany automatycznie z aplikacji). Motyw strony czytany z `localStorage` aplikacji (`mt_settings_v1`) przed narysowaniem strony.
17. **Motywy (v0.21):** nowy motyw dopisać bezpośrednio do literału `THEMES` (blok v6) i `ACC` – sprawdzenie `if(!THEMES[S.theme])` przy starcie resetuje nieznany motyw do ciemnego. Motyw Halloween: zmienne `[data-theme=halloween]`, warstwa `#spooky` (fixed, z-index:-1) i `#spookyHero` (wewnątrz sticky `.hero`, bo nagłówek ma własne tło i zasłania warstwę fixed); `applyTheme` owinięty, `toggleSpooky()` pamięta poprzedni motyw w `S.prevTheme`.
16. **Tytuł strony** ustawia też skrypt przy zmianie języka (`setLang`) – zmieniając `<title>`, poprawić oba miejsca.

## 5. Zasady pracy z użytkownikiem
- **Aktualizacje na Home:** drobne poprawki (wersje typu 0.x.y) NIE dostają osobnego wpisu – dopisujemy je do wpisu najbliższej większej wersji albo scalamy. Jeden wpis = jedna funkcja/zestaw zmian, bez „śmiecenia” poprawkami (prośba użytkownika z 13.10.2026).
- Odpowiadać po polsku, konkretnie. Użytkownik zgłasza błędy krótko i oczekuje poprawek, nie dyskusji.
- Gdy prosi o poprawki – robić dokładnie to, co napisał; nie przebudowywać niezwiązanych części.
- Każda nowa wersja = wpis w aktualizacjach na Home (`DEFAULT_UPDATES`, z `titleEn`/`textEn`) i podbicie numeru wersji (`APP_VERSION`, stopka PL + EN).
- Szczerze podawać, czego nie przetestowano (podgląd wizualny, realne Netlify, telefon, Google).
- Pipeline budowania (skrypty `patch*.py`) nie istnieje. Edytować bezpośrednio najnowszy plik HTML z projektu. Zmiany robić chirurgicznie, nie przepisywać całości.

## 6. Otwarte sprawy
- Zrzuty ekranu v8 nie przejrzane wizualnie; czytnik artykułów wymaga kontroli na telefonie.
- Regulamin: administrator = „Tommy”; brakuje e-maila kontaktowego; zalecany przegląd prawnika.
- Link „Buy me a coffee”: zamienić `TWOJ_NICK`.
- W panelu publikacji ustawić `baseUrl` (adres Netlify), żeby sitemap/RSS były poprawne.
- Porównanie okresów zestawia trwający miesiąc z całym poprzednim – rozważyć opcję „do tego samego dnia”.
- Plany (omówione w v0.9, niewdrożone): Premium (raport A4/PDF, sync, import banków, wspólny budżet, OCR paragonów, prognozy), pakiet dla firm, backend PHP+MySQL na seohost (konta, sync, artykuły bez redeployu), PWA/offline z komunikatem „brak połączenia”, kampania TikTok/IG/YT/Reddit.
- Pomysły odłożone: PIN, automatyczne kopie zapasowe, reklamy (np. AdSense po osiągnięciu ruchu).

## 7. Jak publikować
1. W aplikacji: zalogować się do panelu autora, edytować artykuły/Home.
2. „Publikuj” → pobrać ZIP → rozpakować → przeciągnąć cały folder (z `index.html` = aktualny plik aplikacji) na Netlify Deploys.
3. Dane użytkowników zostają w ich przeglądarkach (localStorage) – wdrożenie ich nie kasuje; zalecić eksport/kopię przed większymi zmianami.


## v0.23.3 – strony prawne i AdSense
- `docs/artykuly/legal.py` (wołany z pages.py) generuje /polityka-prywatnosci/, /kontakt/, /regulamin/ + wersje EN (/en/privacy/, /en/contact/, /en/terms/). Regulamin brany z TERMS_HTML w aplikacji, EN przez I18N_EN.exact – nowe zdania regulaminu muszą mieć wpis w słowniku.
- Adres kontaktowy: kontakt@moneytrackrr.app (wymaga Email Routing w Cloudflare).
- build.py: artykuły o wojnie/konfliktach dostają `noAds:true` automatycznie (no_ads(): ≥5 słów kluczowych) – brak reklam w aplikacji i na stałej stronie (zasady Google).
- Stare krótkie poradniki przepisane jako o1–o7 (te same adresy, ~500 słów). Brak stron noindex.

## v0.24 – motyw świąteczny
- Motyw `swieta` (THEMES/ACC w aplikacji, blok „v0.24” w index.html): śnieg, lampki w hero, czapka Mikołaja na Pieniążku, przycisk na Home `toggleXmas()`. Halloween schowany w wyborze motywów (widoczny tylko, gdy włączony). Strony statyczne mają kolory `swieta` w reader.css (bez animacji) i w THEME_JS (pages.py).
- `site/_redirects`: 301 /a/ → /aktualnosci/, /en/a/ → /en/news/ (Cloudflare Workers static assets obsługują ten plik).

## v0.25 – kalkulatory i treść na Home (pod AdSense „treści o niskiej wartości”)
- `docs/artykuly/kalk.py` (wołany z pages.py po legal.py) generuje /kalkulatory/ + 4 kalkulatory (rata-kredytu, cel-oszczednosciowy, koszt-pozyczki-rrso, poduszka-finansowa) i EN /en/calculators/ (loan-payment, savings-goal, loan-cost-apr, emergency-fund), dodaje je do sitemap. Logika w `docs/artykuly/kalk_src.js` → kopiowana do `site/assets/kalk.js`. Style `.kc-*` na końcu `site/assets/reader.css`.
- Liczby w przykładach w tekstach liczy Python przy budowaniu (te same wzory co JS) – po zmianie wzoru zmienić oba miejsca.
- Kalkulator RRSO zna limity: koszty pozaodsetkowe (art. 36a ukk: <30 dni 5%, ≥30 dni 10% + 10%/rok, max 45%) i odsetki maksymalne 14,5% (stopa ref. NBP 3,75%, stan na grudzień 2026). **Przy zmianie stopy NBP zaktualizować** `MAX_INT` w kalk_src.js i teksty w kalk.py.
- Home: sekcja `.hm-more` pod „Plany” – kafelki kalkulatorów, „Jak działa”, FAQ (z JSON-LD FAQPage w <head>), poradniki na start; linki z `data-en`. Link „Kalkulatory” w stopce aplikacji i stron statycznych, baner na liście poradników.
- Autopilot artykułów (scheduled task „Money Trackrr – artykuł co tydzień”): poniedziałki 6:45, zawsze własne wyliczenia w zł, praktyczne kroki i linki do kalkulatorów; może pominąć tydzień bez wartościowego tematu.
- AdSense: 2× odrzucone „treści o niskiej wartości” (ostatnio 16.12.2026). Nie zgłaszać ponownie przed ok. połową stycznia 2027 / ~80+ zaindeksowanymi stronami.
- Style kalkulatorów i stopki (`.kc-*`, `.foot-links` wrap, kolory `swieta`) są w `EXTRA` w `docs/artykuly/extract_css.py`, więc przetrwają regenerację reader.css. Uwaga: ponowne uruchomienie extract_css.py w grudniu 2026 gubiło regułę `button{cursor:pointer;border:none;background:none}` i kilka reguł aplikacji – po regeneracji porównać pliki i w razie czego przywrócić.

## v1.0 – pierwsza pełna wersja (18.12.2026)
- Wersja 1.0 (wpis `u100` w DEFAULT_UPDATES scala v0.25). Kolejne poprawki: 1.0.1, 1.0.2… (autopilot ma to w instrukcji).
- Home: FAQ z linkami do poradników (`.hm-faq-more`, w aplikacji `openArticle(...)`, poza nią zwykły link z `data-en`), sekcja „Plany” przeniesiona na sam dół, plany odświeżone (konta i sync, PIN i kopie, wspólny budżet, więcej kalkulatorów) z `titleEn/textEn`.
- Karta `.cta-card` (zaproszenie do trackera w artykułach): gradient niebieski→fiolet→róż + Pieniążek w tle (`::after`, SVG data-URI). Style w aplikacji, w reader.css i w EXTRA extract_css.py.
- Artykuł n33: OKI – Osobiste Konto Inwestycyjne od 1.01.2027 (ustawa Dz.U. 2026 poz. 1098), z własnymi wyliczeniami – wzorzec dla autopilota.

## v1.1 – nowy układ, szybki start, wyzwania (25.12.2026)
- Wpis `u110`. Kolejne poprawki: 1.1.1, 1.1.2…
- CSS na końcu głównego `<style>` (komentarz „v1.1”), skrypt = ostatni blok `<script>`. `render/openWizard/finishWiz/setLang/closeM` są tam owinięte.
- **Home:** hero dwukolumnowy z telefonem `#hxPhone` (dane przykładowe z `drawPhone()`), baner `#hmCh`, sekcje pojawiają się przez klasę `.rv`. Link `/#wyzwania` przewija do banera.
- **Szybki start:** `openWizard(0)` bez `S.setup` otwiera `#qsModal` (jedna kwota + chipy). Potem karta `#startBar`: do 3 wpisów pasek postępu, dalej „Zacznij korzystać na poważnie” (samouczek, układ, motyw). Flagi: `S.qs, S.qsLay, S.qsMore, S.qsOff, S.picked, S.tourDone`. To samo okno otwiera `.m-fab`.
- **Telefon (≤700 px):** tracker dzieli się na sekcje `html[data-msec]` = start/cal/ops/plan/stats; okno należy do sekcji przez `data-ms` (mapa `MS`). `all` = samouczek (gdy istnieje `mt_tour_backup`). Nowe okno trackera trzeba dopisać do `MS`, inaczej trafi na Start.
- **Wyzwania:** okno `data-blk="challenges"`, dane `mt_challenges_v1` (też w kopii JSON), definicje w `DEF`. Jednorazowe dodanie okna obecnym użytkownikom: `S.chNew`.
- **Kalkulator OKI/IKE/IKZE:** wzory w dwóch miejscach, `oki_cmp` (kalk.py) i `okiCmp` (kalk_src.js). Co roku zaktualizować limity IKE/IKZE, stawkę OKI i teksty.
- **Pułapki:** `.tabs` na telefonie musi zostać `position:fixed` (nie nadpisywać `relative`); `classList.add` w obserwatorze klas bez sprawdzenia `contains` zapętla stronę.
- **1.1.1:** w oknie „Nowy wpis” chip „+ Nowa kategoria” i podpowiedzi pod opisem (`KW`, `guess()`, `drawTip()` w ostatnim skrypcie; najpierw historia wpisów, potem słowa kluczowe). Krok „Wyzwania” w samouczku. Pomiar: `render()` przy 300 wpisach i CPU 4× wolniejszym trwa ok. 0,2 s (kandydat do optymalizacji).

## v1.2 – płynność (25.12.2026)
- Wpis `u120`. Moduł `FX` = ostatni blok `<script>`, CSS „v1.2” na końcu głównego `<style>`.
- **Szybkość:** pamięć `Intl.NumberFormat` i `toLocaleDateString` + okna niewidoczne rysowane dopiero po pokazaniu (`LAZY`, `dirty`, ResizeObserver). `render()` przy 300 wpisach: 219 → ok. 54 ms (CPU 4× wolniejszy). Nowe ciężkie okno warto dopisać do `LAZY`.
- **Pigułka (tap pill glide):** `glide()` obsługuje kontenery z `GL` (`.seg, .m-sec, .qs-chips, .qs-day`); aktywny przycisk ma klasę `active` albo `on`. W kalkulatorach osobna kopia w `kalk_src.js`.
- **Przytrzymaj, aby usunąć:** selektor `HOLD` (`.btn-small.danger`, `.del-item`, `[data-ch-del]`), 0,8 s; klawiatura działa po staremu. Nowy przycisk usuwania wystarczy oznaczyć `btn-small danger`.
- **Gesty (telefon):** okno w dół = zamknij (nie dotyczy kreatora), bok = zmiana sekcji, wpis w lewo = usuń z cofnięciem.
- **Pozostałe:** `openM/closeM` z morfingiem z klikniętego elementu, `FX.fly` (kwota do salda), `FX.react(mood,tekst)`, wibracje (tylko Android). Wszystko respektuje „ogranicz ruch”.

## v1.3 – szybkie dodawanie, cały dzień, sekcje na komputerze, nowe listy artykułów (25.12.2026)
- Wpis `u130`. Moduł = ostatni blok `<script>`; CSS „v1.3” na końcu głównego `<style>`. Z modułu v1.1 korzysta przez `window.__qs`.
- **Dodawanie:** pole `#qaIn` („kawa 14”, Enter) nad starym formularzem, który jest schowany pod „Więcej opcji” (`S.addAdv`). `parse()` rozbija tekst na wpisy (przecinki, nowe linie, dyktowanie bez znaków), `sug()` dobiera kategorię: historia, potem słowa kluczowe. `freq()` = częste wpisy (min. 2× w 90 dni). Skrót `N` na komputerze.
- **Cały dzień:** drugi tryb okna `#qsModal` (`qf.mode='day'`). Wpis bez kategorii dostaje domyślną kategorię i znacznik `t.todo=<id tej kategorii>`; `isTodo()` jest prawdą, dopóki kategoria się nie zmieni. Sortowanie: `#sortModal`, przypomnienie `#sortBar`.
- **Komputer (≥701 px):** `html[data-dsec]` (liczone w `desk()`), okna oznaczone `data-dk` (mapa `DK`); „Wszystko naraz” = `S.deskAll` i własny układ okien. Nowe okno trackera dopisać do `MS` i `DK`.
- **Aktualności i Poradniki:** nadpisane `renderIndex`; liczby w tytułach koloruje `hot()`; ścieżki poradników w `PATHS` (nowy poradnik spoza ścieżek ląduje w „Pozostałe”); przeczytane w `S.read[slug]` po przewinięciu 80%. Stałe strony (/aktualnosci/, /poradniki/) mają nadal stary wygląd listy.
- **1.3.1:** poradnik „Pierwsze kroki” (t1) napisany od nowa pod 1.3, zrzuty `site/img/t_{start,quick,day,sections}_{pl,en}.jpg`.
- **1.3.2:** podpis autora: „Tomasz W. · redaktor, deweloper” / „Tommy W. · editor, developer” (`auBy`, `AU_BOX` w index.html i `AU_BOX` w pages.py – zmieniać oba), schema.org Person, sekcja „Kto redaguje” na /o-nas/#autor. Informacja o pomocy AI zostaje na /o-nas/#jak.
- **1.3.3:** panel autora usunięty z kodu (edytor, publikacja ZIP, hasło; `ADMIN=false`). Punkty w tym dokumencie o panelu autora i „Publikuj” są nieaktualne: artykuły powstają tylko w `docs/artykuly/` + build.py. Logo na stałych stronach to `div.bh` (jeden H1 na stronę).
- **1.3.4:** pełny formularz wpisu w nowym układzie (`fancy()` w ostatnim skrypcie): te same pola i id co wcześniej (`#addTxForm`, `#quickDayForm`), select kategorii ukryty i sterowany chipami. Po zmianie wartości pól z kodu wywołać `sync()` (robi to też `render`, `openM`, `closeM`). Karta „Dodaj operację” nie ma limitu 640 px.
- **1.3.5–1.3.6:** ikona aplikacji = Pieniążek na każdy miesiąc. Styl POWAŻNY (decyzja użytkownika): złota moneta, dyskretna mina, ciemne tło, mały znak miesiąca; bez rękawiczek, czapek i wygłupów. Rysuje `docs/ikony/ikony.py` → `site/icons/p/MM-*.png`; miesiąc wybiera `worker.js` (tylko ścieżki z `run_worker_first` w wrangler.jsonc, czas polski). **Nie zmieniać adresu `/manifest.webmanifest` ani `start_url`** – Chrome przestałby aktualizować zainstalowaną aplikację. Pliki `site/icons/icon-*.png` to tylko zapas (grudzień).

## v1.4 (25.12.2026) – kalendarz, dolny pasek, okno kategorii, ikona
- Style na końcu głównego `<style>` pod nagłówkiem „v1.4”. Kalendarz: osobne zaokrąglone pola, `--h` (0–1) = siła koloru dnia, `--hc` = kolor (zielony przy dodatnim bilansie); skala z 85. percentyla dni bez stałych opłat. `#calStats` (3 liczby), `#calAgenda` (`calAgenda()`, podgląd wybranego dnia, odświeżany też w `selectDay`).
- `NAV_ICO` = rysowane ikony SVG zakładek i sekcji. Dolny pasek na telefonie: pływający, `.m-fab` w środku siatki (działa na każdej zakładce, przenosi do trackera).
- Okno kategorii: `CAT_EMO` (207 emotek w 8 grupach, używa go też szybki wpis), `#cmPv`, `#cmTy`, `#cmGr`, `#cmCol`; ukryty `#catType` i `#catIcon` nadal trzymają wartości, zapisuje `saveCat()`.
- Ikona aplikacji = obrazek użytkownika (Pieniążek na granacie), `icons/pieniazek-{192,512,mask}.png` w manifeście; stare nazwy icon-*.png mają tę samą grafikę. Mechanizm ikon miesięcznych i `worker.js` USUNIĘTE – hosting to znów same pliki statyczne.
- SEO: `WebSite` + `Organization` w JSON-LD na stronie głównej (nazwa witryny w Google). Problem: Google poprawia „trackrr” na „tracker”.
- **1.4.1:** zakładka Money Tracker poza trackerem ma gradient z `.cta-card` (komputer: pigułka ze strzałką, telefon: tylko ikona); w trackerze wygląda jak zwykła aktywna zakładka. Do decyzji użytkownika: strona główna zawsze startująca po polsku (Google widzi ją po angielsku).
- **1.4.2:** użytkownik odrzucił tło pod zakładką – teraz gradient ma tylko tekst (`--ga/--gb/--gc`). Skrót `#chHint` (🏆 + odręczne „Spróbuj wyzwań!”) obok ⚙️ na ekranie Start; dopisek znika po pierwszym kliknięciu (`S.chHint`) albo gdy trwa wyzwanie, samo 🏆 zostaje.
- **1.4.3:** hasło na Home (wybór użytkownika): „Pieniądze lubią znikać. Złap je już dziś.” / „Money loves to vanish. Catch it today.” + krótszy opis. Każda linijka to osobny `<span>` i osobny wpis w słowniku EN.

## v1.5 (25.12.2026) – „Mój układ”, język w nagłówku, samouczek od początku
- **Mój układ:** osobna zakładka trackera (`data-dsec`/`data-msec` = `my`; na komputerze `S.deskAll='my'`, więc jest pamiętana; na telefonie ostatnia sekcja w pasku). Dane w `S.my={order,full}`, niezależne od `S.order/S.hidden/S.full` („Wszystko naraz” działa jak dawniej). `myApply()` nadaje oknom `data-my=half|full` i `--mo`; tryb edycji = klasa `body.my-edit` (strzałki, szerokość, usuń, dodaj, przeciąganie myszą). Samotne wąskie okno rozciąga się na cały wiersz poza edycją.
- **Język:** przycisk `#btnLang` w nagłówku (pokazuje drugi język, jak na stałych stronach).
- **Samouczek:** przycisk w oknie szybkiego startu (`data-qtour`) i w karcie `#startBar` od pierwszej chwili, nie dopiero po 3 wpisach. Okien z walutą i językiem celowo nie narzucamy (waluta jest wybierana przy kwocie).
- **1.5.1:** stałe zakładki i „Wszystko naraz” mają ZAWSZE komplet okien (klasa `is-hidden` nie jest już nakładana, `S.hidden` nie wpływa na widok). Jedyne miejsce wyboru okien to „Mój układ”: „Układ okien” → Edytuj i krok na karcie startowej prowadzą do `__sec.myOpen()`, są tam też gotowe układy (`PRESETS`). Pierwsze wejście przejmuje dawny układ z `S.order/S.hidden/S.full`. Sterowanie datą trafia do górnego rządka tylko, gdy „Mój układ” nie ma kalendarza. Konta: podpis „Operacje łącznie: N” (cała historia, lista operacji pokazuje wybrany okres).
- **1.5.2:** lista operacji ma własny wybór okresu `#tlPer` (‹ select ›), wspólny z kalendarzem (`viewDate`, `setScale()`); „Wszystkie miesiące” = zmienna `tlAll` (nie zapisywana, dotyczy tylko listy, max 400 najnowszych). Tytuł okna to stałe „Lista Operacji”.
- **1.5.3** (uwagi użytkowniczki z nagrania): „Wpisy” startują od całej historii (`tlAll` ustawiane w `sec()`), link `.tl-allgo` „Wszystkie wpisy →” w pozostałych widokach listy; kolejność zakładek w `S.tabs` (przeciąganie myszą, `#tabModal`, wiersz w ustawieniach); pola daty: ostatni blok `<script>` rysuje datę wg `S.dateFmt` przez `data-d` + `::before` (tylko Chromium/Safari, `value` ma nadpisany setter; cyfry z klawiatury otwierają kalendarz). `#qDate` w oknie dnia jest widocznym polem – zmiana daty przełącza okno na ten dzień. „Więcej opcji” przenosi kwotę, opis i kategorię.
- **1.5.4:** własny napis daty tylko w Chromium (na iPhonie Safari rysowało dwie daty obok siebie). Wybór konta jako przyciski (`accRow()`) w szybkim wpisie (`qf.acc`), całym dniu (`DY.acc`), oknie dnia i pełnym formularzu, gdy są ≥2 konta. „Wszystko naraz” także na telefonie. `#perBar` = zmiana miesiąca na Starcie (telefon) i w Planie. Import CSV widoczny we Wpisach i w ustawieniach (`data-csv`). Audyt 1.0 → 1.5.3: z funkcji usunięto tylko panel redaktora. Znane luki: opłaty stałe zawsze księgują się na pierwsze konto.

## v1.6 (26.12.2026) – „Możesz dziś wydać”, konto przy opłatach stałych
- **`#safeBar`** (ostatni blok `<script>`): (saldo wybranych kont − nieopłacone opłaty stałe i planowane wydatki do końca okresu + dzisiejsze wydatki) / dni − dzisiejsze wydatki. Okres: `S.safeDay` (0 = koniec miesiąca, 1–31 = dzień przed wypłatą). `S.safeOff` = konta pominięte (domyślnie te z „oszcz/saving/lokat” w nazwie). `S.safeHide` = ukrycie (ustawienia). Przyszłe przychody nie są liczone.
- **Opłaty stałe** mają `r.acc` (brak = pierwsze konto); `#recAcc`, `#editRecAcc`; `bookRec` zapisuje na to konto.
- **Klik w konto** → `accGo(id)`: Wpisy, wszystkie miesiące, filtr `F.acc` z etykietą `#fAct`; filtr znika po wyjściu z Wpisów. Edycja konta pod ✏️.

## v1.7 (26.12.2026) – „Na ile starczy kasy”, formularz stałych opłat, poradniki PRO
- **Karta `#safeBar`** (zastąpiła „Możesz dziś wydać”, użytkownik nie chciał takiego brzmienia): „Przy X dziennie kasa skończy się tuż przed wypłatą”. Koniec okresu: `S.safeSrc` = `rec:ID` (stały przychód z listy) / `eom` / `day` + `S.safeDay`; brak = najbliższy stały przychód, a gdy go nie ma – koniec miesiąca. Tempo = średnia z 30 dni bez rachunków, inwestycji i wpłat na cele. Suwak `#sfR` (`fate()`), przycisk „Już przyszła” księguje zaległą wypłatę. API: `window.__safe`.
- **Formularz stałej opłaty** (`make()` w osobnym bloku, `window.__rec.add('inc'|'exp'|'goal')`): te same pola `#rec*` i `#editRec*`, nowy wygląd, podpowiedzi, rodzaj z 3 opcji (kind + typ kategorii).
- **Poradniki t6–t10** (tag „Aplikacja” i nowy „PRO”), obrazki `t_payday, t_bill, t_accounts, t_my` (skrypt robiący zrzuty był poza repo). Ścieżka „Money Trackrr PRO” w `PATHS`.
- **Odnośniki:** `data-guide="slug"` otwiera poradnik z dowolnego miejsca; „?” (`.q-g`) przy oknach i pasek `#lvlBar` w Planie i Analizie (kolejny nieprzeczytany poradnik). Wyłącznik: `S.noHelp` w ustawieniach.
- `opsN(n)` = polska odmiana „operacja/operacje/operacji”. Uwaga: `/tmp/.../seo.py` było jednorazowe, nie wstawiać znacznika WebSite ponownie.
- **1.7.1:** `renderAlerts()` rozróżnia wpływy i płatności (same wpływy = „💰 Spodziewane wpływy”, zielone, „czeka od X dni”, przycisk „✓ Wpłynęło”). Zaległa wypłata pokazana na karcie „na ile starczy” nie dubluje się w przypomnieniach (`window.__sfLate`).

## v1.8 (26.12.2026) – „Co już umiesz”, poradniki tam, gdzie się coś robi
- **Zasada produktu (od użytkownika):** podstawowa obsługa ma być najłatwiejsza dla zwykłej osoby, która ma czuć, że umie i że to jej pomaga. Funkcje dla zaawansowanych mają być łatwe do odkrycia, ale nie mogą przeszkadzać.
- **Umiejętności:** `SK` w ostatnim bloku `<script>` (5 podstaw + 9 dla chętnych), wykrywane z danych albo z użycia (`S.sk`), zdobyte w `S.skD` (nie znikają). Pasek `#lvlBar` (Start, Plan, Analiza) pokazuje jeden następny krok z przyciskiem „Pokaż mi”; × ukrywa go na 7 dni (`S.skOff`). Okno `#skModal`, też w ustawieniach (`data-skills`). Nową funkcję aplikacji warto dopisać do `SK`.
- **Menu kopii 💾:** opisy, data ostatniej kopii, link do poradnika. „?” także w oknach importu, budżetu, celu, przelewu, konta, stałej opłaty i raportu (`MODALS`).
- Poradnik otwarty z narzędzia ma „← Wróć do narzędzia” (`from`): wraca do tej samej zakładki, miejsca i okna.
- **1.8.1:** ścieżki w Poradnikach w dwóch kolumnach `.pa-col` (co druga karta, ostatnia dociąga do dołu); do 900 px `display:contents` + `order`, czyli zwykła kolejność.

## v1.8.2 (26.12.2026) – O nas z porównaniem, strona główna po polsku
- **`/o-nas/`, `/en/about/`** (`ABOUT` w `docs/artykuly/pages.py`): opis aplikacji, tabela `.cmp` z YNAB, Spendee i Wallet (ceny ze stron producentów, stan na 26.12.2026 – przy zmianie cen zaktualizować tabelę i datę), „Dlaczego nie łączymy się z bankiem”, „Kiedy lepiej wybrać coś innego”.
- **Język przy pierwszej wizycie:** zawsze polski (Google widział stronę po angielsku), wyjątek: wejście z podstrony `/en/…` (referrer) = angielski. Niepolska przeglądarka dostaje pasek `#langBar` „View in English” (`S.langAsk`, znika po wyborze).
- **`sameAs`** w danych strukturalnych: TikTok, YouTube (@moneytrackrr), Buy me a coffee.
- **Search Console 26.12:** 51 zindeksowanych, 69 nie (44 „wykryta – obecnie niezindeksowana”, czyli kolejka Google; 12× 404; 7× noindex, dziś żadna strona nie ma noindex). `www.moneytrackrr.app` nie ma rekordu DNS.

## v1.8.3 (26.12.2026) – jedna nazwa i podstrona „bez logowania”
- **Nazwa:** wszędzie „Money Trackrr” (zakładka, stopka, ustawienia, regulamin, komunikaty, słownik EN). Starej nazwy „Money Tracker” już nie używać, nazwy nie odmieniać („w Money Trackrr”). Stopka: „© Money Trackrr · wersja X”. Ogólne słowo „tracker” (np. „darmowy tracker wydatków”) zostaje.
- **`docs/artykuly/landing.py`** (wołany z pages.py) → `/aplikacja-do-budzetu-domowego/` i `/en/budget-app-no-login/`: bez reklam, FAQPage w danych, link w stopce, w FAQ na Home i w mapie strony.
- **Ruch (Cloudflare Web Analytics, 30 dni do 26.12, bez botów):** ok. 170 wizyt, 270 odsłon. „Account analytics” (5,46 tys. wizyt, 52% błędów 4xx) to głównie boty – nie brać tego za ruch.

## v1.8.4 i v1.9 (27.12.2026) – motyw z systemu, ścieżka nauki, opinie
- **Motyw:** nowa osoba (brak `mt_settings_v1`) ma `S.themeAuto=1` i dostaje jasny/ciemny jak w systemie, na żywo. `#btnTheme` w nagłówku albo wybór w ustawieniach wyłącza auto (`S.picked=1`); w wyborze motywu jest pole „tak jak w moim urządzeniu”. Dawni użytkownicy zachowują swój motyw. Mały skrypt w `<head>` ustawia motyw przed narysowaniem strony; podstrony robią to samo (`THEME_JS`).
- **Czytelność:** mocniejsze `--muted` w 4 motywach, na telefonie drobne napisy min. 12 px (wyjątki: dolny pasek 11, kwoty w kalendarzu 10,5), w jasnym motywie ciemniejsze plakietki.
- **Home:** wyliczanka `.hx-do` (Zapiszesz / Odnajdziesz zgubę / Nauczysz się / Przeczytasz) zamiast akapitu.
- **Ścieżka nauki:** `docs/artykuly/lessons.py` → `/nauka/` i `/en/learn/` + 7 lekcji (treść, kalkulator, zadanie, „Zrobione”). Postęp: `mt_lessons_v1` + `S.les` (kopia zapasowa). Filmik: wpisać id z YouTube w `YT`/`YT_EN` i uruchomić build.py; bez id nie ma pustego miejsca. Lekcja 7 ma stawki obligacji na styczeń 2027 – aktualizować. Ton: „sam się uczę”, nie „uczę Was”.
- **W aplikacji:** karta `.lp-path` w Poradnikach, `window.__les`; Pieniążek ma porady `path_fix` → `path_acc` → `path_bond` (jedna naraz) i przycisk „📖 Lekcja N”.
- **Opinie:** `#fbModal` + `.fb-ask` na dole narzędzia, wysyłka mailem na kontakt@.
- **Autor:** Tommy ma 19 lat, technikum informatyczne skończył w połowie 2026. Wieku nie podajemy na stronie.
- **Feedback z Wykopu (27.12):** za ciemno i mało czytelnie; im prościej, tym lepiej; żal, że nikt nie powiedział o obligacjach; „jedna z pierdyliarda apek”.
