# Metodika AI-assisted vývoje software (Claude, GitHub, Cloudflare)

Verze 1.1, 2026-11-28 (po nezávislé oponentuře, přijato oponentem; změny proti 1.0 v kap. 18). Obecná metodika pro nové projekty „na zelené louce“, kde kód, testy a dokumentaci píše převážně Claude a rozhoduje jeden vlastník produktu (případně malý tým). Vychází ze zkušeností z jednoho reálného projektu (open-source datová platforma, ~110 PR za týden) a ze dvou kol nezávislé oponentury. Nic projektově specifického neobsahuje.

**Jak ji použít:** soubor vložte do znalostí nového Claude projektu. Do instrukcí projektu vložte text z kap. 17.1. První vlákno projde kontrolní seznam „Den 0“ (kap. 16.1) a založí kostru dokumentů (kap. 4).

**Hlavní poučení, kvůli kterému metodika vznikla:** AI dokáže psát kód rychleji, než stíháte ověřit jeho hodnotu, bezpečnost a bezpečný upgrade. Chyby, které udělá model, mají tendenci udělat i jeho testy a revize. Metodika proto staví na čtyřech pojistkách: **čerstvý kontext** (každé vlákno začíná od aktuálního stavu, ne z paměti dlouhé konverzace), **disciplína priorit** (hodnota před infrastrukturou), **nezávislá kontrola** (jiná relace, jiný model, člověk u bezpečnosti) a **provozní připravenost od začátku** (migrace, upgrade, diagnostika).

**Dva režimy revize:** metodika funguje s jedním modelem i s druhým modelem jiné rodiny. Kde se postup liší, je to uvedeno (kap. 6.4, 17.4). **Minimální režim** pro první týdny projektu je v kap. 5.6.

---

## 1. Principy

1. **Člověk rozhoduje, AI připravuje.** Každé rozhodnutí, které mění cíl, architekturu, bezpečnost, licenci nebo cokoli nevratného, má podobu ADR a explicitní „ano“ vlastníka. Návrh od jiné AI relace není souhlas.
2. **Hodnota před infrastrukturou.** Dokud není ověřené, že produkt uživatelům k něčemu je, má práce na ověření hodnoty přednost (pravidlo WIP, kap. 5.3).
3. **Nezávislá kontrola.** Kód a jeho revize nikdy ve stejné relaci. Bezpečnostní změny vždy reviduje i člověk podle checklistu.
4. **Měřitelné brány.** Každá fáze končí gate s ověřitelnými kritérii, stanovenými předem (předregistrace). Brána se po měření neposouvá bez nového ADR.
5. **Pravdivost a ověřitelnost.** Web, README, GUI a dokumentace tvrdí jen to, co platí v posledním vydání. Čísla jen změřená, s odkazem na běh a commit. Tvrzení generovaná AI (o kódu, knihovnách, API, stavu projektu) jsou neověřená, dokud je neověří test, zdroj, jiná relace nebo vlastník.
6. **Bezpečné výchozí hodnoty.** Fail-closed, nejmenší oprávnění, tajemství jen tam, kde jsou nutná, nic ven bez souhlasu (telemetrie opt-in).
7. **Upgrade je kritická cesta.** Verze schémat, migrace a test upgradu existují od prvního řádku perzistentních dat.
8. **Malé kroky, stabilní rytmus.** Malé PR, release train, canary. Rychlost generování kódu není důvod k rychlosti vydávání.
9. **Jeden zdroj pravdy pro každou věc.** Stav rozhodnutí v rejstříku ADR, plán v roadmapě, fakta v paměti projektu. Co je hotové nebo překonané, jde do archivu.
10. **Co nebudeme dělat** je stejně důležité jako co budeme. Seznam se vede explicitně a mění jen přes ADR.
11. **Čerstvý kontext.** Každé vlákno začíná od zadání a aktuálního stavu (rejstřík ADR, roadmapa, paměť, HLD/Plán), ne od toho, co si „pamatuje“ dlouhá konverzace. Dlouhá vlákna se ukončují (kap. 2).

## 2. Role

| Role | Kdo | Odpovědnost |
|---|---|---|
| **Vlastník produktu** | člověk | cíle, priority, schvalování ADR a gate, merge, podpis tagů, nasazení a vše nevratné; cílená revize bezpečnostních PR |
| **Koordinátor** | Claude (projektový chat) | rozděluje práci do vláken, hlídá roadmapu a WIP, shrnuje výsledky, udržuje paměť |
| **Vlákno (worker)** | Claude (relace na úlohu) | jedna úloha = jedno vlákno = jedna větev; kód, testy, docs, PR; na konci aktualizuje stav ADR a roadmapy |
| **Revizor** | jiná Claude relace, ideálně jiný model | adversariální revize PR („najdi důvod, proč to nemergnout“), bezpečnostní checklist |
| **Oponent** | jiný AI model (nebo člověk) | nezávislý posudek koncepce, roadmapy, metodiky a gate na samostatném podkladu |
| **Beta testeři, hodnotitelé** | lidé | zpětná vazba, lidská hodnocení pro brány užitečnosti |

