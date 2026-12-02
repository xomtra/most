# MOST – Measured Oversight with Structured Traceability

**Metodika pro AI-assisted vývoj, kde člověk rozhoduje a AI připravuje.**

> Stav tohoto README: verze 1.5.0, **PŘIJATO** vlastníkem 2026-12-02. Verze se číslují MAJOR.MINOR.PATCH (kap. 14.1). Anglická verze: `README.md`.

MOST je praktická metodika pro vývoj software, kde kód, testy a dokumentaci píše převážně AI (Claude) a rozhoduje jeden vlastník produktu nebo malý tým. Popisuje role, nastavení GitHubu a CI, cyklus PR, nezávislou revizi, bezpečnost, migrace, vydávání, šablony a kontrolní seznamy. Vznikla z praxe jednoho reálného open-source projektu a z opakované nezávislé oponentury.

## Pro koho je
- Jeden vlastník nebo malý tým, AI agenti píšou většinu změn, repozitář na GitHubu (ideálně veřejný), CI v GitHub Actions.
- Produkty, kde záleží na bezpečnosti, upgradu a pravdivé komunikaci (self-hosted software, datové platformy, nástroje pro uživatele).
- Méně vhodná pro velké týmy s vlastním procesem a lidskými revizory, pro jednorázové prototypy a pro projekty bez verzovaných dat.

## Jak začít
1. Přečtěte úvod, pojmy, kap. 1 (principy) a 5.6 (minimální režim).
2. Vložte text kap. 17.1 do instrukcí projektu (vyplněný příklad: `examples/instrukce-projektu-priklad.md`) a projděte kontrolní seznam Den 0 (kap. 16.1, první část).
3. Založte adopční záznam (kap. 14.1) jen v rozsahu minimálního režimu: výchozí stav pravidel je „platí“, mechanismy do Gate β zapište jako „ručně“ nebo „plán s termínem“.
4. Připněte verzi: do instrukcí projektu zapište číslo a tag verze, podle které projekt jede (kap. 14.2). Novější verzi převezměte až po analýze nesouladu a se souhlasem vlastníka.

**Pro stávající uživatele (do 1.4 bez připnutí):** za připnutou se považuje poslední verze, ke které máte adopční záznam. Zapište ji do instrukcí dřív, než začnete číst text z `main` (kap. 14.2). Každá verze je dohledatelná tagem `vX.Y.Z`.

## Soubory
| Soubor | Obsah |
|---|---|
| `metodika-ai-assisted-vyvoje-v1.5.md` | česká verze (text pro AI kontext) |
| `ai-assisted-development-methodology-v1.5.md` | anglická verze se stejnou strukturou |
| `CHANGELOG.md`, `CHANGELOG.en.md` | historie změn starších verzí |
| `archive/` | předchozí verze beze změny |
| `examples/` | ilustrační příklady vyplněných šablon (nejsou textem metodiky) |

Skripty a checky, které text jmenuje, nejsou součástí; text popisuje jejich požadované chování.

