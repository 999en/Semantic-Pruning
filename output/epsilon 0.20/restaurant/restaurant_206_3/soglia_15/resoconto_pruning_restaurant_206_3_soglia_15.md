# Potatura semantica delle RFD — restaurant_206_3, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_206_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1316 |
| RFD rimosse | 645 |
| Riduzione | 32.9% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1316 |
| Cluster con più di una RFD | 349 |
| Cluster da una sola RFD | 967 |
| RFD con donor set vuoto (non fuse) | 87 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.22x |

## Lettura del risultato

La riduzione è 32.9% (645 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 349 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 2 regole; rappresentante scelta: #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1055 | `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | 4 | 32 | 0.0000 | 0.0000 | **rappresentante** |
| 1091 | `phone <- (addr<=9, city<=11, class<=9, name<=11, type<=9) [RHS<=9]` | 5 | 31 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1091 ha 5 attributi LHS contro 4 di #1055, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=8. Cluster di 6 regole; rappresentante scelta: #1188 `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1188 | `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]` | 4 | 9 | 0.2111 | 0.0000 | **rappresentante** |
| 1190 | `phone <- (addr<=11, city<=10, class<=2, type<=5) [RHS<=8]` | 4 | 9 | 0.2111 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 1204 | `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | 4 | 10 | 0.6000 | 0.1000 | sbilanciata (somma distanze 0.6000 contro 0.2111) |
| 1227 | `phone <- (addr<=12, class<=2, name<=15, type<=4) [RHS<=8]` | 4 | 8 | 0.6444 | 0.1111 | sbilanciata (somma distanze 0.6444 contro 0.2111) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1188 ha la somma di distanze minima (0.2111). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1227 (0.6444). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 13 | #72 `city <- (addr<=13, class<=15, name<=15, type<=3) [RHS<=13]` | #75 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #102 `city <- (addr<=15, class<=9, type<=3) [RHS<=13]` | #132 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #104 `city <- (addr<=9, class<=15) [RHS<=13]` | #137 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #113 `city <- (class<=14, name<=8, phone<=6) [RHS<=13]` | #157 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #127 `city <- (addr<=14, class<=15, phone<=7, type<=3) [RHS<=13]` | #128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #158 `city <- (class<=14, name<=7, phone<=8, type<=7) [RHS<=13]` | #159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #163 `city <- (class<=7, name<=9, phone<=8, type<=9) [RHS<=13]` | #164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #168 `city <- (addr<=14, name<=15, phone<=4) [RHS<=12]` | #252 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #175 `city <- (addr<=15, class<=6, name<=6, type<=7) [RHS<=12]` | #176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #179 `city <- (addr<=15, class<=7, name<=9, type<=4) [RHS<=12]` | #293 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #299 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #186 `city <- (addr<=9, class<=2, name<=14, phone<=7) [RHS<=12]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #188 `city <- (addr<=15, class<=2, name<=15, phone<=6) [RHS<=12]` | #197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #224 `city <- (addr<=7, class<=1) [RHS<=12]` | #220 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #225 `city <- (addr<=5, class<=15) [RHS<=12]` | #226, #307 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #242 `city <- (addr<=11, name<=13, phone<=6, type<=4) [RHS<=12]` | #244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #243 `city <- (addr<=14, name<=15, phone<=5, type<=4) [RHS<=12]` | #251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #253 `city <- (addr<=15, name<=14, phone<=5, type<=3) [RHS<=12]` | #269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #262 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #278 `city <- (addr<=15, class<=13, phone<=6, type<=4) [RHS<=12]` | #281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #289 `city <- (addr<=15, class<=13, name<=7, phone<=7, type<=9) [RHS<=12]` | #290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #315 `city <- (addr<=10, phone<=6, type<=3) [RHS<=12]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #441 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #343 `city <- (addr<=11, class<=15, name<=5, type<=9) [RHS<=11]` | #426 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #344 `city <- (addr<=12, class<=15, name<=6, type<=6) [RHS<=11]` | #423 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #346 `city <- (addr<=15, class<=7, name<=5, type<=9) [RHS<=11]` | #425 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #348 `city <- (addr<=15, class<=7, name<=6, type<=6) [RHS<=11]` | #442 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #351 `city <- (addr<=14, class<=7, name<=10, type<=4) [RHS<=11]` | #353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #352 `city <- (addr<=15, class<=8, name<=10, type<=2) [RHS<=11]` | #373, #375 | sbilanciata × 2 |
| RHS=city, soglia 11 | #372 `city <- (addr<=15, class<=15, name<=8, type<=1) [RHS<=11]` | #354, #460 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #355 `city <- (addr<=14, class<=14, name<=10, type<=1) [RHS<=11]` | #437 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #359 `city <- (addr<=15, class<=6, name<=7, type<=5) [RHS<=11]` | #451 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #360, #477 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #361 `city <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=11]` | #364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #362 `city <- (addr<=5, class<=15, name<=12, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #369 `city <- (addr<=8, class<=2, name<=9, type<=9) [RHS<=11]` | #371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #374 `city <- (addr<=12, class<=14, name<=10, type<=3) [RHS<=11]` | #461 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #402 `city <- (name<=1, type<=9) [RHS<=11]` | #376, #383 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #384 `city <- (name<=2, phone<=8, type<=8) [RHS<=11]` | #385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #473 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #393 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #394 `city <- (addr<=12, class<=14, phone<=6, type<=3) [RHS<=11]` | #398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #480 `city <- (addr<=6, class<=10, type<=9) [RHS<=11]` | #397 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #408 `city <- (addr<=15, class<=15, name<=10, phone<=5, type<=9) [RHS<=11]` | #411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #410 `city <- (addr<=15, class<=15, name<=12, phone<=4, type<=9) [RHS<=11]` | #413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #417 `city <- (addr<=13, class<=11, name<=8, phone<=6, type<=9) [RHS<=11]` | #419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #424 `city <- (addr<=12, class<=11, name<=6, phone<=9, type<=9) [RHS<=11]` | #440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #435 `city <- (addr<=14, class<=7, name<=13, phone<=6, type<=4) [RHS<=11]` | #436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #438 `city <- (addr<=12, class<=15, name<=15, phone<=6, type<=3) [RHS<=11]` | #456, #459 | sbilanciata × 2 |
| RHS=city, soglia 11 | #445 `city <- (addr<=15, class<=6, name<=10, phone<=6, type<=6) [RHS<=11]` | #454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #448 `city <- (addr<=15, class<=4, name<=12, phone<=5, type<=9) [RHS<=11]` | #450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #465 `city <- (class<=13, name<=5, type<=5) [RHS<=11]` | #463, #547 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #464 `city <- (class<=15, name<=4, type<=9) [RHS<=11]` | #559 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #470 `city <- (class<=3, name<=6, type<=7) [RHS<=11]` | #471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #482 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #491 `city <- (addr<=13, name<=2, type<=9) [RHS<=11]` | #499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #492 `city <- (addr<=15, name<=2, type<=8) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #495 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #512 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #496 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #497, #528 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #505 `city <- (addr<=15, name<=7, phone<=4, type<=9) [RHS<=11]` | #508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #509 `city <- (addr<=13, name<=3, phone<=6, type<=9) [RHS<=11]` | #516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #511 `city <- (addr<=4, name<=7, phone<=9, type<=8) [RHS<=11]` | #521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #514 `city <- (addr<=12, name<=6, phone<=5, type<=5) [RHS<=11]` | #518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #519 `city <- (addr<=15, name<=13, phone<=4, type<=2) [RHS<=11]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #527 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #543 `city <- (class<=15, name<=9, phone<=5, type<=8) [RHS<=11]` | #555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #552 `city <- (class<=7, name<=6, phone<=8, type<=6) [RHS<=11]` | #554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #621 `city <- (addr<=13, name<=2, type<=6) [RHS<=10]` | #560, #563, #569, #576, #578, #598, #622, #628, #634 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 10 | #564 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #566, #594, #597 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #565 `city <- (addr<=7, class<=15, name<=10, type<=5) [RHS<=10]` | #602 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #567 `city <- (addr<=7, class<=15, name<=9, type<=6) [RHS<=10]` | #603 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #625 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #568 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #608 `city <- (addr<=6, class<=13, type<=5) [RHS<=10]` | #570, #611 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #571 `city <- (addr<=10, class<=15, name<=6, type<=6) [RHS<=10]` | #573, #600 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 10 | #572 `city <- (addr<=9, class<=15, name<=7, type<=6) [RHS<=10]` | #601 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #612 `city <- (addr<=12, class<=0, type<=6) [RHS<=10]` | #574, #617 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #579 `city <- (name<=2, phone<=6, type<=6) [RHS<=10]` | #604, #606 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 10 | #584 `city <- (name<=6, phone<=4, type<=6) [RHS<=10]` | #636 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #586 `city <- (addr<=10, class<=2, phone<=6, type<=6) [RHS<=10]` | #591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #627 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #647, #648 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #635 `city <- (addr<=8, name<=7, phone<=5, type<=6) [RHS<=10]` | #646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #651 `city <- (addr<=8, name<=4, phone<=6, type<=6) [RHS<=10]` | #652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #653 `city <- (class<=1, name<=6, phone<=7, type<=6) [RHS<=10]` | #657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #660 `city <- (addr<=9, class<=3, name<=12, type<=4) [RHS<=9]` | #666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #678 `city <- (addr<=14, name<=1, type<=6) [RHS<=9]` | #661 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #672 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #663, #688 | condizione ridondante × 2 |
| RHS=city, soglia 9 | #682 `city <- (addr<=3, name<=13, phone<=6, type<=5) [RHS<=9]` | #685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #695 `city <- (addr<=14, class<=1, name<=6, type<=5) [RHS<=5]` | #711, #764, #812 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #696 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #751, #754 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #721 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #697, #700, #701, #702, #706, #707, #710, #719, #720, #722, #748, #750, #763, #766, #768, #769, #770, #771, #786, #787, #791, #804, #805, #811 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=city, soglia 5 | #698 `city <- (addr<=14, class<=1, name<=13, type<=1) [RHS<=5]` | #767 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #699 `city <- (addr<=9, class<=15, name<=8, type<=4) [RHS<=5]` | #752 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #781 `city <- (addr<=7, class<=6, type<=4) [RHS<=5]` | #704, #715, #739, #755, #782 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #708, #779 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #709 `city <- (addr<=10, class<=2, name<=13, type<=2) [RHS<=5]` | #717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #775 `city <- (addr<=6, class<=14, type<=3) [RHS<=5]` | #713, #784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #723 `city <- (name<=6, phone<=4, type<=5) [RHS<=5]` | #810 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #724 `city <- (name<=4, phone<=5, type<=4) [RHS<=5]` | #795 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #726 `city <- (name<=13, phone<=2, type<=5) [RHS<=5]` | #785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #728 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #732 `city <- (addr<=12, class<=13, phone<=5, type<=4) [RHS<=5]` | #736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #733 `city <- (addr<=10, class<=4, phone<=5, type<=5) [RHS<=5]` | #742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #734 `city <- (addr<=10, class<=2, phone<=6, type<=5) [RHS<=5]` | #735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #780 `city <- (addr<=12, class<=1, type<=2) [RHS<=5]` | #741 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #749 `city <- (addr<=13, class<=13, name<=6, phone<=5, type<=5) [RHS<=5]` | #765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #758 `city <- (addr<=15, class<=10, name<=13, phone<=5, type<=1) [RHS<=5]` | #759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #761 `city <- (addr<=15, class<=15, name<=13, phone<=4, type<=1) [RHS<=5]` | #762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #772 `city <- (class<=0, name<=13, type<=5) [RHS<=5]` | #776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #774 `city <- (addr<=3, class<=15, type<=5) [RHS<=5]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #799 `city <- (addr<=13, name<=4, phone<=5, type<=5) [RHS<=5]` | #808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #807 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #800, #809 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #842 `phone <- (name<=14, type<=1) [RHS<=11]` | #829 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #866 `phone <- (addr<=15, city<=8, name<=6, type<=6) [RHS<=11]` | #872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #879 `phone <- (addr<=13, class<=12, name<=14, type<=6) [RHS<=10]` | #881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #890 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #893 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #898 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #896, #905 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #897 `phone <- (addr<=13, city<=5, name<=6) [RHS<=10]` | #903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #930 `phone <- (addr<=12, name<=2) [RHS<=10]` | #900 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #904 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #914 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #918 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #1011 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #971 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #972, #973 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #937 `phone <- (addr<=14, class<=11, type<=6) [RHS<=10]` | #938 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #949 `phone <- (addr<=14, class<=12, name<=9) [RHS<=10]` | #950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #958 `phone <- (addr<=14, name<=3, type<=6) [RHS<=10]` | #965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #978 `phone <- (addr<=13, city<=11, name<=5, type<=5) [RHS<=10]` | #980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #985 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #988 `phone <- (addr<=9, city<=5, name<=15, type<=6) [RHS<=10]` | #990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #993 `phone <- (addr<=15, city<=5, name<=9, type<=4) [RHS<=10]` | #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #997 `phone <- (addr<=14, city<=5, name<=7, type<=7) [RHS<=10]` | #1008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #1007 `phone <- (addr<=13, city<=6, name<=8, type<=2) [RHS<=10]` | #1014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1048 `phone <- (addr<=15, class<=2, name<=13, type<=6) [RHS<=9]` | #1017, #1093 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1124 `phone <- (addr<=13, class<=1, type<=8) [RHS<=9]` | #1018 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1019 `phone <- (addr<=13, city<=9, class<=3, type<=6) [RHS<=9]` | #1101 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1132 `phone <- (addr<=13, class<=2, type<=4) [RHS<=9]` | #1020, #1023, #1094 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1126 `phone <- (addr<=12, class<=3, type<=4) [RHS<=9]` | #1022, #1047, #1052 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1024 `phone <- (addr<=15, city<=10, class<=1, type<=6) [RHS<=9]` | #1054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1025 `phone <- (addr<=8, city<=9, class<=8, type<=8) [RHS<=9]` | #1095 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1134 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #1028 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1131 `phone <- (addr<=15, class<=3, type<=2) [RHS<=9]` | #1029, #1139 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1037 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #1030 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1031 `phone <- (addr<=12, city<=7, class<=3, type<=8) [RHS<=9]` | #1099 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1040 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #1090 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1041 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #1046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1064, #1071, #1102 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1130 `phone <- (addr<=9, class<=11, type<=4) [RHS<=9]` | #1049, #1051 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1128 `phone <- (addr<=8, class<=13, type<=4) [RHS<=9]` | #1050 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1127 `phone <- (addr<=12, class<=2, type<=8) [RHS<=9]` | #1053 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #1091 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1057 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #1058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1135 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #1059, #1061 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1060 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1137 `phone <- (addr<=9, class<=5, type<=8) [RHS<=9]` | #1062 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1067 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #1066, #1096 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1105 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1070 `phone <- (addr<=9, class<=9, name<=13, type<=6) [RHS<=9]` | #1092 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1074 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #1076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1080 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #1182 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1081 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1084 `phone <- (addr<=7, city<=9, name<=5) [RHS<=9]` | #1085, #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1141 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1147 `phone <- (addr<=14, class<=2, name<=8) [RHS<=9]` | #1107 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1153 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #1108 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1111 `phone <- (addr<=14, city<=9, class<=2, name<=9) [RHS<=9]` | #1112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1145 `phone <- (addr<=13, class<=1, name<=11) [RHS<=9]` | #1113 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1122 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1159 `phone <- (addr<=12, name<=3, type<=4) [RHS<=9]` | #1160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1161 `phone <- (class<=15, name<=3) [RHS<=9]` | #1162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1164 `phone <- (addr<=14, city<=4, name<=4, type<=12) [RHS<=9]` | #1171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1170 `phone <- (addr<=12, city<=9, name<=4, type<=5) [RHS<=9]` | #1177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1173 `phone <- (addr<=12, city<=9, name<=3, type<=6) [RHS<=9]` | #1174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1176 `phone <- (addr<=13, city<=7, name<=4, type<=9) [RHS<=9]` | #1179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1185 `phone <- (addr<=9, city<=4, class<=5, type<=5) [RHS<=8]` | #1219, #1244 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1186 `phone <- (addr<=11, city<=4, class<=3, type<=6) [RHS<=8]` | #1298, #1311 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1362 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #1187, #1361 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1188 `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]` | #1190, #1199, #1204, #1227, #1328 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1366 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #1189, #1194, #1202, #1205, #1241, #1367 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1368 `phone <- (addr<=12, class<=2, type<=3) [RHS<=8]` | #1191, #1230, #1369 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1192 `phone <- (addr<=13, city<=4, class<=1, type<=8) [RHS<=8]` | #1283, #1284, #1289, #1290 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1364 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #1195, #1371 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1365 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #1196, #1201, #1229, #1239 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1225 `phone <- (addr<=12, class<=3, name<=9, type<=4) [RHS<=8]` | #1206, #1247, #1334 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1208 `phone <- (addr<=7, class<=15, name<=14, type<=5) [RHS<=8]` | #1292, #1332 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1209 `phone <- (addr<=9, class<=13, name<=14, type<=3) [RHS<=8]` | #1245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1211 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #1213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1216 `phone <- (addr<=14, class<=1, name<=9, type<=6) [RHS<=8]` | #1423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1217 `phone <- (addr<=9, class<=13, name<=7, type<=9) [RHS<=8]` | #1233, #1313, #1325 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1218 `phone <- (addr<=7, class<=6, name<=14, type<=9) [RHS<=8]` | #1238, #1321 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1220 `phone <- (addr<=13, class<=2, name<=7, type<=10) [RHS<=8]` | #1287, #1302 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1222 `phone <- (addr<=13, class<=1, name<=9, type<=7) [RHS<=8]` | #1306 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1224 `phone <- (addr<=14, class<=2, name<=8, type<=6) [RHS<=8]` | #1299, #1327 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1231 `phone <- (addr<=14, class<=2, name<=6, type<=10) [RHS<=8]` | #1248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1232 `phone <- (addr<=9, class<=15, name<=6, type<=9) [RHS<=8]` | #1312 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1235 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #1314 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | #1240, #1315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1242 `phone <- (addr<=13, class<=3, name<=7, type<=9) [RHS<=8]` | #1320 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1249 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #1256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1374 `phone <- (city<=7, name<=1) [RHS<=8]` | #1252, #1253, #1372 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1254 `phone <- (city<=9, name<=1, type<=9) [RHS<=8]` | #1395, #1410, #1415 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1257 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #1261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1268 `phone <- (addr<=11, city<=8, name<=3) [RHS<=8]` | #1264, #1267 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1265, #1266, #1269, #1272 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1409 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1333 `phone <- (addr<=13, city<=6, class<=1, name<=11, type<=10) [RHS<=8]` | #1274, #1338 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1309 `phone <- (addr<=12, city<=8, class<=3, name<=10, type<=7) [RHS<=8]` | #1275, #1304 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1276 `phone <- (addr<=10, city<=11, class<=2, name<=11, type<=10) [RHS<=8]` | #1324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1326 `phone <- (addr<=9, city<=9, class<=13, name<=14, type<=5) [RHS<=8]` | #1278, #1294, #1301 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #1279 `phone <- (addr<=7, city<=12, class<=8, name<=14, type<=6) [RHS<=8]` | #1318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1280 `phone <- (addr<=10, city<=12, class<=2, name<=14, type<=8) [RHS<=8]` | #1297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1281 `phone <- (addr<=11, city<=12, class<=1, name<=14, type<=7) [RHS<=8]` | #1285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1282 `phone <- (addr<=9, city<=12, class<=11, name<=12, type<=5) [RHS<=8]` | #1329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1288 `phone <- (addr<=10, city<=8, class<=3, name<=14, type<=8) [RHS<=8]` | #1323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1291 `phone <- (addr<=9, city<=9, class<=15, name<=12, type<=5) [RHS<=8]` | #1331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1293 `phone <- (addr<=9, city<=8, class<=15, name<=13, type<=5) [RHS<=8]` | #1295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1337 `phone <- (addr<=12, city<=7, class<=2, name<=12, type<=8) [RHS<=8]` | #1296, #1305 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1303 `phone <- (addr<=11, city<=4, class<=3, name<=12, type<=9) [RHS<=8]` | #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1316 `phone <- (addr<=8, city<=9, class<=8, name<=14, type<=8) [RHS<=8]` | #1319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1322 `phone <- (addr<=11, city<=7, class<=3, name<=11, type<=10) [RHS<=8]` | #1336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1339 `phone <- (addr<=15, city<=7, class<=2, name<=6) [RHS<=8]` | #1342, #1348 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1341 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #1347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1385 `phone <- (addr<=5, class<=14, name<=12) [RHS<=8]` | #1349 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1376 `phone <- (addr<=14, class<=3, name<=5) [RHS<=8]` | #1351 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1352 `phone <- (addr<=7, city<=4, class<=15, name<=14) [RHS<=8]` | #1353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1377 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #1354, #1390 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1375 `phone <- (addr<=4, class<=2) [RHS<=8]` | #1363 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1370 `phone <- (addr<=2, class<=15, type<=13) [RHS<=8]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1379 `phone <- (addr<=9, class<=15, name<=4) [RHS<=8]` | #1380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1381 `phone <- (addr<=14, class<=12, name<=3) [RHS<=8]` | #1382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1386 `phone <- (addr<=5, class<=7, name<=14) [RHS<=8]` | #1388, #1389 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1393 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #1404 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1394 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #1406 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1397 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #1412, #1413, #1414 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1398 `phone <- (addr<=7, name<=3, type<=9) [RHS<=8]` | #1400, #1408 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1399 `phone <- (addr<=15, city<=7, name<=4, type<=2) [RHS<=8]` | #1403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1416 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #1417, #1419, #1420 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #1421 `phone <- (city<=6, class<=15, name<=4, type<=10) [RHS<=8]` | #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1425 `phone <- (city<=4, class<=2, name<=6, type<=7) [RHS<=7]` | #1448, #1457, #1462, #1475, #1495, #1540 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1483 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #1426, #1427, #1433, #1434, #1435 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #1428 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #1429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1436 `phone <- (city<=7, class<=3, name<=5, type<=5) [RHS<=7]` | #1437, #1438 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1557 `phone <- (addr<=2, class<=15, type<=10) [RHS<=7]` | #1441, #1561, #1572 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1443 `phone <- (addr<=6, class<=3, name<=14, type<=5) [RHS<=7]` | #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1444 `phone <- (addr<=10, class<=2, name<=14, type<=4) [RHS<=7]` | #1493, #1537 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1447 `phone <- (addr<=11, class<=1, name<=14, type<=4) [RHS<=7]` | #1445, #1455, #1460, #1494, #1524, #1533 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1446 `phone <- (addr<=14, class<=2, name<=7, type<=5) [RHS<=7]` | #1449, #1450, #1454, #1496, #1497, #1498, #1499, #1502, #1504, #1514, #1515, #1536 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #1451 `phone <- (addr<=13, class<=1, name<=9, type<=4) [RHS<=7]` | #1452, #1469, #1500, #1501, #1522, #1535, #1539 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1453 `phone <- (addr<=13, class<=1, name<=10, type<=3) [RHS<=7]` | #1523 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1458 `phone <- (addr<=4, class<=8, name<=14, type<=5) [RHS<=7]` | #1505, #1521 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1463 `phone <- (addr<=8, class<=15, name<=8, type<=2) [RHS<=7]` | #1465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1464 `phone <- (addr<=8, class<=14, name<=6, type<=5) [RHS<=7]` | #1476, #1520 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1466 `phone <- (addr<=4, class<=15, name<=14, type<=4) [RHS<=7]` | #1468, #1516 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1467 `phone <- (addr<=7, class<=12, name<=13, type<=1) [RHS<=7]` | #1519, #1530, #1531 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1470 `phone <- (addr<=14, class<=1, name<=9, type<=2) [RHS<=7]` | #1538 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1474 `phone <- (addr<=8, class<=4, name<=13, type<=3) [RHS<=7]` | #1473, #1532 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1558 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #1477, #1480, #1559, #1560, #1562, #1563, #1580 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1564 `phone <- (city<=6, name<=1) [RHS<=7]` | #1484, #1566 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1578 `phone <- (class<=15, name<=2) [RHS<=7]` | #1485, #1487 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1486 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #1551 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1488 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #1489, #1542, #1543, #1569 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1490 `phone <- (addr<=3, city<=4, name<=5) [RHS<=7]` | #1491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1503 `phone <- (addr<=7, city<=4, class<=3, name<=14, type<=6) [RHS<=7]` | #1512, #1513, #1534 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1506 `phone <- (addr<=9, city<=4, class<=9, name<=13, type<=2) [RHS<=7]` | #1507, #1517 | sbilanciata × 2 |
| RHS=phone, soglia 7 | #1509 `phone <- (addr<=9, city<=4, class<=15, name<=9, type<=2) [RHS<=7]` | #1510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1541 `phone <- (addr<=15, city<=4, class<=1, name<=6) [RHS<=7]` | #1549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1544 `phone <- (addr<=15, city<=4, class<=15, name<=4) [RHS<=7]` | #1548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1546 `phone <- (addr<=3, city<=4, class<=6, name<=14) [RHS<=7]` | #1545, #1552 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1554 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1574, #1583 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1555 `phone <- (addr<=5, name<=3) [RHS<=7]` | #1570 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1567 `phone <- (addr<=2, class<=2) [RHS<=7]` | #1568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1632 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1584, #1585, #1629, #1633, #1634 | condizione ridondante × 5 |
| RHS=phone, soglia 6 | #1630 `phone <- (addr<=2, class<=15, type<=2) [RHS<=6]` | #1586, #1589, #1597, #1598, #1599, #1619, #1623, #1625, #1636 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1591 `phone <- (addr<=9, class<=3, name<=5, type<=4) [RHS<=6]` | #1596, #1600, #1602, #1616, #1618, #1620 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1604 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #1638 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1605 `phone <- (addr<=13, city<=7, name<=2) [RHS<=6]` | #1606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1609 `phone <- (addr<=8, city<=4, class<=1, name<=7, type<=4) [RHS<=6]` | #1621, #1622 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #1626 `phone <- (addr<=2, city<=4, class<=10, name<=7) [RHS<=6]` | #1613, #1627 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1628 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1635 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1684 `phone <- (addr<=1, class<=15, type<=6) [RHS<=5]` | #1639, #1685 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1689 `phone <- (addr<=1, class<=11, name<=11) [RHS<=5]` | #1642 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1680 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1644 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1648 `phone <- (addr<=4, class<=5, name<=6, type<=4) [RHS<=5]` | #1649, #1650, #1666 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 5 | #1683 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1665 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1692 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #1667 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1670 `phone <- (city<=4, class<=15, name<=2) [RHS<=5]` | #1671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1688 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1686 `phone <- (addr<=0, class<=11, type<=10) [RHS<=5]` | #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1696 `phone <- (city<=8, class<=5, name<=3, type<=1) [RHS<=5]` | #1697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1717 `phone <- (addr<=1, class<=1, name<=15) [RHS<=4]` | #1699, #1703, #1704 | condizione ridondante × 3 |
| RHS=phone, soglia 4 | #1709 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1700, #1718, #1722, #1723 | condizione ridondante × 4 |
| RHS=phone, soglia 4 | #1715 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1702, #1719 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1710 `phone <- (addr<=13, name<=1) [RHS<=4]` | #1706, #1711, #1720, #1721 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 4 | #1714 `phone <- (city<=4, name<=0) [RHS<=4]` | #1707 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1708 `phone <- (class<=0, type<=10) [RHS<=4]` | #1712 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1724 `phone <- (addr<=0, city<=5, class<=5) [RHS<=4]` | #1726 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1748 `phone <- (class<=15, name<=2, type<=5) [RHS<=2]` | #1729 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1751 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #1730 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1754 `phone <- (addr<=0, class<=1, type<=9) [RHS<=2]` | #1731, #1732, #1733, #1734, #1737 | condizione ridondante × 5 |
| RHS=phone, soglia 2 | #1755 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #1736 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1750 `phone <- (addr<=1, class<=10, type<=5) [RHS<=2]` | #1738, #1753 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1756 `phone <- (addr<=13, name<=1, type<=9) [RHS<=2]` | #1741 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1742 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1761, #1762 | condizione ridondante × 2 |
| RHS=phone, soglia 2 | #1746 `phone <- (class<=0, type<=9) [RHS<=2]` | #1747 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1758 `phone <- (addr<=13, name<=2, type<=6) [RHS<=2]` | #1760 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1763 `phone <- (addr<=1, city<=4, class<=10, type<=5) [RHS<=1]` | #1764, #1767, #1770, #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=phone, soglia 1 | #1765 `phone <- (addr<=0, city<=4, class<=1, type<=9) [RHS<=1]` | #1766, #1771, #1772, #1773, #1774, #1776 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1785 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1791 `type <- (addr<=1, city<=4, class<=1) [RHS<=14]` | #1792, #1793, #1806, #1807, #1808, #1809, #1810, #1811 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1830 `type <- (city<=4, class<=15, name<=5, phone<=4) [RHS<=14]` | #1794 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1815 `type <- (addr<=7, city<=4, class<=15, name<=5) [RHS<=14]` | #1795, #1816, #1817 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=type, soglia 14 | #1804 `type <- (city<=4, class<=1, name<=4) [RHS<=14]` | #1797, #1814, #1823, #1825, #1826, #1835, #1836 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1798 `type <- (addr<=10, city<=4, class<=15, name<=9, phone<=3) [RHS<=14]` | #1799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1838 `type <- (city<=4, class<=1, name<=11, phone<=3) [RHS<=14]` | #1802 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1805 `type <- (city<=4, class<=0, name<=11) [RHS<=14]` | #1827 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1819 `type <- (addr<=7, city<=4, class<=2, name<=10) [RHS<=14]` | #1822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1833 `type <- (city<=4, class<=8, name<=9, phone<=3) [RHS<=14]` | #1837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1842 `type <- (addr<=10, city<=4, name<=5, phone<=4) [RHS<=14]` | #1843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1844 `type <- (addr<=7, city<=4, name<=5, phone<=5) [RHS<=14]` | #1845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 11 | #1853 `class <- (addr<=13, name<=12, phone<=2, type<=2) [RHS<=11]` | #1851 | condizione ridondante × 1 |
| RHS=class, soglia 6 | #1854 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1855 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1862 `class <- (addr<=15, name<=3, phone<=5, type<=7) [RHS<=2]` | #1860 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1863 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1865 `class <- (name<=15, phone<=1, type<=2) [RHS<=1]` | #1868, #1875, #1876 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1866 `class <- (name<=3, phone<=3, type<=10) [RHS<=1]` | #1884 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1874 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1867, #1880, #1881, #1882, #1883 | condizione ridondante × 5 |
| RHS=class, soglia 1 | #1877 `class <- (addr<=11, name<=12, phone<=2, type<=2) [RHS<=1]` | #1869 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1872 `class <- (addr<=15, city<=4, name<=2) [RHS<=1]` | #1878 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1911 `class <- (name<=0, phone<=6) [RHS<=0]` | #1885, #1887, #1912, #1913, #1914, #1915, #1926 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=class, soglia 0 | #1917 `class <- (addr<=13, name<=1) [RHS<=0]` | #1886, #1888, #1889, #1918, #1919 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1890 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1893, #1894, #1921 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=class, soglia 0 | #1891 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1897, #1920, #1923, #1924, #1925 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1892 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #1900, #1905, #1906, #1907, #1929, #1931, #1932, #1933, #1950, #1958 | condizione ridondante × 10 |
| RHS=class, soglia 0 | #1895 `class <- (name<=4, phone<=3, type<=3) [RHS<=0]` | #1922 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1934 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #1898, #1902, #1937, #1938, #1942, #1943 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1939 `class <- (addr<=6, name<=9, phone<=3, type<=3) [RHS<=0]` | #1899, #1944, #1945 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=class, soglia 0 | #1927 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1901, #1904, #1909, #1910, #1930, #1940, #1946, #1947, #1948, #1949, #1951, #1952, #1953, #1954, #1955, #1956, #1957, #1959, #1960 | condizione ridondante × 19 |
| RHS=class, soglia 0 | #1936 `class <- (addr<=15, name<=10, phone<=2, type<=5) [RHS<=0]` | #1903 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1935 `class <- (addr<=15, name<=3, phone<=5, type<=2) [RHS<=0]` | #1908 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1928 `class <- (addr<=13, name<=2, type<=6) [RHS<=0]` | #1916, #1941 | sbilanciata × 1; condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 821 | `phone <- (city<=15) [RHS<=12]` | 32322 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 23493 |

Copertura: Cov(A→B) = 64.39%, Cov(B→A) = 99.93%; il minimo è 64.39%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1316 regole riduce il termine quadratico di circa **2.2 volte** ((1961/1316)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 87 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_206_3/soglia_15/rfd_potate_restaurant_206_3_soglia_15.csv`