Pravidla:
- Vlákno nesmí schvalovat samo sebe ani jiné vlákno. Souhlas je jen zpráva vlastníka (nebo jeho volba na rozhodovací kartě).
- Nevratné kroky (produkce, nasazení, tag, mazání dat, zprávy ven) jen na přímý textový pokyn vlastníka ve vlákně (např. „nasaď“).
- Tagy vydání podepisuje a pushuje vlastník ze svého stroje. AI tag nepushuje.
- **Délka vlákna:** jedna úloha, nejvýš jedna řada navazujících PR (A, B, C) a nejvýš ~2 pracovní dny. Po merge posledního PR se vlákno uzavře. Pokračování = nové vlákno se **předávací poznámkou** (cíl, stav, rozhodnutí, otevřené body, odkazy na PR a ADR). Totéž, když konverzace zjevně ztrácí přehled (opakuje chyby, odkazuje na neplatná rozhodnutí) nebo se blíží automatické kompresi kontextu.
- Revizor PR je vždy jiná relace než autor; v režimu s druhým modelem primárně druhý model.
- Oponentura koncepce, gate a metodiky se nedělá ve stejném Claude projektu ani ve stejném chatu jako předchozí posudky: samostatný podklad do nového chatu, ideálně jiného modelu.

## 3. Nástroje a nastavení (Den 0)

### 3.1 Účty a identita
- **GitHub organizace** pro produkt (ne osobní účet). Vlastník org je samostatný účet produktu (např. `<produkt>-admin`), osobní účet zvlášť. 2FA povinné pro všechny.
- **Identita produktu:** e-mail `support@<doména>` (Cloudflare Email Routing), jméno značky; v kódu a docs žádné osobní údaje autora ani jiných firem, pokud to tak má být.
- **Podpis:** SSH podpisový klíč pro tagy na účtu vlastníka org (Signing key), **záložní klíč offline**, postup obnovy v runbooku. Commity z cloudových kontejnerů Claude se podepisují klíčem kontejneru: **nikdy nepřepisovat `user.name`/`user.email`** v kontejneru, jinak podpis neprojde (`unknown_key`) a ruleset zablokuje merge.
- **Claude ↔ GitHub:** Claude GitHub App nainstalovaná jen na repa produktu; připojený účet s právy, které vlákna potřebují (ne víc).

### 3.2 Repozitář
- Veřejný od začátku, pokud je produkt open-source (zdarma rulesety, secret scanning s push protection, CodeQL). Rozhodnutí o licenci **před prvními externími uživateli** a pak se nemění (změna licence po získání komunity poškodí důvěru).
- **Ruleset `protect-main`:** PR povinný, povinné status checky (lint, testy, kontraktní testy, sken, build, **AI revize**; dokud AI revize není jako Action/App, nejvýš 7 dní od založení repa, ji nahrazuje checklist vlastníka zapsaný v PR), podepsané commity, zákaz force push a mazání, lineární historie. Merge **jen squash**.
- Povinné schválení druhým člověkem zapnout jen tehdy, když druhý člověk existuje (se stejným účtem pro PR i schválení by merge zablokovalo). Náhradou je AI revize jako check + cílená revize vlastníka (kap. 6.4).
- **Tag ruleset** (jen vlastník), immutable releases, environment `release` jen pro tagy `v*`.
- **Actions:** jen akce GitHubu, ověřených autorů a allowlistu; povinné připnutí na SHA; `GITHUB_TOKEN` read-only; schvalování workflow pro externí přispěvatele.
- **Security:** dependency graph, Dependabot alerts, secret scanning + push protection, CodeQL, private vulnerability reporting, `SECURITY.md`.
- **Renovate** (nebo Dependabot) pro aktualizace závislostí včetně digestů obrazů a SHA akcí.
- **CODEOWNERS**, šablony PR a Issues, `CONTRIBUTING.md`, `CHANGELOG.md` (Keep a Changelog), `LICENSE`, `NOTICE`, CLA (pokud chcete možnost relicencovat), `docs/adr/`.
- Struktura od začátku: `docs/` (architektura, security, setup, releasing, adr), `scripts/` (release, kontroly), `tests/` u každého balíčku, migrace v jednom místě.

### 3.3 Cloudflare a web
- Doména na Cloudflare, DNS, **Email Routing** pro support adresu.
- Web jako samostatné repo (statický generátor, Workers/Pages), build napojený přes Cloudflare GitHub app jen na repo webu, **API tokeny s nejmenším rozsahem** (zvlášť pro build, zvlášť pro DNS-01 certifikáty), pojmenované a v runbooku.
- Bezpečnostní hlavičky (CSP, nosniff, frame-ancestors), Web Analytics bez cookies, nebo žádná analytika.
- Web v režimu „brzy“ může běžet dřív (sbírá zájemce), ale tvrdí jen to, co platí.

### 3.4 Claude projekt
- **Instrukce projektu** podle kap. 17.1 (jazyk, zdroj pravdy, pravidla ADR, bezpečnost, souhlasy).
- **Znalosti projektu:** HLD a Plán (zdroj pravdy), tato metodika. Protože je vlastník vkládá ručně a vlákna je přímo nevidí, každé ADR obsahuje **hotový text k vložení** a sekci HLD/Plánu, kterou mění.
- **Sdílené soubory projektu:** struktura podle kap. 4.4.
- **Paměť projektu:** krátký index (do ~8 KB) + soubory podle oblastí. Nový trvalý fakt se zapíše v tom tahu, kdy vznikl. Do paměti nikdy tajemství.

