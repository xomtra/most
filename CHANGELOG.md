# MOST – historie změn

Historie verzí metodiky MOST (do verze 1.4.0 PRCAT, ještě dříve „Metodika AI-assisted vývoje software“). Aktuální změny jsou v kap. 18 textu metodiky. Čísla v historii pocházejí z jednoho projektu, ze kterého metodika vznikla; nemají veřejný odkaz na běh nebo commit a slouží jen jako ilustrace důvodu změny. Odkazy na kapitoly se vztahují k dané verzi.

Od verze 1.5.0 se verze číslují MAJOR.MINOR.PATCH (kap. 14.1); verze 1.0–1.4 odpovídají 1.0.0–1.4.0.

## Verze 2.2.1 (2026-12-21)
PATCH: v tabulce 5.6 stojí značka `[P1]` ve dvou buňkách za tečkou věty, kterou pokrývá (4.7), CZ i EN; EN 7 sjednoceno s CZ (věta o merge testového PR před posledním commitem autora kódu samostatně za větou o commitu, který maže marker). Význam pravidel beze změny. Přijato vlastníkem 2026-12-21.

## Verze 2.2.0 (2026-12-21)
Viz kap. 18 textu verze 2.2. MINOR, úklidová revize podle 14.1: soulad s nevypnutelným jádrem (PR vláken otevírá účet bota; povinné schválení a revize změn CI vlastníkem bez varianty „bez bota“; vzdálený přístup na stroj vlastníka jen z ověřeného prostředí bez jeho přístupových údajů a podpisového klíče – 3.1, 3.2, 3.5, 6.1, 6.4, 16.1) a odstranění 12 redundantních opisů pravidel uvedených jinde (kap. 2, 4.2, 4.7, 9, 13.1, 14, 16.1). K odstranění neoznačena žádná jednotka pravidla. Velikost textu: CZ 27 046 slov (2.1.0: 27 026), EN 34 003 (2.1.0: 33 961). Přijato vlastníkem 2026-12-21.

## Verze 2.1.0 (2026-12-19)
Viz kap. 18 textu verze 2.1. MINOR: smyčka zlepšování (14.5, deník tření 17.15, spouštěče, filtr, kanály, převod podnětů mezi verzemi), řídicí kritérium změn, podmínky zveřejnění podnětu, kritérium pro zmírnění, odstranění a automatizaci, bilance a měkký rozpočet, úklidová revize a odstraňování pravidel (14.1). Repozitář: `SECURITY.md` (neveřejný kanál) a šablony issue (podnět, chyba textu); verzi nemění. Přijato vlastníkem 2026-12-19. Upozornění: 3.5 připouštěl vzdálený přístup agenta na stroj vlastníka i pro podpis, bez oddělení přístupových údajů a podpisového klíče vlastníka (rozpor s 3.1 Jedna identita agenta), opraveno v 2.2.0.

## Verze 2.0.0 (2026-12-17)
Viz kap. 18 textu verze 2.0.0. MAJOR: obecné jádro a profily P1–P5 podle vlastnosti produktu (nová 4.7, značky v textu, kontrola značek v CI repozitáře); zrušeno pravidlo „export a import dat jako funkce produktu“ (kap. 9); dále převzetí verdiktu AI revize, AI výstupy jako zásady a ADR projektu, kontroly proti aktuální base, povinné checky z efektivních pravidel, C u adopčního záznamu, kontrola dílčích návrhů, historická ADR a jádro při upgradu, jednotka pravidla, zadání oponenta. Repozitář: skript `scripts/check_profiles.py` s testy a workflow `profiles`.

## Verze 1.6.0 (2026-12-02)
Viz kap. 18 textu verze 1.6.0: hlášení „připraveno ke schválení“ vázané na head commit, stav checků v hlášení, merge okno, revize README u každé verze.

## README (2026-12-02, bez nové verze)
SWOT v README (CZ i EN) aktualizovaný ke stavu 2026-12-02 a řadě 1.5: nové počty z GitHub API, přehodnocené W1 a W8 podle mechanismů běžících v CI, nové S8 a W10, posun proti 2026-12-01. Text metodiky beze změny.

## Verze 1.5.2 (2026-12-02)
PATCH: proměnné ve tvaru `<…>` mimo bloky kódu dány do zpětných apostrofů; GitHub je dosud vykresloval jako HTML značky a skrýval (např. `<seznam>` a `<jazyk>` v 17.1). Text beze změny.

## Verze 1.5.1 (2026-12-02)
PATCH: ilustrační příklad vyplněné šablony instrukcí projektu v kap. 17.1, beze změny pravidel. Úroveň PATCH určil vlastník (14.1).

## Verze 1.5.0 (2026-12-02)
Viz kap. 18 textu verze 1.5.0.

## Verze 1.4.0 (2026-12-01)
Viz kap. 18 textu verze 1.4.0 (`archive/metodika-ai-assisted-vyvoje-v1.4.md`).

