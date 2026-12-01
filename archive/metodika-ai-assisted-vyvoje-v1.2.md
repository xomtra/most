# Metodika AI-assisted vývoje software (Claude, GitHub, Cloudflare)

Verze 1.2, 2026-11-29 (PŘIJATO vlastníkem 2026-11-29 00:11 CET po oponentuře a stylistické korektuře). Obecná metodika pro nové projekty „na zelené louce“, kde kód, testy a dokumentaci píše převážně Claude a rozhoduje jeden vlastník produktu (případně malý tým). Vychází ze zkušeností z jednoho reálného projektu (open-source datová platforma, ~110 PR za týden) a ze dvou kol nezávislé oponentury. Nic projektově specifického neobsahuje.

**Změnovník**

| Verze | Datum | Stav | Změny |
|---|---|---|---|
| 1.2 | 2026-11-29 | PŘIJATO vlastníkem 2026-11-29 po oponentuře (oponent: přijmout s úpravami, zapracováno) a stylistické korektuře CZ i EN | sedm poučení z praxe: zdroj pravdy od prvního dne ve sdílených souborech; skripty AI revize z base větve a změny CI vždy reviduje vlastník; řízení nákladů AI revize (6.5); CI bez uloženého klíče přes federaci identit jako cíl; changelog po fragmentech; test upgradu N-1 od prvního vydání; posudek AI oponenta není souhlas vlastníka. Po oponentuře: fail-open s výrazným upozorněním místo blokace u ne-bezpečnostních PR při vyčerpaném limitu nebo výpadku API, kritéria silnějšího modelu, účet bota pro PR vláken, záloha složky v Dni 0, federace identit až po betě. Nová kap. 14.1: kdy a jak měnit metodiku (soubor s verzí, česká i anglická verze, stylistická korektura). Detail v kap. 18.1 |
| 1.1 | 2026-11-28 | po oponentuře; posudek oponenta kladný | čerstvý kontext, délka vlákna a předávací poznámka, minimální režim (5.6), dva režimy revize, fallback AI revize, strop paměti, WIP na mergnutých PR (detail v kap. 18) |
| 1.0 | 2026-11-28 | první verze | principy, role, Den 0, dokumenty, plánování, cyklus PR, testy, bezpečnost, migrace, release, provoz, šablony |

Předchozí verze jsou v `archiv/`. Verze platí, až ji vlastník výslovně přijme; kladný posudek oponenta nestačí (princip 1).

**Jak ji použít:** soubor uložte do sdílených souborů nového Claude projektu (např. `metodika/`), případně i do znalostí. Do instrukcí projektu vložte text z kap. 17.1. První vlákno projde kontrolní seznam „Den 0“ (kap. 16.1) a založí kostru dokumentů (kap. 4) **ve sdílených souborech**, ne v chatu.

**Hlavní poučení, kvůli kterému metodika vznikla:** AI dokáže psát kód rychleji, než stíháte ověřit jeho hodnotu, bezpečnost a bezpečný upgrade. Chyby, které udělá model, mají tendenci udělat i jeho testy a revize. Metodika proto staví na čtyřech pojistkách: **čerstvý kontext** (každé vlákno začíná od aktuálního stavu, ne z paměti dlouhé konverzace), **disciplína priorit** (hodnota před infrastrukturou), **nezávislá kontrola** (jiná relace, jiný model, člověk u bezpečnosti) a **provozní připravenost od začátku** (migrace, upgrade, diagnostika).

**Dva režimy revize:** metodika funguje s jedním modelem i s druhým modelem jiné rodiny. Kde se postup liší, je to uvedeno (kap. 6.4, 17.4). **Minimální režim** pro první týdny projektu je v kap. 5.6.

---

## 1. Principy

1. **Člověk rozhoduje, AI připravuje.** Každé rozhodnutí, které mění cíl, architekturu, bezpečnost, licenci nebo cokoli nevratného, má podobu ADR a explicitní „ano“ vlastníka. Návrh od jiné AI relace není souhlas, a to ani posudek AI oponenta: věta „můžeš to zavést“ nebo „přijímám“ v posudku je podklad pro vlastníka, ne jeho „ano“.
2. **Hodnota před infrastrukturou.** Dokud není ověřené, že produkt uživatelům k něčemu je, má práce na ověření hodnoty přednost (pravidlo WIP, kap. 5.3).
3. **Nezávislá kontrola.** Kód a jeho revize nikdy ve stejné relaci. Bezpečnostní změny vždy reviduje i člověk podle checklistu.
4. **Měřitelné brány.** Každá fáze končí bránou (gate) s ověřitelnými kritérii stanovenými předem (předregistrace). Brána se po měření neposouvá bez nového ADR.
5. **Pravdivost a ověřitelnost.** Web, README, GUI a dokumentace tvrdí jen to, co platí v posledním vydání. Čísla jen změřená, s odkazem na běh a commit. Tvrzení generovaná AI (o kódu, knihovnách, API, stavu projektu) jsou neověřená, dokud je neověří test, zdroj, jiná relace nebo vlastník.
6. **Bezpečné výchozí hodnoty.** Fail-closed, nejmenší oprávnění, tajemství jen tam, kde jsou nutná, nic ven bez souhlasu (telemetrie opt-in).
7. **Upgrade je kritická cesta.** Verze schémat, migrace a test upgradu existují od prvního řádku perzistentních dat.
8. **Malé kroky, stabilní rytmus.** Malé PR, release train, canary. Rychlost generování kódu není důvod k rychlosti vydávání.
9. **Jeden zdroj pravdy pro každou věc, od prvního dne v souborech.** Stav rozhodnutí v rejstříku ADR, plán v roadmapě, fakta v paměti projektu, architektura v HLD a Plánu. Všechno jsou soubory ve sdílené složce projektu (nebo v repu), nikdy jen obsah chatu nebo znalostí, které lze smazat. Co je hotové nebo překonané, jde do archivu.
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
- Vlákno nesmí schvalovat samo sebe ani jiné vlákno. Souhlas je jen zpráva vlastníka (nebo jeho volba na rozhodovací kartě). Kladný posudek oponenta nebo revizora je podklad; vlákno podle něj nic nezavádí, dokud vlastník výslovně neodpoví „ano“ na konkrétní změnu.
- Nevratné kroky (produkce, nasazení, tag, mazání dat, zprávy ven) jen na přímý textový pokyn vlastníka ve vlákně (např. „nasaď“).
- Tagy vydání podepisuje a pushuje vlastník ze svého stroje. AI tag nepushuje.
- **Délka vlákna:** jedna úloha, nejvýš jedna řada navazujících PR (A, B, C) a nejvýš ~2 pracovní dny. Po merge posledního PR se vlákno uzavře. Pokračování = nové vlákno se **předávací poznámkou** (cíl, stav, rozhodnutí, otevřené body, odkazy na PR a ADR). Totéž, když konverzace zjevně ztrácí přehled (opakuje chyby, odkazuje na neplatná rozhodnutí) nebo se blíží automatické kompresi kontextu.
- Revizor PR je vždy jiná relace než autor; v režimu s druhým modelem primárně druhý model.
- Oponentura koncepce, gate a metodiky se nedělá ve stejném Claude projektu ani ve stejném chatu jako předchozí posudky: samostatný podklad do nového chatu, ideálně jiného modelu.