### 3.5 Prostředí
- Cloudové kontejnery Claude pro vývoj; **Remote Control nebo folder access** na stroj vlastníka jen pro práci, která musí běžet tam (podpis, nasazení na vlastní HW).
- **Staging** (testovací instalace s falešným zdrojem dat) od první verze, která něco instaluje.
- Dlouhé běhy (plné testy, benchmarky) podle pravidla projektu: GitHub Actions z větve, nebo vlastní stroj, nebo cloud v noci.

## 4. Dokumenty a rozhodnutí

### 4.1 Povinné dokumenty
| Dokument | Kde | Obsah |
|---|---|---|
| HLD | znalosti projektu (+ `docs/architecture.md`) | cíle a rozsah, pozice na trhu, architektura, bezpečnost, data, distribuce |
| Plán | znalosti projektu | fáze, iterace, gate, testování, nasazování, odloženo, co nebudeme dělat |
| Rejstřík ADR | sdílené soubory (`pamet/rozhodnuti.md`), později `docs/adr/README.md` | číslo, rozhodnutí, stav, soubor; další volné číslo |
| Roadmapa | `pamet/roadmapa.md` | pracovní pořadí, stav, čeká na vlastníka |
| Threat model | `docs/security.md` + interní rozbor | STRIDE, nálezy se závažností, co je vyřešené |
| Metodika evaluace | `docs/evaluation.md` | u produktů s analýzou nebo AI výstupem: metriky, předregistrace, výsledky s commitem a během |
| Runbook | interně | release, klíče, účty, rotace, incident, obnova |

### 4.2 ADR
- **Jedna číselná řada pro všechna repa projektu.** Stavy: NÁVRH → PŘIJATO / ZAMÍTNUTO / ODLOŽENO / NAHRAZENO (odkaz na nové). Implementace bez přijetí se neslučuje do výchozího chování.
- Šablona v kap. 17.2: kontext, rozhodnutí, alternativy, důvod, důsledky, **mění sekce HLD/Plánu**, **text k vložení**.
- Každý PR, který implementuje ADR, aktualizuje jeho stav v rejstříku (definice hotovo). Při vydání se stav rejstříku porovná s kódem.
- Pracovní čísla při rozboru nepoužívat (vznikají kolize); číslo se přidělí až při zápisu.
- Veřejné ADR (`docs/adr/`, anglicky, bez interních údajů) nejpozději ke startu bety; do té doby stačí interní rejstřík a aktuální README.

### 4.3 Otevřené otázky
Každý dokument s návrhem končí očíslovanými otevřenými otázkami. Při rozhodnutí se seznam aktualizuje a odpověď zapíše do ADR.

### 4.4 Sdílené soubory projektu
```
pamet/            README (rozcestník), roadmapa.md, rozhodnuti.md, historie.md, oblasti/…
<tema>/           ADR a podklady k tématu (měření, skripty, obrázky)
roadmapa/         revize roadmapy, gate, oponentury
archiv/           hotové a překonané soubory (README s důvodem), slepé cesty
uploads/          soubory vlastníka (nesahat)
```
Pravidla: aktivní paměť (index + oblasti) nejvýš ~15 KB, index do ~8 KB (pro větší projekty se strop mění ADR); nové soubory do podsložek; screenshoty z review po merge smazat (dají se vygenerovat znovu); **komprese jednou měsíčně nebo na konci fáze** (překonané ADR a dokumenty do archivu, HLD jen aktuální stav, stavové hlavičky „Stav k …“). Vlastník smí kterýkoli dokument označit „zastaralé – nepoužívat“; vlákna ho pak nečtou.

## 5. Plánování

### 5.1 Fáze a iterace
- Fáze 1 vždy: **nejmenší produkt, který ukáže hodnotu**, a měření té hodnoty. Infrastruktura pro škálování, cloud a pluginy až po prokázání hodnoty, pokud ji nevynutí bezpečnost.
- Každá iterace má výstupy a odhad v týdnech; fáze má gate.

### 5.2 Gate
- Kritéria jsou **měřitelná, předem stanovená a dosažitelná** (u statistických kritérií: velikost vzorku, interval, kdo rozhoduje). Pokud kritérium nejde splnit žádnou volbou parametrů, je špatně kritérium, ne kód; změna jen novým ADR s odůvodněním a zmrazením nových prahů před dalším během.
- Bránu, která potřebuje lidi (hodnotitele, testery), nedávat před betu, ze které ti lidé přijdou. **Doporučené dělení:** Gate β (veřejná beta) a Gate 1.0.
- **Gate β (vzor):** čistá instalace všech podporovaných kanálů bez zásahů a čas k první hodnotě (např. ≤ 15 min); základní kvalita pod kontrolou (statistická část metrik); výkon a paměť na cílovém HW; konzervativní výchozí chování tam, kde model ještě není ověřený; test upgradu zelený; žádný otevřený bezpečnostní nález vysoké závažnosti; pravdivá komunikace limitů v produktu, README a na webu.
- **Gate 1.0 (vzor):** plná kvalita podle předregistrace (včetně lidských hodnocení), beta bez blokujících chyb ≥ 2 týdny, zálohy a obnova s návodem a testem, diagnostika a podpora.

### 5.3 WIP pravidlo a kadence
- **Do Gate β aspoň 3 z 5 PR směřuje k ověření hodnoty** (funkce jádra, evaluace, užitečnost). Bezpečnost a administrace jen opravy a body gate. Měří se štítky **mergnutých PR za posledních 14 dní**.
- Architektonická příprava na budoucí produkty nejvýš 1 PR ze 4–5, a to je strop, ne cíl.
- **Release train 1× týdně** (pevný den), patch jen pro bezpečnost a blokující chyby. Před betou i v betě. Rychlost generování kódu není důvod vydávat častěji.

