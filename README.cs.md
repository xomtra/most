# MOST – Measured Oversight with Structured Traceability

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24760661.svg)](https://doi.org/10.5281/zenodo.24760661)

**Metodika pro AI-assisted vývoj, kde člověk rozhoduje a AI připravuje.**

> Stav tohoto README: verze 2.2.1, **PŘIJATO** vlastníkem 2026-12-21 (tag `v2.2.1`). Verze se číslují MAJOR.MINOR.PATCH (kap. 14.1). Anglická verze: `README.md`.
>
> SWOT je ke stavu 2026-12-17: hodnotí praxi projektu na verzi 1.6.0 a text 2.0.0 (kap. 18) tak, jak je napsán. Změny 2.1.0 a 2.2.0 (kap. 18 každé verze) hodnocení nemění, protože jejich účinek zatím není doložen praxí. Verze 2.1.0 se dotýká W2 (nové povinnosti vlastníka metodiky: výběr podnětů, schválení jejich přesného znění, neveřejný kanál), W6 (bilance pravidel a měkký rozpočet velikosti v kap. 14.1), W7 a O3 (kanál zpětné vazby: smyčka zlepšování v kap. 14.5, šablony issue a `SECURITY.md`; ke dni 2026-12-21 má repozitář 18 issue, všechna se štítkem `podnet` a založená účtem bota projektu, žádné zvenku) a T3 a T4 (obsah issue je nedůvěryhodný vstup; podmínky zveřejnění podnětu). Verze 2.2.0 se dotýká S1 (povinné schválení PR platí vždy, kap. 3.2), T3 (vzdálený přístup agenta na stroj vlastníka jen z prostředí, kde agent nedosáhne na přístupové údaje ani podpisový klíč vlastníka, kap. 3.5) a W6 (úklidová revize odstranila 12 opisů; český text má 27 046 slov a 1 130 řádků proti 27 026 a 1 141 ve 2.1.0 a 24 696 a 1 062 ve 2.0.0).

MOST je praktická metodika pro vývoj software, kde kód, testy a dokumentaci píše převážně AI (Claude) a rozhoduje jeden vlastník produktu nebo malý tým. Popisuje role, nastavení GitHubu a CI, cyklus PR, nezávislou revizi, bezpečnost, migrace, vydávání, šablony a kontrolní seznamy. Od verze 2.0.0 má obecné jádro, které platí pro každý projekt, a profily P1–P5 s pravidly jen pro produkt s určitou vlastností: instalace u uživatele, analytický výstup, přihlášení uživatelů, veřejný web, veřejný projekt (kap. 4.7). Od verze 2.1.0 projekty zapisují tření s metodikou a podněty ke změně posílají zpět do tohoto repozitáře (smyčka zlepšování, kap. 14.5; viz Zpětná vazba a bezpečnost). Vznikla z praxe jednoho reálného open-source projektu a z opakované nezávislé oponentury.

## Pro koho je
- Jeden vlastník nebo malý tým, AI agenti píšou většinu změn pod samostatným účtem bota (kap. 3.1), repozitář na GitHubu (ideálně veřejný), CI v GitHub Actions.
- Produkty, kde záleží na bezpečnosti, upgradu a pravdivé komunikaci (self-hosted software, datové platformy, nástroje pro uživatele). Díky profilům ji lze od verze 2.0.0 použít i pro jiné typy produktů (např. SaaS, knihovna, CLI); praxi s nimi zatím nemá.
- Méně vhodná pro velké týmy s vlastním procesem a lidskými revizory, pro jednorázové prototypy a pro projekty bez verzovaných dat.

## Jak začít
1. Přečtěte úvod, pojmy, kap. 1 (principy) a 5.6 (minimální režim).
2. Vložte text kap. 17.1 do instrukcí projektu a projděte kontrolní seznam Den 0 (kap. 16.1, první část).
3. Založte adopční záznam (kap. 14.1) jen v rozsahu minimálního režimu: výchozí stav pravidel je „platí“, mechanismy do Gate β zapište jako „ručně“ nebo „plán s termínem“. U každého profilu uveďte „platí“, nebo „neplatí, protože produkt vlastnost nemá“ (kap. 4.7). Smyčku zlepšování (kap. 14.5) smíte označit „neadoptováno“ s důvodem; podmínky zveřejnění podnětu (kap. 14.1) platí i tak.
4. Připněte verzi: do instrukcí projektu zapište číslo a tag verze, podle které projekt jede (kap. 14.2). Aktuální verze je 2.2.1 (tag `v2.2.1`). Novější verzi převezměte až po analýze nesouladu a se souhlasem vlastníka.

**Pro stávající uživatele (do 1.4 bez připnutí):** za připnutou se považuje poslední verze, ke které máte adopční záznam. Zapište ji do instrukcí dřív, než začnete číst text z `main` (kap. 14.2). Každá verze je dohledatelná tagem `vX.Y.Z`. Přechod z řady 1.x na řadu 2.x je MAJOR: adopční záznam uvede platné profily a převod stavů podle kap. 18 verze 2.0.0 (`archive/`, odstavec „Převod“). Přechody uvnitř řady 2.x (2.0.0 → 2.1.0 → 2.2.0) jsou MINOR: adopční záznam pokryje jen položky z odstavce „Převod“ v kap. 18 každé přeskočené verze (starší verze v `archive/`); analýza nesouladu zahrne kap. 18 všech přeskočených verzí (kap. 14.2). Při přechodu na 2.2.0 zapne projekt s botem bez povinného schválení toto schválení jako migraci rulesetu (kap. 3.2) a vzdálený přístup agenta na stroj vlastníka použije až po ověření, že agent nedosáhne na přístupové údaje ani podpisový klíč vlastníka (kap. 3.5).

**Upozornění k řadě 2.1** (kap. 14.2): 3.5 připouštěl vzdálený přístup agenta na stroj vlastníka i pro podpis, bez oddělení přístupových údajů a podpisového klíče vlastníka; opraveno v 2.2.0 (viz `CHANGELOG.md`).

## Soubory
| Soubor | Obsah |
|---|---|
| `metodika-ai-assisted-vyvoje-v2.2.md` | česká verze (text pro AI kontext) |
| `ai-assisted-development-methodology-v2.2.md` | anglická verze se stejnou strukturou |
| `CHANGELOG.md`, `CHANGELOG.en.md` | historie změn starších verzí |
| `archive/` | předchozí verze beze změny (česky 1.0–2.1, anglicky 1.1–2.1) |
| `LICENSE` | licence CC BY 4.0 |
| `CITATION.cff` | údaje pro citaci metodiky |
| `SECURITY.md` | neveřejná hlášení: vady pravidel s bezpečnostním dopadem a podněty, které nemají být veřejné |
| `.github/ISSUE_TEMPLATE/` | šablony issue: podnět ke změně metodiky, chyba v textu |
| `scripts/check_profiles.py` | kontrola značek profilů `[P1]`–`[P5]` v CZ a EN proti výčtu v kap. 4.7 |
| `tests/` | negativní testy kontroly značek |
| `.github/workflows/profiles.yml` | workflow, které kontrolu značek a její testy spouští u každého PR |

Skripty a checky, které text metodiky jmenuje, v repozitáři nejsou; text popisuje jejich požadované chování. Kontrola značek je infrastruktura repozitáře metodiky, ne součást metodiky.

## Licence
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.cs). Text smíte sdílet a upravovat i pro komerční účely, pokud uvedete autora, odkaz na licenci a vyznačíte změny. Autor: Miroslav Dvořák. Text vznikl ve spolupráci s AI (Claude); poskytuje se bez záruky a nenahrazuje bezpečnostní audit. Zdroj: [github.com/xomtra/most](https://github.com/xomtra/most).

## Zpětná vazba a bezpečnost
- **Podněty ke změně metodiky** z projektů, které MOST používají (i z externích): issue šablonou „Podnět ke změně metodiky“ (formát záznamu MOST 17.15, postup 14.5). Repozitář je veřejný a účet autora issue je vidět; nic interního sem nepatří.
- **Neveřejně** (vada pravidla s bezpečnostním dopadem, podnět se skrytým zdrojem): e-mail na info@xomtra.com podle [`SECURITY.md`](SECURITY.md). Zranitelnosti produktů sem nepatří.
- Chyby v textu beze změny pravidla: šablona „Chyba v textu“.

## Citace
Archivováno na Zenodo: [doi:10.5281/zenodo.24760661](https://doi.org/10.5281/zenodo.24760661) (DOI pro všechny verze; každá verze má na Zenodo i vlastní). DOI verze 2.2.1: [doi:10.5281/zenodo.25487832](https://doi.org/10.5281/zenodo.25487832); verze 2.2.0: [doi:10.5281/zenodo.25467688](https://doi.org/10.5281/zenodo.25467688); verze 2.1.0: [doi:10.5281/zenodo.25431173](https://doi.org/10.5281/zenodo.25431173). Údaje pro citaci jsou v `CITATION.cff` a GitHub je nabízí pod „Cite this repository“. Citujte verzi, kterou se váš projekt řídí (kap. 14.2).

---

## SWOT: kde je metodika silná a kde slabá

**Na čem stojí:** jeden projekt (open-source datová platforma, tři veřejná repa: produkt, web a server novinek), období 2026-11-22 až 2026-12-17: 403 mergnutých PR (306 produkt, 77 web, 20 server novinek), 28 vydání produktu (poslední 2026-12-14, první beta 0.15.0 2026-12-11); metodika ve verzích 1.0.0–2.0.0, projekt od 2026-12-14 připnutý na 1.6.0, předtím na 1.1–1.5 s adopčními záznamy. Počty jsou z GitHub API k 2026-12-17 00:45 UTC. Ostatní podklady jsou záznamy projektu (PR, běhy CI, nastavení repa, rozhodnutí, oponentury).

**Jak je hodnoceno:** druh důkazu **M** = změřeno (běh, počet z API), **D** = doloženo záznamem (stav repa, PR, rozhodnutí), **P** = pozorování z praxe bez záznamu, **O** = odhad nebo úsudek. Dopad na cíl metodiky (bezpečný a udržitelný vývoj s AI): **V** vysoký, **S** střední, **N** nízký. U příležitostí a hrozeb i pravděpodobnost (V/S/N). Položky v kvadrantu jsou seřazené podle dopadu.

**Omezení hodnocení:** jeden projekt, jeden vlastník, 26 dní (2026-11-22 až 12-17), Gate β formálně nevyhlášená, bez kontrolní skupiny. Autor, revizor, tester i většina oponentur byly stejná rodina modelů. Původní analýzu (k 2026-12-01, verze 1.4) připravila AI, která metodiku spoluvytvářela, a posoudili ji dva AI oponenti (jeden jiné rodiny). Tuto aktualizaci (k 2026-12-17, verze 2.0.0) připravila stejná rodina modelů bez nové oponentury; věcnou správnost proti záznamům projektu zkontrolovala jiná relace. Hodnocení je podklad, rozhoduje vlastník. Projekt, ze kterého hodnocení vychází, je na 1.6.0, takže položky k profilům 2.0.0 hodnotí text, ne praxi (O).

**Posun proti hodnocení k 2026-12-01:** W1 a W8 oslabeny (mechanismy 1.3 a 1.4 už běží v povinných checcích), S2, S6 a T3 doplněny o nové záznamy, W4 trvá (podíl PR na analýzy klesl, tempo vydávání se zklidnilo), W2 a W6 zesíleny (1.5 přidala povinnosti a text), nově S8 (dohledatelné verze) a W10 (mechanismy jsou kód, který selhává).

**Posun proti hodnocení k 2026-12-02:** W4 zesílena (podíl PR na analýzy dál klesl), W5 a W8 doplněny o nová měření (běhy revize, zelený staging čtyř vydání), W6 upravena (text dál roste, ale profily oddělují, co se projektu netýká), W9 a T6 upřesněny (podtitul a pravidla už neváží metodiku na Cloudflare a jeden typ produktu; hodnocení beze změny, účinek profilů zatím není doložen), O5 částečně využita (profily 2.0.0), S8 doplněna o MAJOR verzi.

### Silné stránky (S)
| # | Silná stránka | Důkaz | Dopad |
|---|---|---|---|
| S1 | **Člověk rozhoduje, AI připravuje.** ADR, výslovné „ano“ vlastníka, posudek AI není souhlas; nevratné kroky jen na přímý pokyn. | D: žádné ADR ani změna metodiky nebyly přijaty bez výslovného „ano“ vlastníka; přechod projektu na 1.5.0 proběhl až po analýze nesouladu, oponentuře a souhlasu vlastníka a úroveň obou verzí PATCH určil vlastník. (Neplatí pro drobná rozhodnutí uvnitř vláken – viz W2 a antivzory.) | V |
| S2 | **Nezávislá kontrola ve více vrstvách:** AI revize jinou relací ze skriptu v base větvi, negativní testy od třetí relace s mutační kontrolou, checklist vlastníka u `security`, oponentura modelem jiné rodiny. | M: jedna sada nezávislých testů (350+ testů) chytila všech 18 vložených mutací a našla 7 mezer – mutace ale vkládal sám autor testů, nejde o nezávislé měření; D: nezávislý negativní test jiné relace našel u nového povinného checku obejití střední závažnosti, opravené před merge; D: bezpečnostní revize fáze před betou bez nálezu vysoké závažnosti; D: text 1.5.0 prošel dvěma koly oponentury modelem jiné rodiny | V |
| S3 | **Upgrade a data od prvního řádku dat:** migrace s verzí schématu, changelog po fragmentech. | D: migrace s verzí schématu od začátku; M: test upgradu N-1 → N běží v CI od zhruba 10. vydání (vznikl pozdě, což vedlo k pravidlu „od prvního vydání“); D: test upgradu na `main` blokuje zveřejnění obrazů, povinným checkem PR ale zatím není | S |
| S4 | **Metodika se učí z reálných selhání:** antivzory a pravidla s doloženým spouštěčem, postup změn 14.1 s oponenturou. | D: každá položka změn verze má doložený důvod z praxe; chyby nových mechanismů (W10) se opravují dalším PR s testy, ne jejich vypnutím | S |
| S5 | **Konkrétnost:** šablony (ADR, PR, checklisty, zadání revize a testů, rejstřík ADR, roadmapa), kontrolní seznamy, metriky. | D: rejstřík ADR a roadmapa projektu byly podle šablon 1.5 přestavěny za jeden den a šablona PR nese řádek oponentury; O: nové vlákno začíná bez vymýšlení postupu | S |
| S6 | **Měřitelné brány s předregistrací.** | D: měření brány kvality dvakrát neprošlo, třetí běh prošel všemi podmínkami; každá změna metody šla přes ADR s oponenturou, odchylka v dílčí buňce jen s výslovným souhlasem vlastníka; body brány před betou se uzavírají jednotlivě se záznamem a potvrzením vlastníka | S |
| S7 | **Zdroj pravdy v souborech.** | D: po ztrátě dokumentu se smazáním chatu se ztráta za 4 dny neopakovala (krátké okno); stav před přestavbou rejstříku a roadmapy zůstal archivovaný v souborech | N |
| S8 | **Dohledatelné verze metodiky:** číslování MAJOR.MINOR.PATCH, podepsaný tag každé verze od 1.4.0, projekt připnutý na konkrétní verzi, kontrola značek profilů v CI repozitáře metodiky. | D: projekt čte metodiku z tagu připnuté verze; přechod na 1.6.0 proběhl adopčním záznamem po analýze nesouladu; MAJOR 2.0.0 prošla oponenturou B a dvěma koly C, korekturou a revizí README jinou relací a má podepsaný tag | S |

### Slabé stránky (W)
| # | Slabá stránka | Důkaz | Dopad |
|---|---|---|---|
| W1 | **Pravidlo bez mechanismu.** Text předbíhá zavedení, mezera se ale zkrátila na dny. | D: dva dny po přijetí 1.3 neběžel žádný z jejích mechanismů a následovaly kolize čísel migrací a ruční merge přes červenou revizi; k 2026-12-02 běží všechny čtyři (rozpočet kol, potvrzené riziko, check migrací, lint xfail) a důkaz u přijatého rizika z 1.4 v povinných checcích PR se zdrojem GitHub Actions. Mechanismy 1.5 (kontrola provázanosti, úrovně oponentury, operace roadmapy) jsou zatím ruční, nebo je spouští skript na požádání, který pokrývá jen první část kontrol | S |
| W2 | **Zátěž a jediný bod selhání: vlastník.** Rozhodnutí, merge, checklisty, oponentury a tagy jdou přes jednoho člověka; zástup v rozhodování není. Verze 1.4 a 1.5 přidaly opakované povinnosti (adopční záznam, revize registru, část B checklistu, operace roadmapy se zdrojem, úrovně oponentury u ADR a PR, ruční předání oponentury jiné rodině modelu, podepsaný tag každé verze). | D: tag jedné verze metodiky vlastník dvakrát vytvořil na chybném commitu, než ho vytvořil správně; runbook kontinuity a záložní podpisový klíč offline zmírňují dopad výpadku, ne zátěž; P: rozhodnutí se hromadí do krátkých oken; čas vlastníka není měřený | V |
| W3 | **Korelované chyby jedné rodiny modelů** (autor, revizor, tester, většina oponentur), revize levným modelem. | D: oponentura textu metodiky už probíhá i modelem jiné rodiny; AI revize všech PR produktu, i `security`, dál běží jedním levným modelem stejné rodiny (známá odchylka od 6.5); O: přínos druhého modelu pro revizi PR zatím není změřen | V |
| W4 | **Priority se nedrží.** | M: od 2026-12-03 mergnuto 78 PR produktu, všechny se štítkem; `security` 47, `infra` 20, `gate-beta` 8, `analyzy` 6 (štítky se mohou překrývat). PR na analýzy a bránu tvoří 17 % (13 ze 78), samotné analýzy 8 %, pod cílem ≥ 60 % a méně než k 2026-12-02 (31 %). M: 4 vydání za 15 dní (0.14.1, 0.15.0-rc.1, 0.15.0, 0.16.0), release train a strop 1 minor za kalendářní týden se drží (0.15.0 v pátek, 0.16.0 v pondělí) | V |
| W5 | **Šum a náklady AI revize.** | M: workflow AI revize běžel celkem 1411×, z toho 559× od 2026-12-03 (78 mergnutých PR; počet zahrnuje i nemergnuté PR a opakované události); D: u jednoho PR s přijatým rizikem revize přiřazovala tentýž nález pokaždé jinému souboru a třídě; převzetí verdiktu při schválení (6.4 ve 2.0.0) má opakované běhy omezit, účinek zatím není změřen | S |
| W6 | **Rozsah a tempo změn metodiky:** čtenář se těžko orientuje, co platí. Profily 2.0.0 oddělují pravidla, která se projektu netýkají, celkový text ale dál roste. | M: český text 1062 řádků a 24,7 tis. slov (1.6: 989 a 22,4 tis., 1.4: 678 a 13,7 tis.); 10 verzí za 20 dní (2026-11-28 až 12-17), z toho jedna MAJOR; po 1.6.0 dva týdny bez nové verze | S |
| W7 | **Úzký základ důkazů:** jeden projekt, 26 dní, bez kontrolní skupiny, bez zpětné vazby zvenku; počty PR a vydání měří aktivitu, ne kvalitu; profily 2.0.0 zatím nevyzkoušel projekt jiného typu. | D: repo metodiky je veřejné od 2026-12-01 a nemá žádné issue zvenku | S |
| W8 | **Účinek mechanismů zatím není změřen.** | D: metriky kap. 15 se nepočítají automaticky; M: staging prošel zeleně u všech čtyř vydání od 2026-12-03 (předtím třikrát po sobě neprošel); D: postupné vydání (Promote po canary) proběhlo u 0.14.1 po plné 24h canary, u 0.15.0 se zkrácenou canary podle nového ADR projektu; O: přínos merge okna a hlášení ke schválení (1.6.0) zatím jen pozorován, ne měřen | S |
| W9 | **Vazba na platformy** (Claude projekt, kontejnery, konektor, GitHub rulesets); přenos jinam vyžaduje úpravy. Od 2.0.0 jsou Cloudflare a konkrétní nástroje (pytest, cosign, Trivy, CodeQL) jen příklady. | D: několik pravidel řeší chování konkrétní platformy; ruleset repozitáře neumí připnout workflow, které smí hlásit povinný check (T3) | S |
| W10 | **Vynucující mechanismy jsou kód, který selhává** a který je třeba udržovat a testovat. | D: oprava jednoho povinného checku rozbila jeho běh u události revize na `main` a blokovala merge PR, dokud chybu neopravil další PR; nezávislý test našel u téhož checku obejití (S2) | S |

### Příležitosti (O)
| # | Příležitost | Pravděpodobnost | Dopad |
|---|---|---|---|
| O1 | **Dokončit automatizaci adopce a metrik:** mechanismy pravidel už v CI běží (W1); zbývají stav pravidel, metriky kap. 15 a zbytek kontroly provázanosti. Sníží W2 a W8. | V | V |
| O2 | **Druhý model jiné rodiny** i jako revizor PR, nejdřív u `security`. Sníží W3 a W5. | S | V |
| O3 | **Zveřejnění (CC BY 4.0) a zpětná vazba** z dalších projektů rozšíří základ důkazů (W7). | S | S |
| O4 | **Nové funkce platforem:** merge fronta, federace identit, lepší zápisové API agentů, připnutí workflow povinných checků rulesetem organizace (W9, T3). | S | S |
| O5 | **Profily a lehký vstup:** profily 2.0.0 (pravidla jen pro produkt s danou vlastností) s minimálním režimem a nevypnutelným jádrem sníží vstupní bariéru i pro jiné typy produktů (W6, W7), pokud je ověří projekt jiného typu. | S | S |

### Hrozby (T)
| # | Hrozba | Pravděpodobnost | Dopad |
|---|---|---|---|
| T1 | **Procesní divadlo:** forma (štítky, checklisty, ADR) bez skutečné kontroly, falešný pocit bezpečí. Štítek u všech PR priority nezměnil (W4); zelený check neznamená bezpečí, když je známé riziko přijaté (T3). | S | V |
| T2 | **Únava vlastníka:** schvalování „naslepo“, odkládání checklistů, vypínání kontrol, chyby v ručních krocích. Doloženo: chybné tagy (W2), jeden PR webu mergnutý bez revize jako výslovná výjimka, u něhož dodatečná revize vedla k opravnému PR. | S | V |
| T3 | **Útok na AI pipeline:** prompt injection z veřejných issue, PR a komentářů čtených agenty s právem zápisu; účet bota a klíč revize jako cíl; podvržený povinný check. Doloženo: povinný check lze vykázat jobem jiného workflow se stejným názvem; nový check to odhalí jen tehdy, když sám běží; ruleset repozitáře tomu nezabrání a riziko je přijaté s bodem v checklistu vlastníka. | S | V |
| T4 | **Únik interních údajů** při zveřejnění projektových artefaktů. | S | V |
| T5 | **Jeden poskytovatel modelu a platforma:** změna ceny, dostupnosti, modelu nebo rulesetů rozbije mechanismy nebo rozpočet. | S | S |
| T6 | **Chybné použití bez kontextu:** převzetí celé metodiky najednou bez minimálního režimu zahltí nový projekt; profily mohou snížit počet pravidel, která se projektu netýkají (O), délku textu ne (W6). | S | S |
| T7 | **Tempo modelu předbíhá ověřování:** tlak vydávat rychleji, než stíhají brány a revize. | S | S |
| T8 | **Právní nejistota** autorství a licence textu a kódu generovaného AI; podmínky poskytovatele. | N | S |

### Vyhodnocení (TOWS) a co z toho plyne
| Strategie | Opatření | Kde v metodice |
|---|---|---|
| **SO** | Zveřejnit i s vlastními adopčními záznamy jako vzorem, otevřeně včetně toho, které mechanismy běží a které jsou ručně; druhý model jiné rodiny doplnit i do revize PR, jakmile měření ukáže přínos. | 14.1, 14.2, 6.4, 6.5 |
| **WO** | Stav pravidel a metriky kap. 15 počítat v CI; lehký profil pro nové projekty; povinné checky hlásit jen z připnutého workflow, kde to platforma umožní. | 14.1, 15, 5.6, 3.2 |
| **ST** | Nevratné kroky, `security` a nevypnutelné jádro zůstávají u vlastníka i při tlaku na tempo; veřejný obsah jen jako data, ne pokyny. | 1, 2, 6.4, 8, 14.1 |
| **WT** | Hlídat zátěž vlastníka (rozhodování jen o ADR, merge a měsíčním výběru, rozpočet kol, dopad na vlastníka u každé změny metodiky); mechanismy jen s testy a nezávislým negativním testem; kontrola před zveřejněním bez interních údajů. | 5.6, 5.3, 6.4, 7, 12, 14.1 |

**Závěr:** metodika je nejsilnější v řízení rozhodnutí a nezávislé kontrole (S1, S2): tam má doložené výsledky. Verze 2.0.0 oddělila obecné jádro od pravidel pro určitý typ produktu, takže je méně vázaná na jeden projekt a platformu (W9, T6), ale účinek profilů zatím nikdo neověřil v praxi (W7). Nejslabší zůstává v dodržení vlastních priorit a v zátěži jednoho vlastníka (W4, W2): podíl práce na hodnotě od posledního hodnocení dál klesl. Největší nejistotou je, zda mechanismy skutečně sníží šum a zátěž (W5, W8), a zda výsledky platí mimo jeden projekt a jednu rodinu modelů (W3, W7). Doporučené použití: začít minimálním režimem, v adopčním záznamu určit platné profily, připnout verzi, zavádět po kapitolách a u každého pravidla s „Vynucení“ zapsat termín jeho mechanismu.