## 3. Nástroje a nastavení (Den 0)

### 3.1 Účty a identita
- **GitHub organizace** pro produkt (ne osobní účet). Vlastník org je samostatný účet produktu (např. `<produkt>-admin`), osobní účet zvlášť. 2FA povinné pro všechny.
- **Identita produktu:** e-mail `support@<doména>` (Cloudflare Email Routing), jméno značky; v kódu a docs žádné osobní údaje autora ani odkazy na jiné firmy (pokud o to projekt stojí).
- **Podpis:** SSH podpisový klíč pro tagy na účtu vlastníka org (Signing key), **záložní klíč offline**, postup obnovy v runbooku. Commity z cloudových kontejnerů Claude se podepisují klíčem kontejneru: **nikdy nepřepisovat `user.name`/`user.email`** v kontejneru, jinak podpis neprojde (`unknown_key`) a ruleset zablokuje merge.
- **Claude ↔ GitHub:** Claude GitHub App nainstalovaná jen na repa produktu; připojený účet s právy, které vlákna potřebují (ne víc).
- **Účet bota pro PR vláken (doporučeno):** vlákna otevírají PR pod samostatným účtem (např. `<produkt>-bot`), ne pod účtem vlastníka. Jen tak funguje povinná revize vlastníka přes CODEOWNERS (GitHub nedovolí schválit vlastní PR) a v historii je vidět, co psala AI.

### 3.2 Repozitář
- Veřejný od začátku, pokud je produkt open-source (zdarma rulesety, secret scanning s push protection, CodeQL). Rozhodnutí o licenci **před prvními externími uživateli** a pak se nemění (změna licence po získání komunity poškodí důvěru).
- **Ruleset `protect-main`:** PR povinný, povinné status checky (lint, testy, kontraktní testy, sken, build, **AI revize**; dokud AI revize neběží jako Action nebo App, nejvýš však 7 dní od založení repa, nahrazuje ji checklist vlastníka zapsaný v PR), podepsané commity, zákaz force push a mazání, lineární historie. Merge **jen squash**.
- Povinné schválení druhým člověkem zapnout jen tehdy, když druhý člověk existuje (když PR otevírá i schvaluje tentýž účet, zablokovalo by to každý merge). Náhradou je AI revize jako check + cílená revize vlastníka (kap. 6.4).
- **Tag ruleset** (jen vlastník), immutable releases, environment `release` jen pro tagy `v*`.
- **Actions:** jen akce GitHubu, ověřených autorů a allowlistu; povinné připnutí na SHA; `GITHUB_TOKEN` read-only; schvalování workflow pro externí přispěvatele.
- **CI bez uloženého klíče (cílový stav po betě, nejpozději Gate 1.0):** přístup z CI do cloudu, registru a k podepisování přes krátkodobé tokeny z OIDC (Workload Identity Federation, keyless podpis). Dlouhodobý klíč v secretu je jen přechodný krok: v jediném jobu a environmentu, nikdy pro forky, s nejmenším rozsahem, limitem a datem rotace v runbooku. U každého secretu se v runbooku vede, zda a kdy ho federace nahradí (podle toho, co poskytovatel podporuje).
- **Security:** dependency graph, Dependabot alerts, secret scanning + push protection, CodeQL, private vulnerability reporting, `SECURITY.md`.
- **Renovate** (nebo Dependabot) pro aktualizace závislostí včetně digestů obrazů a SHA akcí.
- **CODEOWNERS** (vlastník je povinný revizor `.github/`, revizních skriptů a release skriptů), šablony PR a Issues, `CONTRIBUTING.md`, `CHANGELOG.md` (Keep a Changelog, záznamy jako fragmenty v `changelog.d/`, kap. 6.2), `LICENSE`, `NOTICE`, CLA (pokud chcete možnost relicencovat), `docs/adr/`.
- Struktura od začátku: `docs/` (architektura, security, setup, releasing, adr), `scripts/` (release, kontroly), `tests/` u každého balíčku, migrace v jednom místě.

### 3.3 Cloudflare a web
- Doména na Cloudflare, DNS, **Email Routing** pro support adresu.
- Web jako samostatné repo (statický generátor, Workers/Pages), build napojený přes Cloudflare GitHub app jen na repo webu, **API tokeny s nejmenším rozsahem** (zvlášť pro build, zvlášť pro DNS-01 certifikáty), pojmenované a v runbooku.
- Bezpečnostní hlavičky (CSP, nosniff, frame-ancestors), Web Analytics bez cookies, nebo žádná analytika.
- Web v režimu „brzy“ může běžet dřív (sbírá zájemce), ale tvrdí jen to, co platí.

