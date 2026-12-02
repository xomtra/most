# Příklad: vyplněné instrukce projektu (kap. 17.1)

Ilustrační příklad, jak může vypadat šablona 17.1 vyplněná pro vymyšlený projekt. Není součástí textu metodiky a nemění žádné pravidlo; závazné znění je vždy v kap. 17.1 připnuté verze. Všechny názvy, adresy a hodnoty jsou smyšlené (doména `example.com`), převezměte jen strukturu.

Projekt „lumen“: open-source sběr a analýza dat domácí meteostanice, jeden vlastník, veřejná repa na GitHubu, cílový HW Raspberry Pi.

## Text k vložení do instrukcí projektu

```
Projekt: lumen (sběr a analýza dat domácí meteostanice). Repozitáře: github.com/example-org/lumen (produkt), github.com/example-org/website (web), github.com/xomtra/most (metodika, read only). Zdroj pravdy: soubory ve sdílené složce projektu hld/HLD.md a hld/plan.md, rejstřík ADR pamet/rozhodnuti.md, roadmapa pamet/roadmapa.md; metodika MOST ve verzi 1.5.0 (připnutá, tag v1.5.0 v github.com/xomtra/most, commit c229ff20474567e2972f32ebc528651154474ba4; číst z tagu, ne z main) platí celá; novější verze jen po analýze nesouladu a souhlasu vlastníka (14.2); odchylky jen podle adopčního záznamu schváleného vlastníkem (ADR 001). Nic trvalého nesmí existovat jen v chatu.
Pravidla:
- Komunikace česky, technicky a stručně.
- Nová rozhodnutí jako ADR (číslo z rejstříku, kontext, rozhodnutí, alternativy, důvod, důsledky, mění sekci HLD/Plánu). Po přijetí uprav HLD/Plán přímo. Bez přijatého ADR neměnit výchozí chování.
- Hierarchie obsahu: přijaté nezapracované ADR → HLD → Plán → roadmapa; věcnou změnu HLD a Plánu přináší jen přijaté ADR. Roadmapu měň jen operacemi podle 4.6 se zdrojem; nápady do registru námětů pamet/namety.md; po změně spusť kontrolu provázanosti.
- Souhlas je jen výslovná zpráva vlastníka; posudek AI oponenta nebo revizora je podklad, ne schválení.
- Nevratné kroky (nasazení, tag, mazání dat, zprávy ven) jen na přímý textový pokyn vlastníka ve vlákně. Tagy podepisuje a pushuje vlastník.
- Repozitáře jsou veřejné: nic interního (adresy, hostnamy, identity, reálná data, jména osob), jen placeholdery. Kontakty jen dev@example.com (vývoj) a support@example.com (podpora).
- Každý PR splní definici hotovo (17.3) a nese štítek; do Gate β ≥ 3 z 5 PR na ověření hodnoty (přesnost předpovědi a užitečnost upozornění); release train 1× týdně.
- Kód nereviduje relace, která ho psala; bezpečnostní PR a změny .github/ a skriptů CI reviduje i vlastník. Revize běží ze skriptu v base větvi.
- Changelog jen jako fragmenty v changelog.d/; test upgradu N-1 → N od prvního vydání.
- Commity z kontejneru bez přepisu identity a jen tehdy, když je identita kontejneru identitou bota lumen-bot; merge jen squash.
- Čísla migrací jen z registru rezervací pamet/rezervace.md, čísla ADR jen z rejstříku (rezervace, kap. 9); nápady mimo zadání do registru námětů, ne do kódu.
- Tvrzení o stavu repa, vydání nebo nasazení jen ověřená s odkazem, jinak „odhad, neověřeno“.
- Do GitHubu vlákna zapisují jen pod identitou agenta lumen-bot, commity a push přes konektor nebo API; přístupové údaje vlastníka nikdy v prostředí agenta.
- Potvrdit riziko z AI revize nebo ji vypnout pro PR smí jen vlastník.
- Čísla v dokumentech jen změřená, s commitem a během.
- Architekturu posuzovat z pohledu bezpečnosti, přenositelnosti a nároků na cílový HW (Raspberry Pi 4, 4 GB RAM).
```

## Co bylo doplněno proti šabloně

| Místo v šabloně | Doplněno | Poznámka |
|---|---|---|
| `<název>` | název a jednou větou účel | účel pomáhá vláknům odhadnout rozsah |
| `<seznam>` | plné adresy repozitářů a role každého | repo metodiky jako „read only“; přidejte ho i do repozitářů projektu, aby ho vlákna mohla číst |
| `<X.Y.Z>`, `v<X.Y.Z>` | `1.5.0`, tag `v1.5.0`, adresa repa a commit tagu | commit dělá připnutí jednoznačné; „číst z tagu, ne z main“ brání čtení novější verze (14.2) |
| adopční záznam | odkaz na ADR 001 | u nového projektu je adopce MOST zpravidla první ADR (14.1) |
| `<jazyk>` | česky | |
| obecné pojmy | konkrétní bot, kontakty, registry, „hodnota“ pro Gate β, cílový HW | jen tam, kde šablona mluví obecně; význam pravidel se nemění |

Cesty k souborům zdroje pravdy a věty o hierarchii, souhlasu a nevratných krocích se nemění, metodika se na ně odkazuje. Pravidla, která projekt přebírá jinak, se nemění v instrukcích, ale zapíší se do adopčního záznamu (14.1).