## Licence
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.cs). Text smíte sdílet a upravovat i pro komerční účely, pokud uvedete autora, odkaz na licenci a vyznačíte změny. Autor: Miroslav Dvořák. Text vznikl ve spolupráci s AI (Claude); poskytuje se bez záruky a nenahrazuje bezpečnostní audit. Zdroj a zpětná vazba: [github.com/xomtra/most](https://github.com/xomtra/most) (Issues).

---

## SWOT: kde je metodika silná a kde slabá

**Na čem stojí:** jeden projekt (open-source datová platforma, dvě veřejná repa), období 2026-11-22 až 2026-12-01: 238 mergnutých PR (185 produkt, 53 web), 23 vydání produktu; metodika ve verzích 1.0–1.4. Počty jsou z GitHub API k 2026-12-01. Ostatní podklady jsou záznamy projektu (PR, běhy CI, rozhodnutí, oponentury).

**Jak je hodnoceno:** druh důkazu **M** = změřeno (běh, počet z API), **D** = doloženo záznamem (stav repa, PR, rozhodnutí), **P** = pozorování z praxe bez záznamu, **O** = odhad nebo úsudek. Dopad na cíl metodiky (bezpečný a udržitelný vývoj s AI): **V** vysoký, **S** střední, **N** nízký. U příležitostí a hrozeb i pravděpodobnost (V/S/N). Položky v kvadrantu jsou seřazené podle dopadu.

**Omezení hodnocení:** jeden projekt, jeden vlastník, devět dní (2026-11-22 až 12-01), bez kontrolní skupiny. Autor, revizor, tester i většina oponentur byly stejná rodina modelů. Analýzu připravila AI, která metodiku spoluvytvářela, a posoudili ji dva AI oponenti (jeden jiné rodiny); verdikty oponentů jsou podklad, rozhoduje vlastník. Platí pro verzi 1.4.

### Silné stránky (S)
| # | Silná stránka | Důkaz | Dopad |
|---|---|---|---|
| S1 | **Člověk rozhoduje, AI připravuje.** ADR, výslovné „ano“ vlastníka, posudek AI není souhlas; nevratné kroky jen na přímý pokyn. | D: žádné ADR ani změna metodiky nebyly přijaty bez výslovného „ano“ vlastníka; posudky oponentů se slovem „přijmout“ se nezačaly zavádět dřív. (Neplatí pro drobná rozhodnutí uvnitř vláken – viz W2 a antivzory.) | V |
| S2 | **Nezávislá kontrola ve více vrstvách:** AI revize jinou relací ze skriptu v base větvi, negativní testy od třetí relace s mutační kontrolou, checklist vlastníka u `security`. | M: jedna sada nezávislých testů (350+ testů) chytila všech 18 vložených mutací a našla 7 mezer – mutace ale vkládal sám autor testů, nejde o nezávislé měření; D: bezpečnostní revize fáze před betou bez nálezu vysoké závažnosti | V |
| S3 | **Upgrade a data od prvního řádku dat:** migrace s verzí schématu, changelog po fragmentech. | D: migrace s verzí schématu od začátku; M: test upgradu N-1 → N běží v CI od zhruba 10. vydání (vznikl pozdě, což vedlo k pravidlu „od prvního vydání“) | S |
| S4 | **Metodika se učí z reálných selhání:** antivzory a pravidla s doloženým spouštěčem, postup změn 14.1 s oponenturou. | D: každá položka změn verze má doložený důvod z praxe | S |
| S5 | **Konkrétnost:** šablony (ADR, PR, checklisty, zadání revize a testů), kontrolní seznamy, metriky. | O: nové vlákno začíná bez vymýšlení postupu | S |
| S6 | **Měřitelné brány s předregistrací.** | D: měření brány kvality dvakrát neprošlo; každá změna metody šla přes ADR s oponenturou, odchylka v dílčí buňce jen s výslovným souhlasem vlastníka | S |
| S7 | **Zdroj pravdy v souborech.** | D: po ztrátě dokumentu se smazáním chatu se ztráta za 3 dny neopakovala (krátké okno) | N |

### Slabé stránky (W)
| # | Slabá stránka | Důkaz | Dopad |
|---|---|---|---|
| W1 | **Pravidlo bez mechanismu.** Text předbíhá zavedení. | D: z mechanismů verze 1.3 v projektu po 2 dnech neběžel žádný (rozpočet kol, potvrzené riziko, check migrací, lint xfail); P: následovaly kolize čísel migrací a ruční merge přes červenou revizi. Verze 1.4 tomu má předejít adopčním záznamem (W8). | V |
| W2 | **Zátěž a jediný bod selhání: vlastník.** Rozhodnutí, merge, checklisty a oponentury jdou přes jednoho člověka; zástup při nedostupnosti není. Verze 1.4 přidává tři opakované povinnosti (adopční záznam, revize registru, část B checklistu). | P: rozhodnutí se hromadí do krátkých oken; čas vlastníka není měřený | V |
| W3 | **Korelované chyby jedné rodiny modelů** (autor, revizor, tester, většina oponentur), revize levným modelem. | O: metodika to uvádí jako riziko; měření druhého modelu probíhá | V |
| W4 | **Priority a tempo vydávání se nedrží.** | M: 81 ze 185 mergnutých PR produktu má štítek (zbylých 104 vzniklo před zavedením štítků); z nich `security` 39, `infra` 17, `analyzy` 15, `gate-beta` 14 (štítky se mohou překrývat). PR na analýzy a bránu tvoří nejvýš ~36 % štítkovaných, pod cílem ≥ 60 %; bez štítků u starších PR to nejde zobecnit. Vydání: 23 za 8 dní (2026-11-23 až 11-30), i po zavedení release trainu 2 minor verze za 2 dny | V |
| W5 | **Šum a náklady AI revize.** | M: u dvou `security` PR 8 a 10 běhů revize; u jiného PR červená revize na 9 commitech po sobě kvůli výjimce, kterou vlastník přijal | S |
| W6 | **Rozsah a tempo změn metodiky:** ~680 řádků (CZ), 5 verzí za 4 dny; čtenář se těžko orientuje, co platí. | M | S |
| W7 | **Úzký základ důkazů:** jeden projekt, devět dní, před betou, bez kontrolní skupiny; počty PR a vydání měří aktivitu, ne kvalitu. | D | S |
| W8 | **Mechanismy 1.4 jsou zatím jen procesní** (adopční záznam, rezervace čísel, kolo revize, důkaz u přijatého rizika); účinek ukážou až metriky kap. 15. | O | S |
| W9 | **Vazba na platformy** (Claude projekt, kontejnery, konektor, GitHub rulesets, Cloudflare); přenos jinam vyžaduje úpravy. | D: několik pravidel řeší chování konkrétní platformy | S |

### Příležitosti (O)
| # | Příležitost | Pravděpodobnost | Dopad |
|---|---|---|---|
| O1 | **Automatizace adopce a metrik:** checky v CI, které hlásí stav pravidel a počítají metriky kap. 15. Odstraní W1, sníží W2. | V | V |
| O2 | **Druhý model jiné rodiny** jako revizor a oponent. Sníží W3 a W5. | S | V |
| O3 | **Zveřejnění (CC BY 4.0) a zpětná vazba** z dalších projektů rozšíří základ důkazů (W7). | S | S |
| O4 | **Nové funkce platforem:** merge fronta, federace identit, lepší zápisové API agentů. | S | S |
| O5 | **Lehký profil** (minimální režim a nevypnutelné jádro) sníží vstupní bariéru (W6). | S | S |

### Hrozby (T)
| # | Hrozba | Pravděpodobnost | Dopad |
|---|---|---|---|
| T1 | **Procesní divadlo:** forma (štítky, checklisty, ADR) bez skutečné kontroly, falešný pocit bezpečí. | S | V |
| T2 | **Únava vlastníka:** schvalování „naslepo“, odkládání checklistů, vypínání kontrol. | S | V |
| T3 | **Útok na AI pipeline:** prompt injection z veřejných issue, PR a komentářů čtených agenty s právem zápisu; účet bota a klíč revize jako cíl. | S | V |
| T4 | **Únik interních údajů** při zveřejnění projektových artefaktů. | S | V |
| T5 | **Jeden poskytovatel modelu a platforma:** změna ceny, dostupnosti, modelu nebo rulesetů rozbije mechanismy nebo rozpočet. | S | S |
| T6 | **Chybné použití bez kontextu:** převzetí celé metodiky najednou bez minimálního režimu zahltí nový projekt. | S | S |
| T7 | **Tempo modelu předbíhá ověřování:** tlak vydávat rychleji, než stíhají brány a revize. | S | S |
| T8 | **Právní nejistota** autorství a licence textu a kódu generovaného AI; podmínky poskytovatele. | N | S |

### Vyhodnocení (TOWS) a co z toho plyne
| Strategie | Opatření | Kde v metodice |
|---|---|---|
| **SO** | Zveřejnit i s vlastním adopčním záznamem jako vzorem, otevřeně včetně toho, že většina mechanismů je zatím „ručně“; nezávislou kontrolu doplnit druhým modelem, jakmile měření ukáže přínos. | 14.1, 6.4, 6.5 |
| **WO** | Každé pravidlo s „Vynucení“ dostane check nebo metriku v CI; lehký profil pro nové projekty. | 14.1, 15, 5.6 |
| **ST** | Nevratné kroky, `security` a nevypnutelné jádro zůstávají u vlastníka i při tlaku na tempo; veřejný obsah jen jako data, ne pokyny. | 1, 2, 6.4, 8, 14.1 |
| **WT** | Hlídat zátěž vlastníka (rozhodování jen o ADR, merge a měsíčním výběru, rozpočet kol, měření času revize); kontrola před zveřejněním bez interních údajů. | 5.6, 5.3, 6.4, 12 |

**Závěr:** metodika je nejsilnější v řízení rozhodnutí a nezávislé kontrole (S1, S2): tam má doložené výsledky. Nejslabší je v převodu textu do mechanismů, v dodržení vlastních priorit a v zátěži jednoho vlastníka (W1, W2, W4). Verze 1.4 na to odpovídá jen procesně a sama zátěž vlastníka zvyšuje. Největší nejistotou je, zda adopční záznam a rozpočet kol skutečně sníží W1 a W2, a zda výsledky platí mimo jeden projekt a jednu rodinu modelů (W3, W7). Doporučené použití: začít minimálním režimem, zavádět po kapitolách s adopčním záznamem a sledovat metriky kap. 15.