### 3.4 Claude projekt
- **Instrukce projektu** podle kap. 17.1 (jazyk, zdroj pravdy, pravidla ADR, bezpečnost, souhlasy).
- **Zdroj pravdy od prvního dne ve sdílených souborech projektu:** HLD a Plán (`hld/HLD.md`, `hld/plan.md`), rejstřík ADR, roadmapa a tato metodika. Vlákna je čtou i upravují přímo; po přijetí ADR vlákno upraví dotčené sekce HLD/Plánu samo, bez „textů k vložení“. Chat a znalosti projektu nejsou úložiště: smazáním chatu nebo znalostí se nesmí ztratit nic, co není v souborech. Znalosti projektu smí obsahovat jen kopie (s datem), nikdy jediný exemplář.
- **Sdílené soubory projektu:** struktura podle kap. 4.4; záloha sdílené složky (např. export nebo git repo s interními dokumenty) jednou týdně a před každou kompresí.
- **Paměť projektu:** krátký index (do ~8 KB) + soubory podle oblastí. Nový trvalý fakt se zapíše v tom tahu, kdy vznikl. Do paměti nikdy tajemství.

### 3.5 Prostředí
- Cloudové kontejnery Claude pro vývoj; **Remote Control nebo folder access** na stroj vlastníka jen pro práci, která musí běžet tam (podpis, nasazení na vlastní HW).
- **Staging** (testovací instalace s falešným zdrojem dat) od první verze, která něco instaluje.
- Dlouhé běhy (plné testy, benchmarky) podle pravidla projektu: GitHub Actions z větve, nebo vlastní stroj, nebo cloud v noci.

## 4. Dokumenty a rozhodnutí

### 4.1 Povinné dokumenty
| Dokument | Kde | Obsah |
|---|---|---|
| HLD | sdílené soubory (`hld/HLD.md`) + veřejně `docs/architecture.md` | cíle a rozsah, pozice na trhu, architektura, bezpečnost, data, distribuce |
| Plán | sdílené soubory (`hld/plan.md`) | fáze, iterace, gate, testování, nasazování, odloženo, co nebudeme dělat |
| Rejstřík ADR | sdílené soubory (`pamet/rozhodnuti.md`), později `docs/adr/README.md` | číslo, rozhodnutí, stav, soubor; další volné číslo |
| Roadmapa | `pamet/roadmapa.md` | pracovní pořadí, stav, čeká na vlastníka |
| Threat model | `docs/security.md` + interní rozbor | STRIDE, nálezy se závažností, co je vyřešené |
| Metodika evaluace | `docs/evaluation.md` | u produktů s analýzou nebo AI výstupem: metriky, předregistrace, výsledky s commitem a během |
| Runbook | interně | release, klíče, účty, rotace, incident, obnova |

### 4.2 ADR
- **Jedna číselná řada pro všechna repa projektu.** Stavy: NÁVRH → PŘIJATO / ZAMÍTNUTO / ODLOŽENO / NAHRAZENO (odkaz na nové). Implementace bez přijetí se neslučuje do výchozího chování.
- Šablona v kap. 17.2: kontext, rozhodnutí, alternativy, důvod, důsledky, **mění sekce HLD/Plánu**. Po přijetí vlastníkem vlákno sekce v `hld/` upraví přímo a v ADR uvede, co změnilo.
- ADR je PŘIJATO jen výslovnou zprávou vlastníka. Kladný posudek oponenta se zapíše do ADR jako podklad („oponent: přijmout s úpravami“), stav se tím nemění.
- Každý PR, který implementuje ADR, aktualizuje jeho stav v rejstříku (definice hotovo). Při vydání se stav rejstříku porovná s kódem.
- Pracovní čísla při rozboru nepoužívat (vznikají kolize); číslo se přidělí až při zápisu.
- Veřejné ADR (`docs/adr/`, anglicky, bez interních údajů) nejpozději ke startu bety; do té doby stačí interní rejstřík a aktuální README.

### 4.3 Otevřené otázky
Každý dokument s návrhem končí očíslovanými otevřenými otázkami. Při rozhodnutí se seznam aktualizuje a odpověď zapíše do ADR.