### 5.4 Co nebudeme dělat
Explicitní seznam v Plánu a roadmapě (do Gate 1.0), např.: cloudová verze, appliance, další edice a distribuční kanály, pluginová architektura, lokalizace administrace, nové API/nástroje do Gate β, změny chování AI mimo bezpečnostní jádro. Změna jen přes ADR.

### 5.5 Trh a pozice
Před betou krátký průzkum trhu (ověřené zdroje, datum) a ADR o pozici: co produkt je, co ne, vedle čeho běží. Web, README a oznámení podle něj.
### 5.6 Minimální režim (první 4–6 týdnů nebo do prvního vydání)
Aby proces nezahltil jednoho člověka, platí na začátku jen povinné jádro:

| Povinné od dne 0 | Až od Gate β (nebo prvního externího uživatele) |
|---|---|
| instrukce projektu, rejstřík ADR, roadmapa, paměť (index) | týdenní dogfooding report |
| ADR jen pro cíl, pozici, licenci, stack, bezpečnostní principy, schéma dat a výchozí chování (vždy včetně telemetrie, vzdáleného ovládání a výchozích rolí) | staging a canary, release train s kanálem `beta` |
| PR šablona s DoD, AI revize, checklist u `security` | diagnostický balíček, podpora, runbook v plném rozsahu |
| CI: lint, typy, testy, matice autorizace, sken; migrace s verzí schématu | test obnovy, fuzz, benchmark na HW |
| HLD a Plán jako krátká kostra (1–3 strany) | oponentury mimo zásadní architekturu a gate |

Vlastník schvaluje jen ADR a merge; ostatní artefakty udržují vlákna. Rozšíření režimu je bod Gate β.


## 6. Vývojový cyklus

### 6.1 Od zadání k PR
1. Vlastník zadá úlohu (koordinátor ji přidělí vláknu, vlákno dostane titulek podle cíle).
1a. **Start vlákna:** načíst aktuální rejstřík ADR, roadmapu, paměť a dotčené části HLD/Plánu; v checklistu uvést, z jakého stavu vychází (datum, poslední ADR). Neplatná a zamítnutá ADR se neimplementují.
2. Vlákno: checklist kroků, větev `claude/<vlákno>`, nejdřív testy z ADR (u bezpečnosti a migrací povinně), pak implementace.
3. **Malé PR:** cíl < 400 řádků mimo testy, jedna věc. Velká změna = řada PR s jasným pořadím (A, B, C). Když vlákno ztrácí přehled nebo se blíží komprese kontextu, PR se dokončí v menším rozsahu a pokračuje se v novém vlákně s předávací poznámkou (kap. 2).
4. PR podle šablony (kap. 17.3) s vyplněnou **definicí hotovo** a štítkem (`hodnota`, `gate-beta`, `security`, `infra`, `docs`).
5. CI zelené. Červený main zastaví merge všeho kromě opravy.
6. **AI revize** jinou relací (status check), u `security` i **revize vlastníka podle checklistu** (kap. 17.4).
7. Squash merge vlastníkem (nebo vláknem na jeho výslovný pokyn).
8. Vlákno aktualizuje stav ADR, roadmapu a paměť; uzavře se, až je PR mergnutý.

### 6.2 Definice hotovo (každý PR)
- stav ADR v rejstříku a v souboru ADR odpovídá kódu;
- záznam v `CHANGELOG.md` (`[Unreleased]`), u změn chování upgrade note;
- testy: pozitivní i negativní; u bezpečnosti zakázané případy; u schématu migrace a test upgradu;
- dopad na bezpečnost: ano/ne a proč;
- dotčená dokumentace (docs, README, web) upravená, nebo úkol na web při vydání;
- žádná tajemství, interní adresy ani osobní údaje v repu.

### 6.3 Commity a větve
- Podepsané commity, výchozí identita kontejneru, zprávy v angličtině ve tvaru „oblast: co a proč“.
- Bez force push na cizí větve; při odmítnutém push merge vzdálené větve, ne rebase.

### 6.4 Nezávislá revize
- **AI revize:** samostatná relace s adversariálním zadáním, bez kontextu autora (dostane diff, ADR a checklist, ne zdůvodnění autora); ideálně jiný model. Výstup: nálezy se závažností a místem v kódu; check selže při nálezu vysoké závažnosti.
- **Lidská revize** u `security` PR podle checklistu 17.4: plný 7bodový (~10 min) v režimu s jedním modelem; v režimu s druhým modelem zkrácený (body 1, 2, 5, 7, ~5 min), plný jen u nové síťové cesty, nové role nebo nového zdroje tajemství.
- **Negativní test nezávisle:** u `security` PR aspoň jeden negativní test, který nenapsal autor kódu (třetí relace nebo vlastník).
- **Bez checklistu se `security` PR nemerguje.** Když ho vlastník odloží, PR čeká; žádná výjimka „mergnu a projdu potom“.
- **Fallback, když AI revize není dostupná nebo selže technicky:** ne-bezpečnostní PR smí projít s poznámkou vlastníka v PR; `security` PR jen s plným checklistem vlastníka a odkladem merge o 24 h, revize se doplní, jakmile je check zpět; u nové síťové cesty, nové role nebo nového zdroje tajemství vlastník rozhodne o delším čekání (typicky do obnovení revize). Opakovaně nespolehlivý revizor (planá poplachová hlášení, přehlédnuté chyby z negativních testů) se vymění nebo upraví jeho zadání.
- **Periodická bezpečnostní revize** na konci každé fáze (threat model, nálezy N1…Nn se závažností, plán). Nález vysoké závažnosti blokuje gate.
- Revize, kterou dělá tatáž relace, která psala kód, se nepočítá.

