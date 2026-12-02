# Potatura semantica delle RFD — restaurant_518_1, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_518_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1295 |
| RFD rimosse | 666 |
| Riduzione | 34.0% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1295 |
| Cluster con più di una RFD | 370 |
| Cluster da una sola RFD | 925 |
| RFD con donor set vuoto (non fuse) | 31 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.29x |

## Lettura del risultato

La riduzione è 34.0% (666 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 370 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 4 regole; rappresentante scelta: #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1055 | `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | 4 | 86 | 0.3114 | 0.0000 | **rappresentante** |
| 1058 | `phone <- (addr<=9, class<=8, name<=12, type<=8) [RHS<=9]` | 4 | 77 | 0.4386 | 0.1744 | sbilanciata (somma distanze 0.4386 contro 0.3114) |
| 1091 | `phone <- (addr<=9, city<=11, class<=9, name<=11, type<=9) [RHS<=9]` | 5 | 71 | 0.2778 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1091 ha 5 attributi LHS contro 4 di #1055, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 11 regole; rappresentante scelta: #1917 `class <- (addr<=13, name<=1) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1917 | `class <- (addr<=13, name<=1) [RHS<=0]` | 2 | 17 | 0.2843 | 0.0000 | **rappresentante** |
| 1918 | `class <- (addr<=9, name<=2) [RHS<=0]` | 2 | 17 | 0.2843 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 1919 | `class <- (addr<=3, name<=3) [RHS<=0]` | 2 | 16 | 1.0080 | 0.1176 | sbilanciata (somma distanze 1.0080 contro 0.2843) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1917 ha la somma di distanze minima (0.2843). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1919 (1.0080). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 15 | #21 `city <- (class<=3, name<=15, type<=10) [RHS<=15]` | #28 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #71 `city <- (addr<=15, class<=15, name<=15, type<=1) [RHS<=13]` | #134 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #72 `city <- (addr<=13, class<=15, name<=15, type<=3) [RHS<=13]` | #75 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #152 `city <- (addr<=10, name<=15, type<=1) [RHS<=13]` | #84 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #91 `city <- (class<=11, name<=9, type<=3) [RHS<=13]` | #160 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #102 `city <- (addr<=15, class<=9, type<=3) [RHS<=13]` | #132 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #112 `city <- (class<=14, name<=6, phone<=7) [RHS<=13]` | #156 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #127 `city <- (addr<=14, class<=15, phone<=7, type<=3) [RHS<=13]` | #128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #158 `city <- (class<=14, name<=7, phone<=8, type<=7) [RHS<=13]` | #159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #163 `city <- (class<=7, name<=9, phone<=8, type<=9) [RHS<=13]` | #164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #168 `city <- (addr<=14, name<=15, phone<=4) [RHS<=12]` | #252 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #175 `city <- (addr<=15, class<=6, name<=6, type<=7) [RHS<=12]` | #176, #287 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #179 `city <- (addr<=15, class<=7, name<=9, type<=4) [RHS<=12]` | #293 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #299 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #186 `city <- (addr<=9, class<=2, name<=14, phone<=7) [RHS<=12]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #188 `city <- (addr<=15, class<=2, name<=15, phone<=6) [RHS<=12]` | #197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #220 `city <- (addr<=8, class<=1, name<=15) [RHS<=12]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #218 `city <- (addr<=12, class<=15, name<=6) [RHS<=12]` | #190 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #193 `city <- (addr<=13, class<=12, name<=7, phone<=7) [RHS<=12]` | #290 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #198 `city <- (addr<=15, class<=2, name<=10, phone<=7) [RHS<=12]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #205 `city <- (addr<=13, class<=7, name<=8, phone<=7) [RHS<=12]` | #288 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #224 `city <- (addr<=7, class<=1) [RHS<=12]` | #306 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #233 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #241 `city <- (addr<=14, name<=9, phone<=5, type<=12) [RHS<=12]` | #246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #251 `city <- (addr<=14, name<=14, phone<=5, type<=4) [RHS<=12]` | #243, #250 | sbilanciata × 2 |
| RHS=city, soglia 12 | #244 `city <- (addr<=11, name<=14, phone<=6, type<=3) [RHS<=12]` | #268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #253 `city <- (addr<=15, name<=14, phone<=5, type<=3) [RHS<=12]` | #269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #331 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #256 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #257, #262 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #336 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #270 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #304 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #277 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #314 `city <- (addr<=8, class<=15, phone<=6) [RHS<=12]` | #279 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #291 `city <- (addr<=12, class<=15, name<=7, phone<=7, type<=9) [RHS<=12]` | #292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #339 `city <- (addr<=11, class<=15, name<=10, type<=3) [RHS<=11]` | #340, #374, #461 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #441 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #343 `city <- (addr<=11, class<=15, name<=5, type<=9) [RHS<=11]` | #345, #426, #431 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #344 `city <- (addr<=12, class<=15, name<=6, type<=6) [RHS<=11]` | #462 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #346 `city <- (addr<=15, class<=7, name<=5, type<=9) [RHS<=11]` | #439 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #347 `city <- (addr<=10, class<=15, name<=6, type<=9) [RHS<=11]` | #423, #424, #440 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #348 `city <- (addr<=15, class<=7, name<=6, type<=6) [RHS<=11]` | #425, #442 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #351 `city <- (addr<=14, class<=7, name<=10, type<=4) [RHS<=11]` | #353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #352 `city <- (addr<=15, class<=8, name<=10, type<=2) [RHS<=11]` | #373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #355 `city <- (addr<=14, class<=14, name<=10, type<=1) [RHS<=11]` | #404, #437 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #359 `city <- (addr<=15, class<=6, name<=7, type<=5) [RHS<=11]` | #356, #451 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #360, #477 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #364 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #365 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #367 `city <- (addr<=8, class<=1, name<=13, type<=9) [RHS<=11]` | #416 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #368 `city <- (addr<=15, class<=6, name<=12, type<=2) [RHS<=11]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #372 `city <- (addr<=15, class<=15, name<=8, type<=1) [RHS<=11]` | #460 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #402 `city <- (name<=1, type<=9) [RHS<=11]` | #376, #383, #468 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #382 `city <- (name<=13, phone<=2, type<=9) [RHS<=11]` | #546 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #384 `city <- (name<=2, phone<=8, type<=8) [RHS<=11]` | #385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #390 `city <- (addr<=11, class<=15, phone<=6, type<=3) [RHS<=11]` | #394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #473 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #393 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #479 `city <- (addr<=5, class<=15, type<=9) [RHS<=11]` | #397 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #406 `city <- (addr<=15, class<=10, name<=13, phone<=5, type<=6) [RHS<=11]` | #411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #410 `city <- (addr<=15, class<=15, name<=12, phone<=4, type<=9) [RHS<=11]` | #413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #412 `city <- (addr<=15, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #417 `city <- (addr<=13, class<=11, name<=8, phone<=6, type<=9) [RHS<=11]` | #418, #419, #430 | sbilanciata × 3 |
| RHS=city, soglia 11 | #420 `city <- (addr<=13, class<=15, name<=13, phone<=5, type<=6) [RHS<=11]` | #458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #435 `city <- (addr<=14, class<=7, name<=13, phone<=6, type<=4) [RHS<=11]` | #436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #456 `city <- (addr<=12, class<=15, name<=13, phone<=6, type<=4) [RHS<=11]` | #459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #465 `city <- (class<=13, name<=5, type<=5) [RHS<=11]` | #463, #547 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #464 `city <- (class<=15, name<=4, type<=9) [RHS<=11]` | #559 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #469 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #482 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #486 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #487, #540 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #489 `city <- (addr<=2, phone<=6, type<=8) [RHS<=11]` | #531 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #491 `city <- (addr<=13, name<=2, type<=9) [RHS<=11]` | #509, #516 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #492 `city <- (addr<=15, name<=2, type<=8) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #493 `city <- (addr<=6, name<=4, type<=9) [RHS<=11]` | #520 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #496 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #497, #528 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #506 `city <- (addr<=12, name<=8, phone<=4, type<=9) [RHS<=11]` | #508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #514 `city <- (addr<=12, name<=6, phone<=5, type<=5) [RHS<=11]` | #518, #524 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #519 `city <- (addr<=15, name<=13, phone<=4, type<=2) [RHS<=11]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #522 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #527 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #552 `city <- (class<=7, name<=6, phone<=8, type<=6) [RHS<=11]` | #554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #621 `city <- (addr<=13, name<=2, type<=6) [RHS<=10]` | #560, #563, #612, #633, #634, #648 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=city, soglia 10 | #564 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #594 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #566 `city <- (addr<=9, class<=15, name<=9, type<=4) [RHS<=10]` | #597 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #567 `city <- (addr<=7, class<=15, name<=9, type<=6) [RHS<=10]` | #603 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #569 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #608 `city <- (addr<=6, class<=13, type<=5) [RHS<=10]` | #570 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #571 `city <- (addr<=10, class<=15, name<=6, type<=6) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #572 `city <- (addr<=9, class<=15, name<=7, type<=6) [RHS<=10]` | #601 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #613 `city <- (addr<=8, class<=1, type<=6) [RHS<=10]` | #575 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #579 `city <- (name<=2, phone<=6, type<=6) [RHS<=10]` | #583, #604, #605, #606 | sbilanciata × 4 |
| RHS=city, soglia 10 | #587 `city <- (addr<=12, class<=2, phone<=5, type<=6) [RHS<=10]` | #591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #617 `city <- (addr<=2, phone<=5, type<=6) [RHS<=10]` | #638 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #626 `city <- (addr<=6, name<=4, type<=6) [RHS<=10]` | #644 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #627 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #647 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #630 `city <- (addr<=12, name<=7, phone<=5, type<=2) [RHS<=10]` | #645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #632 `city <- (addr<=6, name<=12, phone<=6, type<=2) [RHS<=10]` | #650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #653 `city <- (class<=1, name<=6, phone<=7, type<=6) [RHS<=10]` | #657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #659 `city <- (addr<=3, class<=15, name<=12, type<=5) [RHS<=9]` | #670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #660 `city <- (addr<=9, class<=3, name<=12, type<=4) [RHS<=9]` | #665 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #663 `city <- (addr<=15, class<=1, name<=8, type<=4) [RHS<=9]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #675 `city <- (addr<=3, phone<=6, type<=3) [RHS<=9]` | #684 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #681 `city <- (addr<=6, name<=15, phone<=5, type<=4) [RHS<=9]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #682 `city <- (addr<=3, name<=13, phone<=6, type<=5) [RHS<=9]` | #685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #695 `city <- (addr<=14, class<=1, name<=6, type<=5) [RHS<=5]` | #711, #749, #765 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #696 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #751, #754 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #698 `city <- (addr<=14, class<=1, name<=13, type<=1) [RHS<=5]` | #767 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #699 `city <- (addr<=9, class<=15, name<=8, type<=4) [RHS<=5]` | #752 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #702 `city <- (addr<=9, class<=14, name<=9, type<=1) [RHS<=5]` | #766 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #782 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #704 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #706 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #707 `city <- (addr<=8, class<=1, name<=10, type<=5) [RHS<=5]` | #720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #708, #717 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #779 `city <- (addr<=10, class<=2, type<=2) [RHS<=5]` | #709 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #787 `city <- (addr<=13, name<=2, type<=5) [RHS<=5]` | #710, #803 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #775 `city <- (addr<=6, class<=14, type<=3) [RHS<=5]` | #713, #784 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #780 `city <- (addr<=12, class<=1, type<=2) [RHS<=5]` | #718 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #771 `city <- (class<=15, name<=2, type<=5) [RHS<=5]` | #721, #722 | sbilanciata × 2 |
| RHS=city, soglia 5 | #726 `city <- (name<=13, phone<=2, type<=5) [RHS<=5]` | #772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #728 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #732 `city <- (addr<=12, class<=13, phone<=5, type<=4) [RHS<=5]` | #742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #734 `city <- (addr<=10, class<=2, phone<=6, type<=5) [RHS<=5]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #736 `city <- (addr<=12, class<=15, phone<=5, type<=2) [RHS<=5]` | #760, #762 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #737 `city <- (addr<=9, class<=14, phone<=6, type<=4) [RHS<=5]` | #738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #739 `city <- (addr<=9, class<=4, phone<=7, type<=4) [RHS<=5]` | #755 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #756 `city <- (addr<=9, class<=14, name<=14, phone<=6, type<=5) [RHS<=5]` | #757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #789 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #798 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #790 `city <- (addr<=13, name<=1, type<=6) [RHS<=5]` | #794 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #795 `city <- (addr<=15, name<=4, phone<=5, type<=5) [RHS<=5]` | #799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #805 `city <- (addr<=13, name<=8, phone<=3, type<=5) [RHS<=5]` | #806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #807 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #811 `city <- (class<=15, name<=4, phone<=5, type<=5) [RHS<=5]` | #814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #847 `phone <- (addr<=10, type<=4) [RHS<=11]` | #838 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #873 `phone <- (city<=7, class<=15, name<=14, type<=3) [RHS<=10]` | #874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #881 `phone <- (addr<=14, class<=11, name<=13, type<=6) [RHS<=10]` | #878, #879 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #890 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #896 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #898, #905 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #930 `phone <- (addr<=12, name<=2) [RHS<=10]` | #900 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #902 `phone <- (addr<=9, city<=9, name<=6) [RHS<=10]` | #903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #904 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #914 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #915 `phone <- (addr<=8, city<=7, type<=6) [RHS<=10]` | #988 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #925 `phone <- (class<=9, name<=13, type<=4) [RHS<=10]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #971 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #949 `phone <- (addr<=14, class<=12, name<=9) [RHS<=10]` | #950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #972 `phone <- (addr<=13, city<=8, class<=12, type<=6) [RHS<=10]` | #973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #985 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #1007 `phone <- (addr<=13, city<=6, name<=8, type<=2) [RHS<=10]` | #1014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1124 `phone <- (addr<=13, class<=1, type<=8) [RHS<=9]` | #1018 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1019 `phone <- (addr<=13, city<=9, class<=3, type<=6) [RHS<=9]` | #1101 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1020 `phone <- (addr<=15, city<=10, class<=2, type<=5) [RHS<=9]` | #1023, #1094 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1022 `phone <- (addr<=15, city<=9, class<=3, type<=4) [RHS<=9]` | #1029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1024 `phone <- (addr<=15, city<=10, class<=1, type<=6) [RHS<=9]` | #1054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1025 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1135 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #1028 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1037 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #1030 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1125 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #1031 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1040 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #1090 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1046 `phone <- (addr<=11, class<=3, name<=12, type<=8) [RHS<=9]` | #1041, #1103 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1043, #1071, #1102 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1131 `phone <- (addr<=15, class<=3, type<=2) [RHS<=9]` | #1047, #1052 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1048 `phone <- (addr<=15, class<=2, name<=13, type<=6) [RHS<=9]` | #1093 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1049 `phone <- (addr<=9, class<=15, name<=14, type<=4) [RHS<=9]` | #1050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1053 `phone <- (addr<=12, class<=2, name<=14, type<=8) [RHS<=9]` | #1099 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #1058, #1091, #1092 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1056 `phone <- (addr<=8, class<=9, name<=12, type<=8) [RHS<=9]` | #1095 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1057 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #1061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1059 `phone <- (addr<=9, class<=7, name<=13, type<=8) [RHS<=9]` | #1060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1064 `phone <- (addr<=13, class<=2, name<=10, type<=8) [RHS<=9]` | #1097 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1066 `phone <- (addr<=7, class<=15, name<=12, type<=8) [RHS<=9]` | #1067, #1096 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1105 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1074 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #1076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1078 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1080 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #1182 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1081 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1085 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #1084, #1087 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1141 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1117 `phone <- (addr<=2, type<=9) [RHS<=9]` | #1089 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1098 `phone <- (addr<=15, city<=7, class<=2, name<=15, type<=8) [RHS<=9]` | #1100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1147 `phone <- (addr<=14, class<=2, name<=8) [RHS<=9]` | #1107 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1153 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #1108 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1111 `phone <- (addr<=14, city<=9, class<=2, name<=9) [RHS<=9]` | #1112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1145 `phone <- (addr<=13, class<=1, name<=11) [RHS<=9]` | #1113 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1162 `phone <- (class<=5, name<=4) [RHS<=9]` | #1120 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1122 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1155 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #1183 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1165 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #1181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1172 `phone <- (addr<=8, city<=9, name<=5, type<=10) [RHS<=9]` | #1178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1173 `phone <- (addr<=12, city<=9, name<=3, type<=6) [RHS<=9]` | #1174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1176 `phone <- (addr<=13, city<=7, name<=4, type<=9) [RHS<=9]` | #1179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1362 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #1187 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1188 `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]` | #1219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1189 `phone <- (addr<=11, city<=12, class<=1, type<=5) [RHS<=8]` | #1194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1190 `phone <- (addr<=11, city<=10, class<=2, type<=5) [RHS<=8]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1368 `phone <- (addr<=12, class<=2, type<=3) [RHS<=8]` | #1191, #1227 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1192 `phone <- (addr<=13, city<=4, class<=1, type<=8) [RHS<=8]` | #1290 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1371 `phone <- (addr<=7, class<=3, type<=5) [RHS<=8]` | #1195, #1364 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1204 `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | #1199, #1244 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1201 `phone <- (addr<=12, class<=3, name<=14, type<=4) [RHS<=8]` | #1229, #1239 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1366 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #1202, #1241 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1203 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #1205, #1226 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1208 `phone <- (addr<=7, class<=15, name<=14, type<=5) [RHS<=8]` | #1292, #1332 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1223 `phone <- (addr<=8, class<=15, name<=14, type<=3) [RHS<=8]` | #1209, #1245, #1330 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1211 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #1213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1214 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #1288, #1323 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1216 `phone <- (addr<=14, class<=1, name<=9, type<=6) [RHS<=8]` | #1222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1217 `phone <- (addr<=9, class<=13, name<=7, type<=9) [RHS<=8]` | #1233, #1313, #1325 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1238 `phone <- (addr<=7, class<=6, name<=13, type<=9) [RHS<=8]` | #1218, #1319 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1220 `phone <- (addr<=13, class<=2, name<=7, type<=10) [RHS<=8]` | #1242, #1287, #1320 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1221 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #1302, #1335 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1224 `phone <- (addr<=14, class<=2, name<=8, type<=6) [RHS<=8]` | #1299, #1327 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1393 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #1228, #1404 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1369 `phone <- (addr<=12, class<=3, type<=2) [RHS<=8]` | #1230 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1231 `phone <- (addr<=14, class<=2, name<=6, type<=10) [RHS<=8]` | #1248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1232 `phone <- (addr<=9, class<=15, name<=6, type<=9) [RHS<=8]` | #1312 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1235 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #1314 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | #1240, #1315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1247 `phone <- (addr<=14, class<=3, name<=8, type<=4) [RHS<=8]` | #1334 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1374 `phone <- (city<=7, name<=1) [RHS<=8]` | #1252, #1253 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1256 `phone <- (city<=7, name<=2, type<=5) [RHS<=8]` | #1407, #1411 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1257 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #1421, #1424 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1259 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #1260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1268 `phone <- (addr<=11, city<=8, name<=3) [RHS<=8]` | #1264, #1267 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1265, #1266, #1269, #1272 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1409 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1275 `phone <- (addr<=11, city<=11, class<=3, name<=10, type<=7) [RHS<=8]` | #1304, #1309 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1276 `phone <- (addr<=10, city<=11, class<=2, name<=11, type<=10) [RHS<=8]` | #1322, #1324, #1336 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1277 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #1296, #1310 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1294 `phone <- (addr<=9, city<=11, class<=15, name<=13, type<=4) [RHS<=8]` | #1278, #1329 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1279 `phone <- (addr<=7, city<=12, class<=8, name<=14, type<=6) [RHS<=8]` | #1318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1280 `phone <- (addr<=10, city<=12, class<=2, name<=14, type<=8) [RHS<=8]` | #1297, #1337 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1281 `phone <- (addr<=11, city<=12, class<=1, name<=14, type<=7) [RHS<=8]` | #1284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1283 `phone <- (addr<=13, city<=10, class<=1, name<=12, type<=7) [RHS<=8]` | #1285, #1307, #1308 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #1293 `phone <- (addr<=9, city<=8, class<=15, name<=13, type<=5) [RHS<=8]` | #1291, #1295, #1326 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1298 `phone <- (addr<=12, city<=8, class<=3, name<=13, type<=6) [RHS<=8]` | #1311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1303 `phone <- (addr<=11, city<=4, class<=3, name<=12, type<=9) [RHS<=8]` | #1305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1316 `phone <- (addr<=8, city<=9, class<=8, name<=14, type<=8) [RHS<=8]` | #1321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1333 `phone <- (addr<=13, city<=6, class<=1, name<=11, type<=10) [RHS<=8]` | #1338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1339 `phone <- (addr<=15, city<=7, class<=2, name<=6) [RHS<=8]` | #1348, #1354 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1341 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #1347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1379 `phone <- (addr<=9, class<=15, name<=4) [RHS<=8]` | #1343 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1385 `phone <- (addr<=5, class<=14, name<=12) [RHS<=8]` | #1349 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1389 `phone <- (addr<=6, class<=5, name<=14) [RHS<=8]` | #1350 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1376 `phone <- (addr<=14, class<=3, name<=5) [RHS<=8]` | #1351 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1352 `phone <- (addr<=7, city<=4, class<=15, name<=14) [RHS<=8]` | #1353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1359 `phone <- (addr<=6, name<=3) [RHS<=8]` | #1380, #1381 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1370 `phone <- (addr<=2, class<=15, type<=13) [RHS<=8]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1392 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #1401 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1394 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #1406 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1395 `phone <- (addr<=14, name<=1, type<=9) [RHS<=8]` | #1410, #1415 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1397 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #1413 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1400 `phone <- (addr<=15, city<=5, name<=3, type<=9) [RHS<=8]` | #1405, #1408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1412 `phone <- (addr<=9, city<=11, name<=5, type<=1) [RHS<=8]` | #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1416 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #1419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1426 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #1427, #1433, #1434 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #1428 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #1432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1488 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #1430 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1435 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #1436, #1437, #1438 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #1439 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #1552 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1443 `phone <- (addr<=6, class<=3, name<=14, type<=5) [RHS<=7]` | #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1456 `phone <- (addr<=10, class<=3, name<=14, type<=3) [RHS<=7]` | #1444, #1455 | sbilanciata × 2 |
| RHS=phone, soglia 7 | #1450 `phone <- (addr<=14, class<=3, name<=7, type<=4) [RHS<=7]` | #1446, #1497, #1498, #1499 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1447 `phone <- (addr<=11, class<=1, name<=14, type<=4) [RHS<=7]` | #1524 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1576 `phone <- (addr<=4, name<=4, type<=5) [RHS<=7]` | #1448, #1461, #1472, #1482, #1529 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #1449 `phone <- (addr<=11, class<=3, name<=7, type<=5) [RHS<=7]` | #1496 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1451 `phone <- (addr<=13, class<=1, name<=9, type<=4) [RHS<=7]` | #1453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1452 `phone <- (addr<=12, class<=1, name<=10, type<=4) [RHS<=7]` | #1501 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1460 `phone <- (addr<=7, class<=6, name<=13, type<=4) [RHS<=7]` | #1507, #1512, #1533 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1483 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #1462, #1464, #1476, #1577 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1463 `phone <- (addr<=8, class<=15, name<=8, type<=2) [RHS<=7]` | #1478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1466 `phone <- (addr<=4, class<=15, name<=14, type<=4) [RHS<=7]` | #1516 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1467 `phone <- (addr<=7, class<=12, name<=13, type<=1) [RHS<=7]` | #1519, #1530, #1531 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1468 `phone <- (addr<=3, class<=13, name<=14, type<=5) [RHS<=7]` | #1475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1474 `phone <- (addr<=8, class<=4, name<=13, type<=3) [RHS<=7]` | #1532, #1534 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1559 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #1477 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1558 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #1480, #1560 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1571 `phone <- (addr<=2, class<=15, name<=8) [RHS<=7]` | #1481 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1578 `phone <- (class<=15, name<=2) [RHS<=7]` | #1484, #1564, #1566 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1485 `phone <- (city<=7, class<=15, name<=3) [RHS<=7]` | #1487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1492 `phone <- (addr<=11, city<=12, class<=1, name<=11, type<=5) [RHS<=7]` | #1494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1493 `phone <- (addr<=10, city<=12, class<=2, name<=14, type<=5) [RHS<=7]` | #1537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1495 `phone <- (addr<=13, city<=8, class<=3, name<=6, type<=5) [RHS<=7]` | #1540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1500 `phone <- (addr<=13, city<=4, class<=1, name<=9, type<=5) [RHS<=7]` | #1523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1503 `phone <- (addr<=7, city<=4, class<=3, name<=14, type<=6) [RHS<=7]` | #1513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1510 `phone <- (addr<=9, city<=4, class<=14, name<=8, type<=3) [RHS<=7]` | #1504, #1515 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1506 `phone <- (addr<=9, city<=4, class<=9, name<=13, type<=2) [RHS<=7]` | #1517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1509 `phone <- (addr<=9, city<=4, class<=15, name<=9, type<=2) [RHS<=7]` | #1518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1580 `phone <- (addr<=4, city<=4, class<=4, type<=6) [RHS<=7]` | #1526 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1569 `phone <- (addr<=9, class<=15, name<=3) [RHS<=7]` | #1542, #1543 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1544 `phone <- (addr<=15, city<=4, class<=15, name<=4) [RHS<=7]` | #1548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1554 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1574, #1575 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1555 `phone <- (addr<=5, name<=3) [RHS<=7]` | #1570, #1573 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1561 `phone <- (addr<=2, class<=14, type<=13) [RHS<=7]` | #1557, #1572 | sbilanciata × 2 |
| RHS=phone, soglia 7 | #1562 `phone <- (addr<=4, class<=2, type<=5) [RHS<=7]` | #1563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1567 `phone <- (addr<=2, class<=2) [RHS<=7]` | #1568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1632 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1584, #1629, #1633 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1637 `phone <- (addr<=13, name<=2, type<=7) [RHS<=6]` | #1586 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1587 `phone <- (addr<=14, class<=3, name<=5, type<=3) [RHS<=6]` | #1612 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1604 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #1589, #1590, #1591, #1592, #1593, #1594, #1596, #1598, #1599, #1600, #1601, #1602, #1614, #1630 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1595 `phone <- (addr<=6, class<=4, name<=10, type<=1) [RHS<=6]` | #1597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1628 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1605, #1606, #1634, #1635 | condizione ridondante × 4 |
| RHS=phone, soglia 6 | #1626 `phone <- (addr<=2, city<=4, class<=10, name<=7) [RHS<=6]` | #1607, #1627 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1609 `phone <- (addr<=8, city<=4, class<=1, name<=7, type<=4) [RHS<=6]` | #1621, #1622, #1624 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 6 | #1615 `phone <- (addr<=6, city<=4, class<=4, name<=10, type<=1) [RHS<=6]` | #1623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1616 `phone <- (addr<=3, city<=4, class<=14, name<=7, type<=5) [RHS<=6]` | #1617, #1618 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #1684 `phone <- (addr<=1, class<=15, type<=6) [RHS<=5]` | #1639, #1665, #1683 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 5 | #1680 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1640, #1641, #1643, #1644, #1645, #1646, #1647, #1648, #1649, #1650, #1651, #1653, #1654, #1655, #1657, #1658, #1659, #1660, #1661, #1662, #1663, #1666, #1668, #1669, #1672, #1673, #1674, #1677, #1678, #1685, #1693, #1696, #1697 | condizione ridondante × 33 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1642, #1688, #1689, #1690 | condizione ridondante × 4 |
| RHS=phone, soglia 5 | #1652 `phone <- (addr<=5, class<=7, name<=8, type<=2) [RHS<=5]` | #1656, #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #1692 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #1667, #1694 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 5 | #1670 `phone <- (city<=4, class<=15, name<=2) [RHS<=5]` | #1671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1686 `phone <- (addr<=0, class<=11, type<=10) [RHS<=5]` | #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1691 `phone <- (addr<=0, class<=11, name<=15) [RHS<=5]` | #1695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1717 `phone <- (addr<=1, class<=1, name<=15) [RHS<=4]` | #1699, #1700, #1703, #1704, #1723 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=phone, soglia 4 | #1701 `phone <- (addr<=1, class<=10, name<=15, type<=5) [RHS<=4]` | #1725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1715 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1702, #1713, #1719, #1724, #1726 | condizione ridondante × 5 |
| RHS=phone, soglia 4 | #1705 `phone <- (city<=6, name<=0, type<=10) [RHS<=4]` | #1712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1710 `phone <- (addr<=13, name<=1) [RHS<=4]` | #1706, #1709, #1711, #1718, #1720, #1721, #1722 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1714 `phone <- (city<=4, name<=0) [RHS<=4]` | #1707 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1708 `phone <- (class<=0, type<=10) [RHS<=4]` | #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 3 | #1727 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1748 `phone <- (class<=15, name<=2, type<=5) [RHS<=2]` | #1729, #1735, #1738, #1739, #1740, #1743, #1744, #1745, #1750, #1752, #1753 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 2 | #1751 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #1730 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1754 `phone <- (addr<=0, class<=1, type<=9) [RHS<=2]` | #1731, #1732, #1733 | condizione ridondante × 3 |
| RHS=phone, soglia 2 | #1758 `phone <- (addr<=13, name<=2, type<=6) [RHS<=2]` | #1734, #1737 | condizione ridondante × 2 |
| RHS=phone, soglia 2 | #1755 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #1736, #1756, #1757, #1759, #1760, #1762 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 2 | #1742 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1741, #1747, #1761 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1781 `phone <- (city<=4, class<=0, type<=9) [RHS<=1]` | #1764, #1770 | condizione ridondante × 2 |
| RHS=phone, soglia 1 | #1765 `phone <- (addr<=0, city<=4, class<=1, type<=9) [RHS<=1]` | #1771, #1772, #1773 | condizione ridondante × 3 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1775, #1784, #1785 | condizione ridondante × 3 |
| RHS=type, soglia 14 | #1791 `type <- (addr<=1, city<=4, class<=1) [RHS<=14]` | #1792, #1806, #1807, #1808, #1809, #1810, #1811 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1814 `type <- (addr<=1, city<=4, name<=7) [RHS<=14]` | #1794, #1797, #1798, #1799, #1824, #1825, #1826, #1827 | condizione ridondante × 8 |
| RHS=type, soglia 14 | #1818 `type <- (addr<=9, city<=4, class<=2, name<=9) [RHS<=14]` | #1796 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1835 `type <- (city<=4, class<=3, name<=7, phone<=4) [RHS<=14]` | #1800 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1805 `type <- (city<=4, class<=0, name<=11) [RHS<=14]` | #1802, #1829, #1830, #1831, #1832, #1833, #1836, #1837, #1838 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1839 `type <- (city<=4, name<=2) [RHS<=14]` | #1803, #1834 | condizione ridondante × 2 |
| RHS=type, soglia 14 | #1816 `type <- (addr<=5, city<=4, class<=15, name<=6) [RHS<=14]` | #1817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1819 `type <- (addr<=7, city<=4, class<=2, name<=10) [RHS<=14]` | #1822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1840 `type <- (addr<=11, city<=4, name<=4, phone<=5) [RHS<=14]` | #1844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1841 `type <- (addr<=12, city<=4, name<=7, phone<=3) [RHS<=14]` | #1842, #1843 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 11 | #1852 `class <- (addr<=3, name<=9, phone<=4, type<=4) [RHS<=11]` | #1851 | condizione ridondante × 1 |
| RHS=class, soglia 6 | #1854 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1855 | condizione ridondante × 1 |
| RHS=class, soglia 4 | #1856 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #1857 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1858 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #1862 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1863 `class <- (addr<=15, name<=2, phone<=5) [RHS<=1]` | #1878, #1884 | condizione ridondante × 2 |
| RHS=class, soglia 1 | #1865 `class <- (name<=15, phone<=1, type<=2) [RHS<=1]` | #1873 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1866 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1874 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1867 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1875 `class <- (addr<=15, phone<=1, type<=2) [RHS<=1]` | #1869, #1876, #1877 | condizione ridondante × 3 |
| RHS=class, soglia 1 | #1881 `class <- (addr<=1, name<=12, phone<=3, type<=8) [RHS<=1]` | #1880, #1882, #1883 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=class, soglia 0 | #1917 `class <- (addr<=13, name<=1) [RHS<=0]` | #1885, #1886, #1887, #1888, #1889, #1918, #1919, #1929, #1952, #1953 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=class, soglia 0 | #1890 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1893, #1894, #1895, #1921, #1922 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1926 `class <- (city<=6, name<=0) [RHS<=0]` | #1891, #1897, #1911, #1912, #1913, #1914, #1920, #1923, #1924, #1925 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=class, soglia 0 | #1934 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #1898, #1899, #1902, #1903, #1936, #1937, #1938, #1939, #1942, #1943, #1944, #1945 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 4 |
| RHS=class, soglia 0 | #1916 `class <- (addr<=14, city<=4, name<=2) [RHS<=0]` | #1900, #1907, #1958 | condizione ridondante × 3 |
| RHS=class, soglia 0 | #1941 `class <- (addr<=7, name<=10, phone<=2, type<=6) [RHS<=0]` | #1901, #1910 | condizione ridondante × 2 |
| RHS=class, soglia 0 | #1915 `class <- (addr<=15, city<=8, name<=1) [RHS<=0]` | #1904, #1905, #1906, #1909, #1959, #1960 | condizione ridondante × 6 |
| RHS=class, soglia 0 | #1927 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1930, #1931, #1946, #1947, #1951, #1954 | condizione ridondante × 6 |
| RHS=class, soglia 0 | #1928 `class <- (addr<=13, name<=2, type<=6) [RHS<=0]` | #1932, #1933, #1950 | condizione ridondante × 3 |
| RHS=class, soglia 0 | #1955 `class <- (addr<=7, name<=9, phone<=2, type<=8) [RHS<=0]` | #1940, #1949, #1956, #1957 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 820 | `phone <- (type<=15) [RHS<=12]` | 68212 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 64148 |

Copertura: Cov(A→B) = 66.91%, Cov(B→A) = 96.77%; il minimo è 66.91%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1295 regole riduce il termine quadratico di circa **2.3 volte** ((1961/1295)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 31 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_518_1/soglia_15/rfd_potate_restaurant_518_1_soglia_15.csv`