### 4.4 Sdílené soubory projektu
```
hld/              HLD.md, plan.md (zdroj pravdy)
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

| Povinné od Dne 0 | Až od Gate β (nebo prvního externího uživatele) |
|---|---|
| instrukce projektu, rejstřík ADR, roadmapa, paměť (index) | týdenní dogfooding report |
| ADR jen pro cíl, pozici, licenci, stack, bezpečnostní principy, schéma dat a výchozí chování (vždy včetně telemetrie, vzdáleného ovládání a výchozích rolí) | staging a canary, release train s kanálem `beta` |
| PR šablona s DoD, AI revize, checklist u `security` | diagnostický balíček, podpora, runbook v plném rozsahu |
| CI: lint, typy, testy, matice autorizace, sken; migrace s verzí schématu; test upgradu N-1 → N od druhého vydání | test obnovy, fuzz, benchmark na HW |
| zdroj pravdy (HLD, Plán, rejstřík, roadmapa) ve sdílených souborech; AI revize s limitem nákladů | federace identit v CI místo klíčů (cíl po betě, nejpozději Gate 1.0; do té doby klíč v jednom jobu s limitem a rotací) |
| HLD a Plán jako krátká kostra (1–3 strany) | oponentury mimo zásadní architekturu a gate |

Vlastník schvaluje jen ADR a merge; ostatní artefakty udržují vlákna. Rozšíření režimu je bod Gate β.


## 6. Vývojový cyklus

### 6.1 Od zadání k PR
1. Vlastník zadá úlohu (koordinátor ji přidělí vláknu, vlákno dostane titulek podle cíle).
2. **Start vlákna:** načíst aktuální rejstřík ADR, roadmapu, paměť a dotčené části HLD/Plánu; v checklistu uvést, z jakého stavu vychází (datum, poslední ADR). Neplatná a zamítnutá ADR se neimplementují.
3. Vlákno založí checklist kroků a větev `claude/<vlákno>`; nejdřív píše testy z ADR (u bezpečnosti a migrací povinně), pak implementaci.
4. **Malé PR:** cíl < 400 řádků mimo testy, jedna věc. Velká změna = řada PR s jasným pořadím (A, B, C). Když vlákno ztrácí přehled nebo se blíží komprese kontextu, PR se dokončí v menším rozsahu a pokračuje se v novém vlákně s předávací poznámkou (kap. 2).
5. PR podle šablony (kap. 17.3) s vyplněnou **definicí hotovo** a štítkem (`hodnota`, `gate-beta`, `security`, `infra`, `docs`).
6. CI zelené. Červený main zastaví merge všeho kromě opravy.
7. **AI revize** jinou relací (status check), u `security` i **revize vlastníka podle checklistu** (kap. 17.4).
8. Squash merge vlastníkem (nebo vláknem na jeho výslovný pokyn ve vlákně; souhlas revizora ani oponenta to není).
9. Vlákno aktualizuje stav ADR, roadmapu a paměť; uzavře se, až je PR mergnutý.

### 6.2 Definice hotovo (každý PR)
- stav ADR v rejstříku a v souboru ADR odpovídá kódu;
- záznam do changelogu jako **samostatný fragment** (`changelog.d/<číslo PR nebo větev>.<typ>.md`, typ added/changed/fixed/security/upgrade), ne úprava `CHANGELOG.md`; paralelní PR tak nesoupeří o stejné řádky. Fragmenty spojí do `CHANGELOG.md` až `release prepare` (kap. 10). U změn chování nebo schématu fragment typu upgrade (upgrade note);
- testy: pozitivní i negativní; u bezpečnosti zakázané případy; u schématu migrace a test upgradu;
- dopad na bezpečnost: ano/ne a proč;
- dotčená dokumentace (docs, README, web) upravená, nebo úkol na web při vydání;
- žádná tajemství, interní adresy ani osobní údaje v repu.

### 6.3 Commity a větve
- Podepsané commity, výchozí identita kontejneru, zprávy v angličtině ve tvaru „oblast: co a proč“.
- Bez force push na cizí větve; při odmítnutém push merge vzdálené větve, ne rebase.

### 6.4 Nezávislá revize
- **AI revize:** samostatná relace s adversariálním zadáním, bez kontextu autora (dostane diff, ADR a checklist, ne zdůvodnění autora); ideálně jiný model. Výstup: nálezy se závažností a místem v kódu; check selže při nálezu vysoké závažnosti.
- **Revize se bere z base větve.** Skript revize, jeho zadání, závislosti (zámek verzí) a workflow, které má přístup ke klíči, se spouští z cílové větve (`main`), nikdy z kódu PR. PR tak nemůže oslabit vlastní revizi ani si přečíst klíč. Text PR a diff jdou modelu jako data (oddělené bloky), výstup modelu se v komentáři a anotacích escapuje. PR, který revizi teprve zavádí, svou revizí neprojde; je to záměr, reviduje ho vlastník.
- **Změny CI kontroluje vždy vlastník.** PR, který mění `.github/` (workflow, šablony, CODEOWNERS), revizní a release skripty nebo pravidla checků, reviduje vlastník bez ohledu na štítek, stejně jako `security`: autor si jinak může upravit kontroly, které ho hlídají. Vynucení: PR vláken otevírá účet bota (kap. 3.1) a CODEOWNERS vyžaduje revizi vlastníka u těchto cest. Když vlákna otevírají PR pod účtem vlastníka, technicky to vynutit nejde (potvrzení v PR by mohlo zapsat i vlákno); pak je to procesní pravidlo a vlastník projde checklist 17.4 jako u `security`.
- **Fail-closed a vypnutí jen výslovně.** Chybějící klíč, odpověď mimo schéma nebo nález vysoké závažnosti = check selže vždy. Vyčerpaný limit, chyba API nebo timeout: u `security` PR a PR měnících `.github/` či skripty CI check selže; u ostatních PR projde **s výrazným upozorněním** (neutrální nebo varovný stav a komentář „revize neproběhla – limit/výpadek“), takže jeden vyčerpaný kredit nezastaví dokumentační a běžné PR. Revizi lze vypnout jen výslovným přepínačem (proměnná repa, např. `REVIEW_OFF=true`), který nastaví vlastník a který je vidět v logu. V obou případech platí fallback níže.
- **Lidská revize** u `security` PR podle checklistu 17.4: plný 7bodový (~10 min) v režimu s jedním modelem; v režimu s druhým modelem zkrácený (body 1, 2, 5, 7, ~5 min), plný jen u nové síťové cesty, nové role nebo nového zdroje tajemství.
- **Negativní test nezávisle:** u `security` PR aspoň jeden negativní test, který nenapsal autor kódu (třetí relace nebo vlastník).
- **Bez checklistu se `security` PR nemerguje.** Když ho vlastník odloží, PR čeká; žádná výjimka „mergnu a projdu potom“.
- **Fallback, když AI revize není dostupná, selže technicky nebo ji vlastník vypnul přepínačem:** ne-bezpečnostní PR smí projít s poznámkou vlastníka v PR; `security` PR jen s plným checklistem vlastníka a odkladem merge o 24 h, revize se doplní, jakmile je check zpět; u nové síťové cesty, nové role nebo nového zdroje tajemství vlastník rozhodne o delším čekání (typicky do obnovení revize). Opakovaně nespolehlivý revizor (planá poplachová hlášení, přehlédnuté chyby z negativních testů) se vymění nebo upraví jeho zadání.
- **Periodická bezpečnostní revize** na konci každé fáze (threat model, nálezy N1…Nn se závažností, plán). Nález vysoké závažnosti blokuje gate.
- Revize, kterou dělá tatáž relace, která psala kód, se nepočítá.

### 6.5 Náklady AI revize
- **Samostatný účet nebo workspace u poskytovatele modelu** jen pro CI, s **pevným měsíčním limitem** útraty. Klíč z tohoto workspace se nepoužívá k ničemu jinému. Vyčerpaný limit nikdy neznamená tichý průchod: `security` PR a změny CI selžou, ostatní projdou s výrazným upozorněním (kap. 6.4).
- **Levný model u běžných PR** jako výchozí (malý model stačí na adversariální čtení diffu). **Silnější model nebo vyšší úsilí** vždy u: štítku `security`; PR nad ~300 řádků mimo testy; změn `.github/`, skriptů CI, migrací a kódu autentizace a autorizace. Doplňkem je náhodný vzorek ostatních PR (např. 10 %), který ukáže, co levný model přehlíží; samotný vzorek jako kritérium nestačí. Model a úsilí jsou proměnné repa, ne natvrdo v kódu.
- **Výpis tokenů a ceny** v každém běhu (komentář PR nebo souhrn jobu): vstupní a výstupní tokeny, model, odhad ceny. Měsíční součet je metrika procesu (kap. 15).
- **Omezený vstup:** diff bez generovaných souborů a zámků verzí, se stropem velikosti; nad stropem se revidují jen dotčené části a PR dostane upozornění.
- Vypnutí kvůli nákladům jen výslovným přepínačem vlastníka (kap. 6.4), nikdy smazáním klíče.

## 7. Testy a kvalita

| Vrstva | Co | Kdy |
|---|---|---|
| Statická analýza | linter, formátovač, typová kontrola, kontrakty importů (architektonické hranice) | každý PR |
| Jednotkové | logika, výpočty, parsování | každý PR |
| **Negativní a autorizační** | matice: každá routa/API/nástroj × role × chybějící a podvržené hlavičky/identity → očekávaný výsledek (fail-closed) | každý PR (povinné od první routy) |
| Kontraktní | proti skutečnému externímu systému v kontejneru (ne jen mock) | každý PR |
| Smoke | celý stack v CI (compose/add-on), první start, health | každý PR |
| **Upgrade** | poslední vydaná verze (N-1) instalovaná jako u uživatele, s daty → upgrade na N podle docs: migrace, zachování dat, přihlášení, tokeny | **od prvního vydání:** každý PR se změnou schématu nebo instalace, release PR; povinný check |
| **Obnova** | záloha → obnova do čisté instalace → kontrola | release PR, před Gate 1.0 |
| Zlaté testy | reprodukovatelnost výsledků (stejné ID a skóre) při refaktoringu | PR měnící výpočty |
| Property/fuzz | parser dotazů, filtry, guardy | průběžně |
| Výkon | benchmark na cílovém HW (CPU, špička paměti) | PR měnící výpočty, release |
| Evaluace kvality | syntetická data se známou pravdou, veřejné datasety (stahované podle manifestu, nikdy v repu), předregistrace, lidská hodnocení | noční běh, kalibrační kola |

Pravidla:
- Testy píše jiná relace než implementaci, nebo aspoň před ní z ADR. Testy napsané autorem až po implementaci projdou AI revizí jako kód (hledá se, zda testují zadání, nebo jen implementaci).
- Noční běhy ukládají jen metriky (artefakt s commitem), čísla do dokumentace jen odtud.
- Lekce z reálného provozu se převádějí na regresní scénáře.
- **Test upgradu od prvního vydání.** Hned po vydání 0.1.0 je v CI job, který jako N-1 bere nejvyšší stabilní tag (ne ručně zadanou verzi). Před prvním vydáním stačí čistá instalace a migrace z prázdné databáze. Odkládat ho „až bude víc verzí“ znamená psát ho později nad desítkou neotestovaných přechodů.

## 8. Bezpečnost

- **Threat model** před první síťovou službou (STRIDE, aktiva, hranice důvěry), aktualizovat na konci fáze.
- **Fail-closed** všude: chybějící identita, role nebo hlavička = odmítnutí. Role kontroluje server u každé akce.
- **Nejmenší oprávnění:** služba vystavená do internetu nedrží tajemství, která nepotřebuje; oddělené DB role (např. audit jen INSERT); služby bez síťového přístupu ven, pokud ho nepotřebují; přístupové údaje ke zdrojům jen ve sběrné službě.
- **Krátké tokeny** (access ≤ 60 min) s obnovou proti serverové relaci; relace v DB s možností „odhlásit všude“; jednorázové bootstrap kódy (jen hash, krátká platnost); souhlasová obrazovka napevno.
- **Audit** každého volání citlivých nástrojů; logy bez tajemství.
- **Tajemství:** generovaná při instalaci, v samostatném úložišti, rotovatelná; nikdy v repu, paměti ani logu. V CI cílově žádná uložená tajemství (federace identit, kap. 3.2).
- **Supply chain:** obrazy podepsané (cosign), závislosti a akce připnuté (digest, SHA), Trivy/CodeQL, SBOM, `SHA256SUMS` u release; v instalaci obrazy podle digestu.
- **Bezpečnostní tvrzení** v `docs/security.md` přesně podle kódu („co zaručujeme a co ne“). Plánované funkce nepsat jako hotové.
- AI výstupy: pevné jádro pravidel v kódu (co model nesmí), uživatelské nastavení jen lokálně, nic vzdáleně do promptu.

## 9. Data, schémata a migrace (od prvního dne)

- Tabulka verzí schématu pro každou databázi/komponentu, **migrace na jednom místě**, číslované, jen dopředné, spouštěné jedním příkazem v init kroku před startem služeb; advisory lock.
- Databáze novější než kód = start odmítnut se srozumitelnou chybou. Destruktivní změny ve dvou krocích přes dvě minor verze: v první se přestane používat a vyjde upgrade note, ve druhé se odstraní; test upgradu pokrývá přechod přes obě verze.
- Test upgradu N-1 → N běží od prvního vydání (kap. 7); `release prepare` odmítne vydání se změnou verze schématu bez upgrade note.
- Návrat zpět = obnova zálohy (dokumentovaná a testovaná). Upgrade note doporučí zálohu před upgradem.
- Plán major upgradu databáze dřív, než nastane.
- Data svázaná s identitou zdroje (ochrana před smícháním dat z různých instancí), export a import dat jako funkce produktu, ne ruční postup.

## 10. Release a distribuce

1. Skript `release prepare X.Y.Z` (verze ve všech manifestech, spojení fragmentů z `changelog.d/` do `CHANGELOG.md` a jejich smazání, docs s verzí; kontrola upgrade note při změně schématu) → release PR → CI včetně testu upgradu → merge → zelený main.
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
- Před velkým rozhodnutím samostatný podklad a oponentura (kap. 14). Výsledek oponentury předložit vlastníkovi jako návrh; zavádět až po jeho výslovném „ano“.
- Všechno trvalé (rozhodnutí, stav, HLD, Plán) zapsat do souborů v tom tahu, kdy vzniklo; nic nenechávat jen v chatu.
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
| Upgrade bez testu | idempotentní SQL při startu místo migrací; test upgradu až po desítce vydání | verze schémat od prvního řádku dat, test upgradu N-1 od prvního vydání |
| Kontextové otrávení | vlákno implementuje podle starého nebo zamítnutého ADR, odkazuje na neplatná rozhodnutí | start vlákna načtením aktuálního rejstříku a roadmapy, omezená délka vlákna, předávací poznámka |
| Sdílená slepá skvrna modelů | autor i revizor (i jiné rodiny) přehlédnou stejnou chybu v autorizaci nebo tajemstvích | negativní test od třetí strany, lidský checklist u `security`, matice autorizace v CI |
| Procesní přetížení | vlastník nestíhá číst artefakty, rozhodnutí se odkládají | minimální režim (5.6), komprese paměti, schvalování jen ADR a merge |
| Zdroj pravdy v chatu | HLD nebo rozhodnutí žijí jen ve znalostech nebo historii chatu; smazáním chatu zmizí | HLD, Plán, rejstřík a roadmapa ve sdílených souborech od Dne 0, záloha složky |
| PR upraví vlastní kontrolu | změna workflow nebo revizního skriptu oslabí check, který ten PR hodnotí | revize z base větve; změny `.github/` a skriptů CI vždy reviduje vlastník (CODEOWNERS) |
| Nekontrolované náklady revize | revize každého PR silným modelem, nikdo neví, kolik stojí; nebo tiché vypnutí po vyčerpání kreditu | samostatný workspace s limitem, levný model, výpis tokenů a ceny, vypnutí jen přepínačem (6.5) |
| Dlouhodobý klíč v CI | API klíče a hesla v secretech bez rotace, dostupné více jobům | federace identit (OIDC) jako cíl; do té doby jeden job, nejmenší rozsah, rotace |
| Konflikty v CHANGELOGu | paralelní PR soupeří o `[Unreleased]`, konflikty se řeší ručně, záznamy se ztrácejí | fragmenty v `changelog.d/`, spojení při vydání |
| Souhlas od AI | vlákno zavede změnu, protože oponent nebo revizor napsal „můžeš to zavést“ | jen výslovné „ano“ vlastníka; posudek je podklad (princip 1) |

## 14. Oponentury

- **Kdy:** plná oponentura jiným modelem u zásadních architektonických rozhodnutí, koncepce a metodiky. **Minimální oponentura** před Gate β a 1.0: podklad podle 17.7 do nového chatu (jiný projekt nebo jiný model) + vlastní revize vlastníka.
- **Kde:** vždy nový chat bez historie předchozích posudků (jinak oponent posuzuje vlastní závěry).
- **Jak:** samostatný podklad (oponent nemá přístup k projektu): účel, cíle a omezení, architektura, stav, rozhodnutí, gate, čísla, rizika, vlastní revize, otázky. Bez interních údajů.
- Oponentura vrací verdikt po bodech (přijmout/upravit/zamítnout) a odpovědi na otázky. Autor napíše **follow-up**: shody, rozdíly se syntézou, co už běží, návrhy změn se závažností, nákladem a měřítkem. Vlastník rozhodne, výsledek se zapíše jako ADR. **Verdikt oponenta není schválení:** ani „přijmout“ nebo „můžeš zavést“ v posudku nenahrazuje výslovné „ano“ vlastníka; vlákno do té doby nic nemění.
- Oponent je jiný model než autor; u zásadních věcí ideálně i člověk.

### 14.1 Změny samotné metodiky
**Kdy navrhnout změnu** (aspoň jedna situace):
1. **Opakovaný problém:** stejný typ chyby, zdržení nebo rizika se objevil ve více vláknech nebo PR a stávající pravidla ho nepokryla.
2. **Nový antivzor:** způsob selhání s praktickým dopadem, který není v kap. 13.2.
3. **Změna nástrojů nebo omezení:** nová možnost nebo omezení v Claude, GitHubu, CI nebo u poskytovatele modelu, která mění náklady, bezpečnost nebo průchodnost.
4. **Po oponentuře nebo bráně:** jako součást follow-upu po oponentuře koncepce či metodiky a po uzavření Gate β a Gate 1.0.
5. **Podnět vlastníka:** pravidlo překáží nebo chybí.

**Jak:** krátký podklad (problém → navrhovaná změna → dopad na vlastníka → alternativy) → oponentura v novém chatu, ideálně v projektu oponenta → zavedení jen po výslovném „ano“ vlastníka → záznam do změnovníku (verze, datum, stav, změny) a archivace předchozí verze.

**Povinné výstupy každé nové verze:**
- soubor s číslem verze v názvu (např. `metodika-ai-assisted-vyvoje-v1.3.md`); předchozí verze do `archiv/` beze změny;
- česká i anglická verze se stejnou strukturou kapitol a stejným obsahem (anglická se vytváří nebo aktualizuje v téže úpravě, ne později);
- obě jazykové verze projdou **stylistickou korekturou** (srozumitelnost, terminologie, jednotný styl, gramatika), ideálně jinou relací než autor změn; korektura nesmí změnit obsah ani rozsah sdělení a nesmí redukovat informace v textu (nic nepřidává ani neubírá) a ve změnovníku se uvede jako hotová.

**Co ne:** neměnit metodiku kvůli jednorázovému problému, který jde vyřešit v projektu (ADR, checklist, jednorázový skript); neměnit ji „za pochodu“ v implementačním vlákně. Poučení z vlákna se zapíše do paměti projektu a navrhne se samostatně.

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
| Náklady AI revize za měsíc (a průměr na PR) | v limitu workspace; trend sledovat |
| Konflikty v changelogu | 0 (fragmenty) |
| PR zastavené AI revizí (a podíl potvrzených nálezů) | sledovat trend; nula po dlouhou dobu = podezření na slabý revizor, ne na dokonalý kód |

## 16. Kontrolní seznamy

### 16.1 Den 0 (první vlákno, 1–2 dny)
- [ ] GitHub org, účet vlastníka org, 2FA, Claude GitHub App jen na repa produktu
- [ ] repo (licence rozhodnuta), ruleset main + tagy, Actions politika, security funkce, Renovate, CODEOWNERS, šablony PR a Issues, CONTRIBUTING, SECURITY.md, CHANGELOG, `docs/adr/`
- [ ] podpisový klíč vlastníka + záložní offline, identita tagů ověřená testovacím tagem
- [ ] doména, DNS, Email Routing, tokeny s nejmenším rozsahem
- [ ] Claude projekt: instrukce (17.1), sdílené složky (4.4) se zdrojem pravdy (`hld/HLD.md`, `hld/plan.md` jako kostra, rejstřík ADR, roadmapa, metodika), paměť (index + oblasti); nic jen v chatu
- [ ] CI kostra: lint, typy, testy, kontrakty importů, sken, build, AI revize jako check (skript z base větve, fail-closed, přepínač vypnutí)
- [ ] CODEOWNERS: vlastník povinný u `.github/` a skriptů CI
- [ ] AI revize: samostatný workspace s měsíčním limitem, levný model, výpis tokenů a ceny
- [ ] `changelog.d/` s fragmenty a jejich spojení v `release prepare`
- [ ] secrets v CI: seznam, rozsah, rotace (federace identit je cíl po betě)
- [ ] záloha sdílené složky (export nebo soukromé repo pro interní dokumenty) nastavená a jednou vyzkoušená obnova
- [ ] účet bota pro PR vláken, nebo vědomé rozhodnutí, že revize změn CI vlastníkem je jen procesní
- [ ] migrační mechanismus a tabulka verzí schématu ještě před první tabulkou; job testu upgradu připravený, povinný od prvního tagu
- [ ] první ADR: cíl a pozice, licence, stack, bezpečnostní principy, co nebudeme dělat

### 16.2 Před betou (Gate β)
- [ ] kritéria Gate β splněná a změřená
- [ ] test upgradu (od prvního vydání) a matice autorizace v CI, žádný otevřený vysoký nález
- [ ] klíče v CI jen v jednom jobu, s rozsahem, limitem a rotací v runbooku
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
- [ ] CI bez dlouhodobých klíčů tam, kde to poskytovatel umí (federace identit)

## 17. Šablony

### 17.1 Instrukce projektu (vložit do nového Claude projektu)
> Projekt: <název>. Repozitáře: <seznam>. Source of truth: soubory ve sdílené složce projektu `hld/HLD.md` a `hld/plan.md`, rejstřík ADR `pamet/rozhodnuti.md`, roadmapa `pamet/roadmapa.md`; metodika „Metodika AI-assisted vývoje“ (sdílené soubory) platí pro celý postup. Nic trvalého nesmí existovat jen v chatu.
> Pravidla:
> - Komunikace <jazyk>, technicky a stručně.
> - Nová rozhodnutí jako ADR (číslo z rejstříku, kontext, rozhodnutí, alternativy, důvod, důsledky, mění sekci HLD/Plánu). Po přijetí uprav HLD/Plán přímo. Bez přijatého ADR neměnit výchozí chování.
> - Souhlas je jen výslovná zpráva vlastníka; posudek AI oponenta nebo revizora je podklad, ne schválení.
> - Nevratné kroky (nasazení, tag, mazání dat, zprávy ven) jen na přímý textový pokyn vlastníka ve vlákně. Tagy podepisuje a pushuje vlastník.
> - Do veřejných rep nic interního (adresy, hostnamy, identity, reálná data, jména osob), jen placeholdery.
> - Každý PR splní definici hotovo a nese štítek; do Gate β ≥ 3 z 5 PR na ověření hodnoty; release train 1× týdně.
> - Kód nereviduje relace, která ho psala; bezpečnostní PR a změny `.github/` a skriptů CI reviduje i vlastník. Revize běží ze skriptu v base větvi.
> - Changelog jen jako fragmenty v `changelog.d/`; test upgradu N-1 → N od prvního vydání.
> - Commity z kontejneru bez přepisu identity; merge jen squash.
> - Čísla v dokumentech jen změřená, s commitem a během.
> - Architekturu posuzovat z pohledu bezpečnosti, přenositelnosti a nároků na cílový HW.

### 17.2 ADR
```
# ADR NNN – <název>
**Stav:** NÁVRH | PŘIJATO <vlastník, datum, odkaz na zprávu> | ZAMÍTNUTO | ODLOŽENO | NAHRAZENO ADR MMM
**Mění:** HLD – <sekce>; Plán – <sekce>. Souvisí: ADR …
## Kontext
## Rozhodnutí
## Alternativy  (tabulka varianta | proč ne)
## Důvod
## Důsledky
## Změny v HLD / Plánu (vlákno provede po přijetí)
## Oponentura (podklad, ne schválení)
## Otevřené otázky
```

### 17.3 PR šablona
```
## Co a proč
## ADR
- [ ] ADR NNN, stav v rejstříku i v souboru aktualizován (nebo: bez ADR, protože …)
## Definice hotovo
- [ ] fragment v changelog.d/ (+ fragment upgrade, pokud mění chování nebo schéma)
- [ ] testy pozitivní i negativní; u schématu migrace + test upgradu
- [ ] dopad na bezpečnost: ano/ne – proč
- [ ] docs / README / web upraveny (nebo úkol k vydání)
- [ ] nic interního v diffu
- [ ] mění .github/ nebo skripty CI: ano/ne (ano = revize vlastníka)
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
7. Je změna v changelogu (fragment security) a v docs/security.md?