## 7. Testy a kvalita

| Vrstva | Co | Kdy |
|---|---|---|
| Statická analýza | linter, formátovač, typová kontrola, kontrakty importů (architektonické hranice) | každý PR |
| Jednotkové | logika, výpočty, parsování | každý PR |
| **Negativní a autorizační** | matice: každá routa/API/nástroj × role × chybějící a podvržené hlavičky/identity → očekávaný výsledek (fail-closed) | každý PR (povinné od první routy) |
| Kontraktní | proti skutečnému externímu systému v kontejneru (ne jen mock) | každý PR |
| Smoke | celý stack v CI (compose/add-on), první start, health | každý PR |
| **Upgrade** | obrazy N-1 s daty → upgrade na N: migrace, zachování dat, přihlášení | PR se změnou schématu, release PR |
| **Obnova** | záloha → obnova do čisté instalace → kontrola | release PR, před Gate 1.0 |
| Zlaté testy | reprodukovatelnost výsledků (stejné ID a skóre) při refaktoringu | PR měnící výpočty |
| Property/fuzz | parser dotazů, filtry, guardy | průběžně |
| Výkon | benchmark na cílovém HW (CPU, špička paměti) | PR měnící výpočty, release |
| Evaluace kvality | syntetická data se známou pravdou, veřejné datasety (stahované podle manifestu, nikdy v repu), předregistrace, lidská hodnocení | noční běh, kalibrační kola |

Pravidla:
- Testy píše jiná relace než implementaci, nebo aspoň před ní z ADR. Testy napsané autorem až po implementaci projdou AI revizí jako kód (hledá se, zda testují zadání, nebo jen implementaci).
- Noční běhy ukládají jen metriky (artefakt s commitem), čísla do dokumentace jen odtud.
- Lekce z reálného provozu se převádějí na regresní scénáře.

## 8. Bezpečnost

- **Threat model** před první síťovou službou (STRIDE, aktiva, hranice důvěry), aktualizovat na konci fáze.
- **Fail-closed** všude: chybějící identita, role nebo hlavička = odmítnutí. Role kontroluje server u každé akce.
- **Nejmenší oprávnění:** služba vystavená do internetu nedrží tajemství, která nepotřebuje; oddělené DB role (např. audit jen INSERT); služby bez síťového přístupu ven, pokud ho nepotřebují; přístupové údaje ke zdrojům jen ve sběrné službě.
- **Krátké tokeny** (access ≤ 60 min) s obnovou proti serverové relaci; relace v DB s možností „odhlásit všude“; jednorázové bootstrap kódy (jen hash, krátká platnost); souhlasová obrazovka napevno.
- **Audit** každého volání citlivých nástrojů; logy bez tajemství.
- **Tajemství:** generovaná při instalaci, v samostatném úložišti, rotovatelná; nikdy v repu, paměti ani logu.
- **Supply chain:** obrazy podepsané (cosign), závislosti a akce připnuté (digest, SHA), Trivy/CodeQL, SBOM, `SHA256SUMS` u release; v instalaci obrazy podle digestu.
- **Bezpečnostní tvrzení** v `docs/security.md` přesně podle kódu („co zaručujeme a co ne“). Plánované funkce nepsat jako hotové.
- AI výstupy: pevné jádro pravidel v kódu (co model nesmí), uživatelské nastavení jen lokálně, nic vzdáleně do promptu.

## 9. Data, schémata a migrace (od prvního dne)

- Tabulka verzí schématu pro každou databázi/komponentu, **migrace na jednom místě**, číslované, jen dopředné, spouštěné jedním příkazem v init kroku před startem služeb; advisory lock.
- Databáze novější než kód = start odmítnut se srozumitelnou chybou. Destruktivní změny ve dvou krocích přes dvě minor verze: v první se přestane používat a vyjde upgrade note, ve druhé se odstraní; test upgradu pokrývá přechod přes obě verze.
- Návrat zpět = obnova zálohy (dokumentovaná a testovaná). Upgrade note doporučí zálohu před upgradem.
- Plán major upgradu databáze dřív, než nastane.
- Data svázaná s identitou zdroje (ochrana před smícháním dat z různých instancí), export a import dat jako funkce produktu, ne ruční postup.

## 10. Release a distribuce

1. Skript `release prepare X.Y.Z` (verze ve všech manifestech, CHANGELOG, docs s verzí) → release PR → CI → merge → zelený main.
2. Vlastník podepíše a pushne tag; release workflow ověří podpis, povýší obrazy z CI main (bez rebuildu), připojí artefakty, `SHA256SUMS`, podpisy.
3. **Canary:** instalace vlastníka na kanálu `beta` 24 h před `stable`. Staging se aktualizuje automaticky.
4. Ověření vydání (instalace z artefaktu podle docs, smoke).
5. SemVer; před 1.0 smí minor obsahovat breaking changes jen s upgrade note na začátku poznámek.
6. Instalace pro uživatele s minimem prerekvizit (např. jen Docker + curl, archiv z release místo git clone).

