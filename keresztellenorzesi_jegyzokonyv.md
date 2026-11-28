# Keresztellenőrzési jegyzőkönyv

**Projekt:** Légvonal vagy közút? Valós TSP adatokkal
**Csapat:** Nágó Dániel (A – algoritmus-felelős és C – vizualizáció- és bemutató-felelős), Csizmadia László (B – adat- és validáció-felelős).

Két fős csapat vagyunk. A projektleírás ilyenkor a B és a C szerep összevonását javasolja; nálunk a munka úgy oszlott meg, hogy a vizualizációt és a bemutatót (C) Nágó Dániel vállalta az algoritmusok (A) mellett.

A projektleírás négy kötelező keresztellenőrzést ír elő. Két fős csapatként mindig a másik csapattag ellenőriz. Mivel az A és a C szerep egy kézben van, a C ábráit nem A, hanem B ellenőrzi:

| Kötelező ellenőrzés | Ki ellenőriz | Kit | Sor(ok) |
|---|---|---|---|
| Operátorok tulajdonság-alapú tesztje (érvényesség, a szülő változatlan, határesetek) | Csizmadia L. | Nágó D. | 9 |
| Fitnesz és adatok ellenőrzése kézzel számolt kis példán (B-t C ellenőrzi) | Nágó D. | Csizmadia L. | 5, 7, 8 |
| Ábrák: a naplózott számokból jönnek-e, helyesek-e a tengelyek és egységek | Csizmadia L. | Nágó D. | 10 |
| Teljes notebook futtatása másik gépen / fiókban („Run all”) | mindketten | egymás munkáját | 13, 14, 15 |

A további sorok a munka közben talált és javított hibákat rögzítik.

## Ellenőrzések

| # | Dátum | Ki | Mit ellenőrzött | Hogyan | Mit talált | Hogyan javítottuk |
|---|---|---|---|---|---|---|
| 1 | 2026-11-22 | Csizmadia L. | Közúti távolságmátrix (OSRM) | Automatikus ellenőrzés: hiányzó értékek, főátló, szimmetria, kerülőtényező | Nincs hiányzó adat, az átló 0. A mátrix aszimmetrikus: átlag 0,50%, max 4,59% eltérés d(i,j) és d(j,i) között. Kerülőtényező: 1,06–2,20 (medián 1,26). | Döntés: az aszimmetrikus mátrixot használjuk; a fitnesz irányfüggő, a körúthosszt mindig teljesen újraszámoljuk. |
| 2 | [kitöltendő] | Csizmadia L. | 4 ismert közúti távolság | Kézi összevetés a Google Mapsszel (Budapest–Debrecen, –Szeged, –Pécs, –Győr) | Legfeljebb 1,3% eltérés. | Nem kellett javítani. |
| 3 | 2026-11-22 | Csizmadia L. | Egzakt optimum (ILP) | Összevetés brute force-szal a 10 városos példányon, mindkét mátrixon | Egyezik (1064,94 km és 1309,23 km). Találat: a megoldó alapbeállításban 0,01%-os optimalitási réssel áll le, így az eredmény nem garantáltan pontos optimum. | `mip_rel_gap = 0` beállítás; az eredmények változatlanok maradtak. |
| 4 | 2026-11-22 | Csizmadia L. | Saját notebookrész | Restart and run all a saját Colab-fiókban | Hiba nélkül lefutott, az eredmények változatlanok. | Nem kellett javítani. |
| 5 | 2026-11-23 | Nágó D. | Csizmadia L. fitneszfüggvénye (`tour_length`) | A saját, kötegelt hosszszámítását (`tour_lengths`) 50 véletlen körúton összevetette a `tour_length` eredményével, mindkét mátrixon | Egyezik. | Nem kellett javítani. |
| 6 | 2026-11-23 | Nágó D. | Saját operátorok és algoritmusok (saját teszt) | Kézzel számolt OX-példa; 1000 véletlen esetben érvényes utód és változatlan szülő; a 2-opt nem ront és betartja a kiértékelési korlátot; a négy módszer ugyanazzal a seeddel ugyanazt adja | Minden teszt átment. | Nem kellett javítani. |
| 7 | 2026-11-23 | Nágó D. | A mentett futások és Csizmadia L. adatai | Az elemző notebook minden mentett körút hosszát újraszámolja a `road_km.csv` és a `cities.csv` alapján, és összeveti a mentett hosszal és réssel | Mind a 240 + 120 + 40 körút egyezik. | Nem kellett javítani. |
| 8 | [kitöltendő] | Nágó D. | Csizmadia L. fitneszfüggvénye | A 4 városos aszimmetrikus példa (6 körút) kézi átszámolása | [kitöltendő] | [kitöltendő] |
| 9 | [kitöltendő] | Csizmadia L. | Nágó D. operátorai (OX, inverzió) | Tulajdonság-alapú tesztek 200 véletlen esetre, n = 2…20: érvényes körút, a szülő változatlan, determinizmus, határesetek | [kitöltendő] | [kitöltendő] |
| 10 | [kitöltendő] | Csizmadia L. | Nágó D. ábrái (1–8.) | Az ábrák értékei egyeznek-e a táblázatokkal és a mentett eredményfájlokkal (`results/`); tengelyek, egységek | [kitöltendő] | [kitöltendő] |
| 11 | 2026-11-28 | Csizmadia L. | A jelentés számai | A jelentés minden számának összevetése a notebookok kimenetével | Minden szám egyezik. Találatok: (a) hiányzott az útvonal térképe; (b) a 3. ábra címe „egy nagyságrenddel gyorsabb”, valójában kb. 67-szer; (c) „a GA legrosszabb futása 5,7%” csak légvonalon igaz, közúton 2,3%. | (a) A térkép bekerült (elemzés: 8. ábra, jelentés: 1. ábra). (b), (c): [kitöltendő] |
| 12 | 2026-11-28 | Csizmadia L. | 8. ábra (térkép) | Vizuális ellenőrzés | A háttértérképen „API KEY REQUIRED” vízjel jelent meg, mert a CARTO-csempékhez API-kulcs kell. | Átállás az Esri World Gray Canvas háttérre, a forrásmegjelölés frissítve. |
| 13 | 2026-11-28 | Csizmadia L. | Nágó D. elemző notebookja | Futtatás a saját Colab-fiókban, a mentett eredményekkel | Lefutott; a betöltött körutak ellenőrzése átment. | Nem kellett javítani. |
| 14 | [kitöltendő] | Csizmadia L. | Teljes fő notebook | Restart and run all a saját fiókban, Nágó D. kiegészítései után | [kitöltendő] | [kitöltendő] |
| 15 | [kitöltendő] | Nágó D. | Mindkét notebook | Restart and run all a saját fiókban | [kitöltendő] | [kitöltendő] |