### 17.5 Zadání AI revize (pro revizní relaci)
> Jsi nezávislý revizor. Dostaneš diff PR, související ADR a checklist. Nemáš zdůvodnění autora. Hledej důvody, proč PR nemergnout: chyby správnosti, fail-open, chybějící kontroly rolí, únik tajemství, nové síťové cesty, chybějící negativní testy, nesoulad s ADR, rozbitý upgrade, tvrzení v docs, která kód nesplňuje. Každý nález: závažnost (vysoká/střední/nízká), soubor:řádek, konkrétní scénář selhání, návrh opravy. Nic nevymýšlej. Nejistotu uveď zvlášť jako „k ověření“, ne jako nález. Když nenajdeš nic vysoké závažnosti, napiš výslovně „žádný nález vysoké závažnosti“.

### 17.6 Gate (osnova)
```
Gate <název>: (1) instalace a čas k hodnotě … (2) kvalita: metrika, práh, vzorek, interval, kdo rozhoduje … (3) výkon/paměť na HW … (4) upgrade … (5) bezpečnost … (6) komunikace limitů … 
Předregistrace: <soubor, commit>. Co se stane, když neprojde: <fallback>.
```

### 17.7 Podklad pro oponenta (osnova)
Zadání pro oponenta · produkt v jedné větě · cíle a omezení · trh · architektura a stack · bezpečnost · kvalita a čísla (s běhy) · rozhodnutí (přijatá/návrhy) · fáze a gate · roadmapa · rizika · vlastní revize · otázky. Na konci zadání: „Tvůj verdikt je podklad pro vlastníka, ne schválení.“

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