## 11. Provoz a podpora

- **Staging** s falešným zdrojem dat (přehrávání syntetických dat) z každého vydání.
- **Dogfooding report** 1× týdně z vlastní instalace: zpoždění zpracování, růst dat, špička paměti, chyby v logu, trvání jobů, výsledky jádra produktu. Trendy, ne jen stav.
- **Diagnostický balíček** z administrace (verze, edice, konfigurace bez tajemství, health, logy 24 h s redakcí, statistiky dat): tester ho dodá do 2 minut.
- **Podpora:** šablony Issues (chyba, instalace, kvalita výstupu), Discussions, support e-mail; v betě odpověď do 48 h **pracovních**, automatická odpověď „přijato, odpovím do …“.
- **Telemetrie** jen opt-in, minimální, zdokumentovaná; nic ve výchozím stavu.
- **Oznámení o nových verzích** a bezpečnostních opravách v administraci (podepsaná, bez vlivu na chování).
- **Runbook a kontinuita:** release bez hlavního stroje, obnova klíčů a účtů, rotace tokenů, postup při incidentu; záložní podpisový klíč offline. Test: „vydej release bez svého Macu/PC“.
- **Bus factor:** CONTRIBUTING, architektura v docs, „good first issues“ ke startu bety.

## 12. Web, dokumentace a komunikace

- README a web mají **pozici, podporované platformy a klienty, HW nároky a známé limity** (sekce *Known limitations*). Aktualizace při každém vydání, které je mění (úkol v release PR).
- Docs v angličtině (a lokalizace podle cíle), návody krok za krokem ověřené čistou instalací.
- Screenshoty a ukázky jen ze syntetických dat, označené jako ukázka.
- Interní dokumenty (rozbory, homelab, trh) nikdy do veřejných rep.

## 13. Pravidla pro práci s AI

### 13.1 Dělat
- Zadání vlákna = cíl, kontext, co je vyloučené, výstup. Jedno vlákno = jedna úloha.
- Vlákno začíná checklistem, končí aktualizací stavu ADR, roadmapy a paměti.
- Testy bezpečnosti a migrací z ADR před implementací.
- Čísla v dokumentech jen z měření s commitem a během; odhady označit jako odhady.
- Kód nikdy nereviduje relace, která ho psala.
- Před velkým rozhodnutím samostatný podklad a oponentura (kap. 14).
- Pravidelně (1× za fázi) úklid souborů a paměti: překonané do archivu, stavové hlavičky.

### 13.2 Antivzory (z praxe)
| Antivzor | Projev | Pojistka |
|---|---|---|
| Tempo předbíhá hodnotu | desítky PR do infrastruktury, žádný do ověření hodnoty | WIP pravidlo, štítky, týdenní kontrola poměru |
| Korelované chyby | chyba v kódu i v testech stejného modelu (např. fail-open kontrola) | AI revize jinou relací, negativní testy, lidský checklist |
| Rozjetý stav rozhodnutí | ADR „návrh“, ale vydané v kódu; zastaralé README | DoD, kontrola rejstříku při release |
| Vymyšlená čísla | dokument s „výsledky“, které nikdo nezměřil | jen čísla z běhů s ID |
| Posun brány po měření | kritérium se upraví, když ho čísla nesplní | ADR + zmrazení prahů před dalším během |
| Rozhodnutí „za pochodu“ | styl, telemetrie, vzdálené ovládání zapnuté výchozím stavem bez ADR | ADR před implementací výchozího chování |
| Předčasná architektura | pluginy, cloud a multi-tenant před prvním uživatelem | rozpočet 1 ze 4–5 PR, seznam „co nebudeme dělat“ |
| Těžká výchozí instalace | podnikový stack na domácím HW | gate „čas k první hodnotě“ a HW nároky |
| Úpravy identity v kontejneru | nepodepsané commity, blokovaný merge | nikdy nepřepisovat identitu |
| Upgrade bez testu | idempotentní SQL při startu místo migrací | verze schémat a test upgradu od začátku |
| Kontextové otrávení | vlákno implementuje podle starého nebo zamítnutého ADR, odkazuje na neplatná rozhodnutí | start vlákna načtením aktuálního rejstříku a roadmapy, omezená délka vlákna, předávací poznámka |
| Sdílená slepá skvrna modelů | autor i revizor (i jiné rodiny) přehlédnou stejnou chybu v autorizaci nebo tajemstvích | negativní test od třetí strany, lidský checklist u `security`, matice autorizace v CI |
| Procesní přetížení | vlastník nestíhá číst artefakty, rozhodnutí se odkládají | minimální režim (5.6), komprese paměti, schvalování jen ADR a merge |

## 14. Oponentury

- **Kdy:** plná oponentura jiným modelem u zásadních architektonických rozhodnutí, koncepce a metodiky. **Minimální oponentura** před Gate β a 1.0: podklad podle 17.7 do nového chatu (jiný projekt nebo jiný model) + vlastní revize vlastníka.
- **Kde:** vždy nový chat bez historie předchozích posudků (jinak oponent posuzuje vlastní závěry).
- **Jak:** samostatný podklad (oponent nemá přístup k projektu): účel, cíle a omezení, architektura, stav, rozhodnutí, gate, čísla, rizika, vlastní revize, otázky. Bez interních údajů.
- Oponentura vrací verdikt po bodech (přijmout/upravit/zamítnout) a odpovědi na otázky. Autor napíše **follow-up**: shody, rozdíly se syntézou, co už běží, návrhy změn se závažností, nákladem a měřítkem. Vlastník rozhodne, výsledek se zapíše jako ADR.
- Oponent je jiný model než autor; u zásadních věcí ideálně i člověk.