## Verze 1.3.0 (proti 1.2.0)
Pět poučení z prvního dne zavádění 1.2 (účet bota, přísnější ruleset, AI revize jako povinný check):
1. **Jedna identita agenta** (3.1, 6.3, 5.6, 16.1, 17.1). Důvod: PR otevíral účet bota přes konektor, ale git push z kontejneru šel pod přístupovými údaji vlastníka. Commity nebyly podepsané klíčem, který ruleset uznává, posledním pusherem byl vlastník (a nemohl proto PR schválit) a merge šel jen s dočasně vypnutým pravidlem.
2. **Zavedení nebo zpřísnění rulesetu je migrace** (3.2, 6.3, 16.1). Důvod: otevřené PR, které otevřel účet vlastníka, po zapnutí povinného schválení a Code Owners schválit nešly a musely se přeotevřít pod účtem bota.
3. **Potvrzené riziko** (6.4, 15, 17.3). Důvod: AI revize při každém běhu znovu hlásila vysoký nález na rozsah, který vlastník vědomě oddělil do samostatného rozhodnutí; jedinou cestou k merge bylo revizi vypnout.
4. **Vypnutí revize pro jeden PR**, globální přepínač jen pro výpadek s upozorněním a lhůtou (6.4, 15, 16.1). Důvod: globální přepínač kvůli jednomu PR vypnul revizi všem PR a vrácení záviselo na paměti vlastníka.
5. **Vzor nezávislého negativního testu s mutační kontrolou** (6.4, 7, 15, 16.2, nová 17.11). Důvod: jiná relace bez kontextu autora napsala z požadavku přes 350 testů a mutační kontrolou ověřila, že chytí 18 záměrně vložených chyb; našla 7 mezer (zapsaných jako xfail). AI revize těchto testů zároveň ukázala, že odmítnutí je třeba odlišit od pádu.

Doplněno po oponentuře doplňujících návrhů (2026-11-29, interní podklad a follow-up, verdikt „upravit“; vlastník: sloučit s 1.3), poučení z druhého dne zavádění:
6. **Změna výpočtu jen s evaluací** (6.1, 6.2, 7, 13.2, 15, 16.1, 17.3). Důvod: evaluaci a předregistraci vyžadovala jen jednotlivá ADR; změny výchozího okna a stropu dat analýz mohly projít s jednotkovými testy a nic nebránilo upravit prahy v PR, který je má splnit.
7. **Revidovatelný poslední push od bota** (6.3, 13.2, 16.1). Důvod: vlastník se mergnutím testů do větve PR stal posledním pusherem a nemohl schválit; „Update branch“ GitHub jako revidovatelný push nepočítá; pomohl až commit bota se skutečnou změnou.
8. **Limity zápisového kanálu agenta** (3.1, 16.1, 17.3). Důvod: konektor posílal soubor celý (soubory o velikosti 131 a 220 kB neprošly), rozbalil escape sekvence v testech a nenastavil práva souborů; vlákna pak potichu použila git push pod jinou identitou.
9. **Čísla migrací mezi paralelními PR** (9, 13.2, 16.1). Důvod: dva paralelní PR přidaly migraci se stejným číslem; řešilo se jen poznámkou ve vlákně.
10. **Ruleset nového repa podle jeho workflow** (3.2, 13.2, 16.1). Důvod: zkopírovaný ruleset vyžadoval v novém repu neexistující checky; povinné checky byly přidány s libovolným zdrojem.
11. **Životní cyklus nálezu z negativních testů a koordinované zveřejnění** (7, 8, 13.2, 16.1, 17.11). Důvod: pět sad nezávislých testů za den, kolem 40 striktních xfail; jeden vysoký nález by veřejný xfail prozradil před opravou a metodika to neřešila.
12. **Rozpočet kol AI revize** (6.4, 13.2, 15, 17.3). Důvod: PR prošel pěti koly revize, každé s novými drobnými body; vlastník četl všechna.

Redakčně: přidělování čísel ADR (4.2).

Po oponentuře celé 1.3 (2026-11-29, verdikt „upravit“, interní follow-up): potvrzené riziko zaniká novým push, horní mez potvrzení a vypnutí (víc než 5 za měsíc), výslovná podmínka jedné identity u potvrzeného rizika a přepínače pro jeden PR, globální přepínač nepůsobí na `security` a změny CI, check `evaluation` a lint xfail povinné nejpozději od Gate β, mutace pokrývají každou cestu fail-closed.

Stylistická korektura české i anglické verze (2026-11-29, jiná relace než autor změn; bez změny obsahu a rozsahu sdělení, bez redukce informací).

Nové antivzory: dvě identity agenta, ruleset bez migrace, revize přehlasuje vlastníka, globální vypínač, test, který nemůže selhat; změna výpočtu bez evaluace, poslední pusher vlastník, kolize čísel migrací, zkopírovaný ruleset, nekonečná revize, zveřejněná mezera.

## Verze 1.2.0 (proti 1.1.0)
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
- Nová kap. 14.1 **Změny samotné metodiky** (kdy navrhnout, jak, co ne): návrh oponenta převzatý téměř beze změny, doplněný o archivaci předchozí verze, zápis poučení do paměti místo změny za pochodu a (na pokyn vlastníka) povinné výstupy každé verze: soubor s verzí v názvu, česká i anglická verze, stylistická korektura obou.
- Stylistická korektura české i anglické verze (bez změny obsahu a rozsahu sdělení, bez redukce informací).
- Nepřijato: technická pojistka pro souhlas vlastníka (oponent: pravidlo stačí); předepsaný nástroj pro fragmenty changelogu. Antivzor „PR upraví vlastní kontrolu“ už v 1.2 byl.

## Verze 1.1.0 (proti 1.0.0, po oponentuře 2026-11-28)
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