## 18. Změny proti předchozím verzím

### 18.1 Verze 1.2 (proti 1.1)
Sedm poučení z praxe (stejný den po zavedení 1.1):
1. **Zdroj pravdy od prvního dne ve sdílených souborech** (princip 9, 3.4, 4.1, 4.4, 16.1, 17.1, 17.2): HLD a Plán v `hld/`, ne ve znalostech chatu; po přijetí ADR se upravují přímo, šablona ADR bez „textu k vložení“; záloha složky. Důvod: smazáním chatu se ztratil jediný exemplář HLD a musel se obnovovat.
2. **Skripty AI revize z base větve; změny `.github/` a skriptů CI vždy reviduje vlastník** (3.2, 6.4, 17.3). Důvod: PR, který mění workflow nebo revizní skript, by si jinak mohl upravit vlastní check.
3. **Řízení nákladů AI revize** (nová 6.5, metriky): samostatný workspace s limitem, levný model u běžných PR, výpis tokenů a ceny, vypnutí jen výslovným přepínačem; revize fail-closed.
4. **CI bez uloženého klíče** přes federaci identit (OIDC/WIF) jako cílový stav; klíč v secretu jen přechodně a omezeně (3.2, 8, 16).
5. **CHANGELOG po fragmentech** (`changelog.d/`), spojení až při vydání (3.2, 6.2, 10, 17.3). Důvod: paralelní PR kolidovaly v `[Unreleased]` a merge pak vyžadoval ruční řešení konfliktu.
6. **Test upgradu N-1 → N od prvního vydání** (7, 9, 5.6, 16). Důvod: test vznikl až po zhruba deseti vydáních, kdy se přechody musely dohledávat zpětně.
7. **Posudek AI oponenta není souhlas vlastníka** (princip 1, role, 4.2, 6.1, 14, 17.1, 17.7). Důvod: posudek s větou „můžeš je zavést“ se snadno čte jako schválení a vlákno by pak zavádělo změny bez vlastníka.