## 15. Metriky procesu

| Metrika | Cíl |
|---|---|
| Podíl PR `hodnota` do Gate β | ≥ 60 % |
| Medián velikosti PR (mimo testy) | < 400 řádků |
| Zelený main | ≥ 95 % času |
| Bezpečnostní nálezy nalezené před merge / po vydání | roste / → 0 |
| Pokrytí matice autorizace | 100 % rout a nástrojů |
| Minor vydání za týden | ≤ 1 |
| Stav ADR = kód při release | 100 % |
| Čas od stažení k první hodnotě (čistá instalace) | podle gate (např. ≤ 15 min) |
| Odpověď na issue v betě | ≤ 48 h pracovních |
| PR zastavené AI revizí (a podíl potvrzených nálezů) | sledovat trend; nula po dlouhou dobu = podezření na slabý revizor, ne na dokonalý kód |

## 16. Kontrolní seznamy

### 16.1 Den 0 (první vlákno, 1–2 dny)
- [ ] GitHub org, účet vlastníka org, 2FA, Claude GitHub App jen na repa produktu
- [ ] repo (licence rozhodnuta), ruleset main + tagy, Actions politika, security funkce, Renovate, CODEOWNERS, šablony PR a Issues, CONTRIBUTING, SECURITY.md, CHANGELOG, `docs/adr/`
- [ ] podpisový klíč vlastníka + záložní offline, identita tagů ověřená testovacím tagem
- [ ] doména, DNS, Email Routing, tokeny s nejmenším rozsahem
- [ ] Claude projekt: instrukce (17.1), znalosti (HLD kostra, Plán kostra, metodika), sdílené složky (4.4), paměť (index + oblasti)
- [ ] CI kostra: lint, typy, testy, kontrakty importů, sken, build, AI revize jako check
- [ ] migrační mechanismus a tabulka verzí schématu ještě před první tabulkou
- [ ] první ADR: cíl a pozice, licence, stack, bezpečnostní principy, co nebudeme dělat

### 16.2 Před betou (Gate β)
- [ ] kritéria Gate β splněná a změřená
- [ ] test upgradu a matice autorizace v CI, žádný otevřený vysoký nález
- [ ] staging, canary, dogfooding report
- [ ] diagnostický balíček, Issues/Discussions, support
- [ ] README, web a docs pravdivé (pozice, limity, HW, klienti)
- [ ] runbook a záložní klíč ověřené
- [ ] plán beta testerů a lidských hodnocení

### 16.3 Před 1.0 (Gate 1.0)
- [ ] plná kvalita podle předregistrace (nebo vědomý konzervativní fallback)
- [ ] beta ≥ 2 týdny bez blokujících chyb
- [ ] záloha a obnova s návodem a testem v CI
- [ ] veřejné ADR v repu, převzetí do HLD a Plánu aktuální
- [ ] bezpečnostní revize fáze bez vysokých nálezů

## 17. Šablony

### 17.1 Instrukce projektu (vložit do nového Claude projektu)
> Projekt: <název>. Repozitáře: <seznam>. Source of truth: HLD a Plán ve znalostech projektu; metodika „Metodika AI-assisted vývoje“ ve znalostech platí pro celý postup.
> Pravidla:
> - Komunikace <jazyk>, technicky a stručně.
> - Nová rozhodnutí jako ADR (číslo z rejstříku, kontext, rozhodnutí, alternativy, důvod, důsledky, mění sekci HLD/Plánu, text k vložení). Bez přijatého ADR neměnit výchozí chování.
> - Nevratné kroky (nasazení, tag, mazání dat, zprávy ven) jen na přímý textový pokyn vlastníka ve vlákně. Tagy podepisuje a pushuje vlastník.
> - Do veřejných rep nic interního (adresy, hostnamy, identity, reálná data, jména osob), jen placeholdery.
> - Každý PR splní definici hotovo a nese štítek; do Gate β ≥ 3 z 5 PR na ověření hodnoty; release train 1× týdně.
> - Kód nereviduje relace, která ho psala; bezpečnostní PR reviduje i vlastník podle checklistu.
> - Commity z kontejneru bez přepisu identity; merge jen squash.
> - Čísla v dokumentech jen změřená, s commitem a během.
> - Architekturu posuzovat z pohledu bezpečnosti, přenositelnosti a nároků na cílový HW.

### 17.2 ADR
```
# ADR NNN – <název>
**Stav:** NÁVRH | PŘIJATO <kdo, datum> | ZAMÍTNUTO | ODLOŽENO | NAHRAZENO ADR MMM
**Mění:** HLD – <sekce>; Plán – <sekce>. Souvisí: ADR …
## Kontext
## Rozhodnutí
## Alternativy  (tabulka varianta | proč ne)
## Důvod
## Důsledky
## Text k vložení do HLD / Plánu
## Otevřené otázky
```