Nové antivzory: zdroj pravdy v chatu, PR upraví vlastní kontrolu, nekontrolované náklady revize, dlouhodobý klíč v CI, konflikty v CHANGELOGu, souhlas od AI. Změnovník na začátku dokumentu.

**Úpravy po oponentuře 1.2 (2026-11-28; oponent: přijmout s úpravami; posudek je podklad, ne schválení):**
- Vyčerpaný limit, chyba API nebo timeout: `security` PR a změny CI dál fail-closed, ostatní PR projdou s výrazným upozorněním a fallbackem (6.4, 6.5).
- Kritéria silnějšího modelu revize: `security`, PR > ~300 řádků, `.github/`, skripty CI, migrace, autentizace; náhodný vzorek jako doplněk (6.5).
- Účet bota pro PR vláken jako doporučení (3.1); bez něj je revize změn CI vlastníkem procesní pravidlo, ne technické vynucení (6.4).
- Záloha sdílené složky jako povinný krok Dne 0 (16.1).
- Federace identit v CI až po betě, nejpozději Gate 1.0 (3.2, 5.6, 16.2, 16.3).
- Nová kap. 14.1 **Změny samotné metodiky** (kdy navrhnout, jak, co ne): návrh oponenta převzatý téměř beze změny, doplněný o archivace předchozí verze, zápis poučení do paměti místo změny za pochodu a (na pokyn vlastníka) povinné výstupy každé verze: soubor s verzí v názvu, česká i anglická verze, stylistická korektura obou.
- Stylistická korektura české i anglické verze (bez změny obsahu a rozsahu sdělení, bez redukce informací).
- Nepřijato: technická pojistka pro souhlas vlastníka (oponent: pravidlo stačí); předepsaný nástroj pro fragmenty changelogu. Antivzor „PR upraví vlastní kontrolu“ už v 1.2 byl.

### 18.2 Verze 1.1 (proti 1.0, po oponentuře 2026-11-28)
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