### 17.3 PR šablona
```
## Co a proč
## ADR
- [ ] ADR NNN, stav v rejstříku i v souboru aktualizován (nebo: bez ADR, protože …)
## Definice hotovo
- [ ] CHANGELOG [Unreleased] (+ upgrade note, pokud mění chování nebo schéma)
- [ ] testy pozitivní i negativní; u schématu migrace + test upgradu
- [ ] dopad na bezpečnost: ano/ne – proč
- [ ] docs / README / web upraveny (nebo úkol k vydání)
- [ ] nic interního v diffu
## Štítek: hodnota | gate-beta | security | infra | docs
```

### 17.4 Checklist bezpečnostního PR (vlastník)
Režim s jedním modelem: všech 7 bodů (~10 min). Režim s druhým modelem jako povinným AI checkem: body 1, 2, 5, 7 (~5 min); plný checklist u nové síťové cesty, nové role nebo nového zdroje tajemství. Bez checklistu se `security` PR nemerguje.

1. Když chybí identita, hlavička nebo role, končí to odmítnutím (fail-closed)?
2. Kontroluje se role na serveru u každé nové routy, akce a nástroje?
3. Nepřibylo tajemství do služby, která ho nepotřebuje (hlavně do služby vystavené ven)?
4. Nepřibyl přístup do sítě ven nebo nový port?
5. Je tam negativní test (zakázaný případ vrací odmítnutí)?
6. Zapisuje se akce do auditu a neloguje se nic tajného?
7. Je změna v CHANGELOG (Security) a v docs/security.md?

### 17.5 Zadání AI revize (pro revizní relaci)
> Jsi nezávislý revizor. Dostaneš diff PR, související ADR a checklist. Nemáš zdůvodnění autora. Hledej důvody, proč PR nemergnout: chyby správnosti, fail-open, chybějící kontroly rolí, únik tajemství, nové síťové cesty, chybějící negativní testy, nesoulad s ADR, rozbitý upgrade, tvrzení v docs, která kód nesplňuje. Každý nález: závažnost (vysoká/střední/nízká), soubor:řádek, konkrétní scénář selhání, návrh opravy. Nic nevymýšlej. Nejistotu uveď zvlášť jako „k ověření“, ne jako nález. Když nenajdeš nic vysoké závažnosti, napiš výslovně „žádný nález vysoké závažnosti“.

### 17.6 Gate (osnova)
```
Gate <název>: (1) instalace a čas k hodnotě … (2) kvalita: metrika, práh, vzorek, interval, kdo rozhoduje … (3) výkon/paměť na HW … (4) upgrade … (5) bezpečnost … (6) komunikace limitů … 
Předregistrace: <soubor, commit>. Co se stane, když neprojde: <fallback>.
```

### 17.7 Podklad pro oponenta (osnova)
Zadání pro oponenta · produkt v jedné větě · cíle a omezení · trh · architektura a stack · bezpečnost · kvalita a čísla (s běhy) · rozhodnutí (přijatá/návrhy) · fáze a gate · roadmapa · rizika · vlastní revize · otázky.

### 17.8 Týdenní dogfooding report
```
Týden <od–do>, verze <x.y.z>, instalace <popis bez interních údajů>
Zpracování: zpoždění p50/p95, chyby jobů, trvání jobů
Data: velikost, přírůstek/den, retence
Zdroje: špička RAM, CPU, disk volno
Produkt: počty výstupů (nálezů…), změna proti minulému týdnu, co bylo užitečné/neužitečné
Incidenty a regrese → issues
```

### 17.9 Runbook (osnova)
Release krok za krokem · podpisové klíče (umístění, záloha, obnova, rotace) · účty a vlastnictví (GitHub org, registry, doména, Cloudflare, e-mail) · tokeny (rozsah, umístění, rotace) · bezpečnostní incident (kontakt, advisory, oprava, oznámení) · obnova instalace ze zálohy · kontakty.
### 17.10 Předávací poznámka (konec vlákna)
```
Cíl: … | Stav: hotovo / rozpracováno (PR …) | Vychází ze stavu: rejstřík ADR k <datum>, poslední ADR NNN
Rozhodnutí v tomto vlákně: … (ADR / zpráva vlastníka)
Otevřené body a další krok: …
Odkazy: PR, ADR, soubory
```


## 18. Změny proti verzi 1.0 (po oponentuře 2026-11-28)
- Principy: ověřitelnost tvrzení AI (5), nový princip čerstvého kontextu (11); dva režimy revize.
- Role: délka vlákna, předávací poznámka, oponentura v novém chatu.
- Den 0: AI revize jako povinný check, do 7 dní náhrada checklistem.
- Dokumenty: strop aktivní paměti ~15 KB, měsíční komprese, označení „zastaralé“.
- Plánování: WIP měřeno na mergnutých PR za 14 dní; nový **minimální režim** (5.6).
- Cyklus: start vlákna načtením stavu; zkrácený checklist s druhým modelem; negativní test od třetí strany; bez checklistu žádný merge `security` PR; fallback při nedostupné AI revizi.
- Testy: testy autora po implementaci procházejí revizí. Migrace: upřesněný dvoukrokový postup.
- Provoz: 48 h pracovních. Antivzory: kontextové otrávení, sdílená slepá skvrna, procesní přetížení.
- Oponentury: plná vs. minimální. Metriky: PR zastavené AI revizí. Šablony: zadání revize („žádný nález vysoké závažnosti“), předávací poznámka.
- Upřesnění po druhém kole oponentury: výchozí chování v ADR zahrnuje telemetrii, vzdálené ovládání a výchozí role; delší čekání security PR u nové síťové cesty, role nebo tajemství; strop paměti pro větší projekty přes ADR.
