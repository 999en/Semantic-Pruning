# Potatura semantica delle RFD — restaurant_155_3, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_155_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1344 |
| RFD rimosse | 617 |
| Riduzione | 31.5% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1344 |
| Cluster con più di una RFD | 317 |
| Cluster da una sola RFD | 1027 |
| RFD con donor set vuoto (non fuse) | 158 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.13x |

## Lettura del risultato

La riduzione è 31.5% (617 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 317 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=city, soglia RHS=12. Cluster di 2 regole; rappresentante scelta: #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 181 | `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | 4 | 25 | 0.0000 | 0.0000 | **rappresentante** |
| 299 | `city <- (addr<=14, class<=15, name<=10, phone<=10, type<=1) [RHS<=12]` | 5 | 25 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #299 ha 5 attributi LHS contro 4 di #181, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=10. Cluster di 9 regole; rappresentante scelta: #583 `city <- (name<=13, phone<=2, type<=6) [RHS<=10]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 579 | `city <- (name<=2, phone<=6, type<=6) [RHS<=10]` | 3 | 6 | 1.5000 | 0.1667 | sbilanciata (somma distanze 1.5000 contro 0.7000) |
| 582 | `city <- (name<=8, phone<=3, type<=6) [RHS<=10]` | 3 | 6 | 1.5000 | 0.1667 | sbilanciata (somma distanze 1.5000 contro 0.7000) |
| 583 | `city <- (name<=13, phone<=2, type<=6) [RHS<=10]` | 3 | 5 | 0.7000 | 0.0000 | **rappresentante** |
| 604 | `city <- (class<=1, name<=3, type<=6) [RHS<=10]` | 3 | 4 | 0.8000 | 0.0000 | sbilanciata (somma distanze 0.8000 contro 0.7000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #583 ha la somma di distanze minima (0.7000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #579 (1.5000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 14 | #43 `city <- (addr<=15, class<=15, type<=1) [RHS<=14]` | #32 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #71 `city <- (addr<=15, class<=15, name<=15, type<=1) [RHS<=13]` | #134 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #72 `city <- (addr<=13, class<=15, name<=15, type<=3) [RHS<=13]` | #75 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #77 `city <- (addr<=15, class<=7, name<=15, phone<=7) [RHS<=13]` | #79 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #152 `city <- (addr<=10, name<=15, type<=1) [RHS<=13]` | #84 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #155 `city <- (addr<=9, name<=15, type<=4) [RHS<=13]` | #87 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #90 `city <- (class<=15, name<=9, type<=1) [RHS<=13]` | #160 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #102 `city <- (addr<=15, class<=9, type<=3) [RHS<=13]` | #100, #132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 13 | #105 `city <- (addr<=10, class<=10) [RHS<=13]` | #137 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #112 `city <- (class<=14, name<=6, phone<=7) [RHS<=13]` | #156 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #117 `city <- (class<=7, name<=8, phone<=7) [RHS<=13]` | #162 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #158 `city <- (class<=14, name<=7, phone<=8, type<=7) [RHS<=13]` | #159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #163 `city <- (class<=7, name<=9, phone<=8, type<=9) [RHS<=13]` | #164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #168 `city <- (addr<=14, name<=15, phone<=4) [RHS<=12]` | #252 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #212 `city <- (addr<=7, name<=5) [RHS<=12]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #171 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #264 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #175 `city <- (addr<=15, class<=6, name<=6, type<=7) [RHS<=12]` | #176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #299 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #186 `city <- (addr<=9, class<=2, name<=14, phone<=7) [RHS<=12]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #188 `city <- (addr<=15, class<=2, name<=15, phone<=6) [RHS<=12]` | #197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #220 `city <- (addr<=8, class<=1, name<=15) [RHS<=12]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #191 `city <- (addr<=11, class<=15, name<=7, phone<=7) [RHS<=12]` | #291 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #192 `city <- (addr<=13, class<=15, name<=10, phone<=6) [RHS<=12]` | #296 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #205 `city <- (addr<=13, class<=7, name<=8, phone<=7) [RHS<=12]` | #288 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #207 `city <- (class<=2, name<=6) [RHS<=12]` | #208 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #241 `city <- (addr<=14, name<=9, phone<=5, type<=12) [RHS<=12]` | #246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #243 `city <- (addr<=14, name<=15, phone<=5, type<=4) [RHS<=12]` | #251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #244 `city <- (addr<=11, name<=14, phone<=6, type<=3) [RHS<=12]` | #255, #268 | sbilanciata × 2 |
| RHS=city, soglia 12 | #253 `city <- (addr<=15, name<=14, phone<=5, type<=3) [RHS<=12]` | #269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #331 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #256 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #257, #262 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #258 `city <- (addr<=12, name<=8, phone<=10, type<=1) [RHS<=12]` | #260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #334 `city <- (addr<=12, name<=7, type<=1) [RHS<=12]` | #270 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #304 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #277 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #314 `city <- (addr<=8, class<=15, phone<=6) [RHS<=12]` | #279 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #289 `city <- (addr<=15, class<=13, name<=7, phone<=7, type<=9) [RHS<=12]` | #290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #317 `city <- (addr<=14, phone<=5, type<=4) [RHS<=12]` | #320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #374 `city <- (addr<=12, class<=14, name<=10, type<=3) [RHS<=11]` | #339, #461 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #441 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #343 `city <- (addr<=11, class<=15, name<=5, type<=9) [RHS<=11]` | #347, #423, #440 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #345 `city <- (addr<=12, class<=11, name<=5, type<=9) [RHS<=11]` | #346, #424 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #348 `city <- (addr<=15, class<=7, name<=6, type<=6) [RHS<=11]` | #425, #442 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #351 `city <- (addr<=14, class<=7, name<=10, type<=4) [RHS<=11]` | #353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #352 `city <- (addr<=15, class<=8, name<=10, type<=2) [RHS<=11]` | #373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #355 `city <- (addr<=14, class<=14, name<=10, type<=1) [RHS<=11]` | #354, #437 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #356 `city <- (addr<=14, class<=8, name<=7, type<=5) [RHS<=11]` | #359, #451 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #357 `city <- (addr<=12, class<=3, name<=7, type<=9) [RHS<=11]` | #358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #360 `city <- (addr<=8, class<=1, name<=15, type<=9) [RHS<=11]` | #367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #364 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #365 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #368 `city <- (addr<=15, class<=6, name<=12, type<=2) [RHS<=11]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #372 `city <- (addr<=15, class<=15, name<=8, type<=1) [RHS<=11]` | #460 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #376 `city <- (name<=3, phone<=5, type<=9) [RHS<=11]` | #516 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #382 `city <- (name<=13, phone<=2, type<=9) [RHS<=11]` | #468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #384 `city <- (name<=2, phone<=8, type<=8) [RHS<=11]` | #385, #492, #503 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #390 `city <- (addr<=11, class<=15, phone<=6, type<=3) [RHS<=11]` | #394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #392 `city <- (addr<=12, class<=2, phone<=6, type<=6) [RHS<=11]` | #450 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #473 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #393 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #404 `city <- (addr<=15, class<=15, name<=10, phone<=8, type<=2) [RHS<=11]` | #421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #406 `city <- (addr<=15, class<=10, name<=13, phone<=5, type<=6) [RHS<=11]` | #411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #410 `city <- (addr<=15, class<=15, name<=12, phone<=4, type<=9) [RHS<=11]` | #413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #412 `city <- (addr<=15, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #430 `city <- (addr<=12, class<=11, name<=8, phone<=6, type<=9) [RHS<=11]` | #417, #419 | sbilanciata × 2 |
| RHS=city, soglia 11 | #420 `city <- (addr<=13, class<=15, name<=13, phone<=5, type<=6) [RHS<=11]` | #458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #436 `city <- (addr<=15, class<=6, name<=13, phone<=6, type<=4) [RHS<=11]` | #449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #456 `city <- (addr<=12, class<=15, name<=13, phone<=6, type<=4) [RHS<=11]` | #459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #463 `city <- (class<=15, name<=5, type<=4) [RHS<=11]` | #466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #464 `city <- (class<=15, name<=4, type<=9) [RHS<=11]` | #559 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #465 `city <- (class<=13, name<=5, type<=5) [RHS<=11]` | #547 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #469 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #491 `city <- (addr<=13, name<=2, type<=9) [RHS<=11]` | #472, #497, #509, #510 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #482 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #486 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #489 `city <- (addr<=2, phone<=6, type<=8) [RHS<=11]` | #531 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #493 `city <- (addr<=6, name<=4, type<=9) [RHS<=11]` | #520 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #496 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #528 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #505 `city <- (addr<=15, name<=7, phone<=4, type<=9) [RHS<=11]` | #506, #508 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #514 `city <- (addr<=12, name<=6, phone<=5, type<=5) [RHS<=11]` | #518, #524 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #515 `city <- (addr<=15, name<=10, phone<=4, type<=5) [RHS<=11]` | #537, #538 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #539 `city <- (addr<=8, name<=12, phone<=5, type<=4) [RHS<=11]` | #541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #552 `city <- (class<=7, name<=6, phone<=8, type<=6) [RHS<=11]` | #554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #612 `city <- (addr<=12, class<=0, type<=6) [RHS<=10]` | #560, #621, #634 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #627 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #563, #647 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #564 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #594 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #566 `city <- (addr<=9, class<=15, name<=9, type<=4) [RHS<=10]` | #565, #597 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 10 | #567 `city <- (addr<=7, class<=15, name<=9, type<=6) [RHS<=10]` | #603 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #569 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #570 `city <- (addr<=6, class<=15, name<=15, type<=5) [RHS<=10]` | #577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #571 `city <- (addr<=10, class<=15, name<=6, type<=6) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #572 `city <- (addr<=9, class<=15, name<=7, type<=6) [RHS<=10]` | #601 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #609 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #574 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #575 `city <- (addr<=8, class<=1, name<=13, type<=6) [RHS<=10]` | #633, #648 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 10 | #583 `city <- (name<=13, phone<=2, type<=6) [RHS<=10]` | #579, #582, #604, #605, #606, #636, #653, #657 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=city, soglia 10 | #608 `city <- (addr<=6, class<=13, type<=5) [RHS<=10]` | #611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #617 `city <- (addr<=2, phone<=5, type<=6) [RHS<=10]` | #638 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #625 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #629 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #630 `city <- (addr<=12, name<=7, phone<=5, type<=2) [RHS<=10]` | #645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #632 `city <- (addr<=6, name<=12, phone<=6, type<=2) [RHS<=10]` | #650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #635 `city <- (addr<=8, name<=7, phone<=5, type<=6) [RHS<=10]` | #646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #661 `city <- (addr<=10, class<=15, name<=3, type<=5) [RHS<=9]` | #663, #667, #688 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 9 | #662 `city <- (addr<=15, class<=1, name<=10, type<=1) [RHS<=9]` | #666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #681 `city <- (addr<=6, name<=15, phone<=5, type<=4) [RHS<=9]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #682 `city <- (addr<=3, name<=13, phone<=6, type<=5) [RHS<=9]` | #685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 8 | #689 `city <- (addr<=14, class<=1, name<=7, type<=5) [RHS<=8]` | #692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #725 `city <- (name<=9, phone<=3, type<=1) [RHS<=5]` | #695, #707, #709, #710, #711, #726, #749, #750, #764, #765, #771, #772, #776, #785, #787, #789, #791, #792, #795, #798, #799, #803, #805, #806, #808, #810, #811, #813, #814, #816, #817 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=city, soglia 5 | #696 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #700, #751, #754 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 5 | #697 `city <- (addr<=12, class<=1, name<=10, type<=4) [RHS<=5]` | #735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #698 `city <- (addr<=14, class<=1, name<=13, type<=1) [RHS<=5]` | #718, #767 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #699 `city <- (addr<=9, class<=15, name<=8, type<=4) [RHS<=5]` | #752 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #702 `city <- (addr<=9, class<=14, name<=9, type<=1) [RHS<=5]` | #712, #766 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #704 `city <- (addr<=9, class<=6, name<=15, type<=3) [RHS<=5]` | #715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #706 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #719, #720, #770 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #714 `city <- (addr<=9, class<=6, name<=11, type<=4) [RHS<=5]` | #755 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #717 `city <- (addr<=9, class<=3, name<=13, type<=4) [RHS<=5]` | #734, #741 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #721 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #722, #723 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #728 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #773, #794 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #732 `city <- (addr<=12, class<=13, phone<=5, type<=4) [RHS<=5]` | #730, #742 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #745 `city <- (addr<=9, class<=14, name<=11, phone<=6, type<=5) [RHS<=5]` | #757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #758 `city <- (addr<=15, class<=10, name<=13, phone<=5, type<=1) [RHS<=5]` | #760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #759 `city <- (addr<=15, class<=15, name<=10, phone<=5, type<=1) [RHS<=5]` | #762, #768 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #775 `city <- (addr<=6, class<=14, type<=3) [RHS<=5]` | #784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #778 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #800 `city <- (addr<=10, name<=7, phone<=5, type<=4) [RHS<=5]` | #807, #809 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #846 `phone <- (addr<=13, type<=1) [RHS<=11]` | #839 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #868 `phone <- (addr<=12, city<=13, name<=13, type<=5) [RHS<=11]` | #870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #873 `phone <- (city<=7, class<=15, name<=14, type<=3) [RHS<=10]` | #874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #881 `phone <- (addr<=14, class<=11, name<=13, type<=6) [RHS<=10]` | #878, #879 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #896 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #898, #905 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #904 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #914 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #916 `phone <- (addr<=11, city<=5, type<=4) [RHS<=10]` | #918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #930 `phone <- (addr<=12, name<=2) [RHS<=10]` | #965 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #971 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #972 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #937 `phone <- (addr<=14, class<=11, type<=6) [RHS<=10]` | #973 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #976 `phone <- (addr<=9, city<=9, name<=9, type<=4) [RHS<=10]` | #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #985 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #987 `phone <- (addr<=11, city<=7, name<=11, type<=4) [RHS<=10]` | #1006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #988 `phone <- (addr<=9, city<=5, name<=15, type<=6) [RHS<=10]` | #990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #994 `phone <- (addr<=14, city<=5, name<=15, type<=3) [RHS<=10]` | #1015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #997 `phone <- (addr<=14, city<=5, name<=7, type<=7) [RHS<=10]` | #1008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #1007 `phone <- (addr<=13, city<=6, name<=8, type<=2) [RHS<=10]` | #1014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #1011 `phone <- (addr<=9, city<=7, name<=15, type<=4) [RHS<=10]` | #1012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1132 `phone <- (addr<=13, class<=2, type<=4) [RHS<=9]` | #1023 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1025, #1135 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1047 `phone <- (addr<=15, class<=3, name<=14, type<=4) [RHS<=9]` | #1029, #1052 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1037 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #1030 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1125 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #1031 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1041 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #1046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1090, #1102, #1107 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1043 `phone <- (addr<=14, class<=2, name<=9, type<=9) [RHS<=9]` | #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1045 `phone <- (addr<=13, class<=3, name<=11, type<=6) [RHS<=9]` | #1101 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1048 `phone <- (addr<=15, class<=2, name<=13, type<=6) [RHS<=9]` | #1093, #1094 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1050 `phone <- (addr<=8, class<=15, name<=15, type<=4) [RHS<=9]` | #1049, #1051 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #1056, #1057, #1058, #1091 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1059 `phone <- (addr<=9, class<=7, name<=13, type<=8) [RHS<=9]` | #1060, #1061 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1066 `phone <- (addr<=7, class<=15, name<=12, type<=8) [RHS<=9]` | #1067, #1096 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1069, #1105 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1162 `phone <- (class<=5, name<=4) [RHS<=9]` | #1078 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1084 `phone <- (addr<=7, city<=9, name<=5) [RHS<=9]` | #1172 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1085 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1141 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1092 `phone <- (addr<=9, city<=9, class<=9, name<=13, type<=8) [RHS<=9]` | #1095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1097 `phone <- (addr<=13, city<=8, class<=3, name<=10, type<=8) [RHS<=9]` | #1103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1099 `phone <- (addr<=12, city<=9, class<=3, name<=14, type<=8) [RHS<=9]` | #1100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1111 `phone <- (addr<=14, city<=9, class<=2, name<=9) [RHS<=9]` | #1112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1122 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1128 `phone <- (addr<=8, class<=13, type<=4) [RHS<=9]` | #1130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1146 `phone <- (addr<=15, class<=15, name<=4) [RHS<=9]` | #1149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1157 `phone <- (addr<=9, name<=3, type<=7) [RHS<=9]` | #1158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1167 `phone <- (addr<=9, city<=9, name<=5, type<=8) [RHS<=9]` | #1178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1176 `phone <- (addr<=13, city<=7, name<=4, type<=9) [RHS<=9]` | #1179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1361 `phone <- (addr<=4, class<=4, type<=13) [RHS<=8]` | #1187 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1364 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #1188, #1190 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1191 `phone <- (addr<=12, city<=4, class<=2, type<=3) [RHS<=8]` | #1230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1194 `phone <- (addr<=13, city<=10, class<=1, type<=5) [RHS<=8]` | #1216, #1299 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1371 `phone <- (addr<=7, class<=3, type<=5) [RHS<=8]` | #1195, #1196 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1199 `phone <- (addr<=10, class<=2, name<=13, type<=5) [RHS<=8]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1200 `phone <- (addr<=8, class<=2, name<=14, type<=7) [RHS<=8]` | #1221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1201 `phone <- (addr<=12, class<=3, name<=14, type<=4) [RHS<=8]` | #1229, #1239 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1366 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #1202, #1203, #1241 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1367 `phone <- (addr<=13, class<=1, type<=4) [RHS<=8]` | #1205 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1206 `phone <- (addr<=11, class<=3, name<=10, type<=5) [RHS<=8]` | #1219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1207 `phone <- (addr<=9, class<=15, name<=10, type<=4) [RHS<=8]` | #1294, #1329, #1330 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1208 `phone <- (addr<=7, class<=15, name<=14, type<=5) [RHS<=8]` | #1291, #1292, #1293, #1295, #1301, #1326, #1331, #1332 | condizione ridondante × 8 |
| RHS=phone, soglia 8 | #1223 `phone <- (addr<=8, class<=15, name<=14, type<=3) [RHS<=8]` | #1209, #1245 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1210 `phone <- (addr<=9, class<=9, name<=14, type<=4) [RHS<=8]` | #1278 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1218 `phone <- (addr<=7, class<=6, name<=14, type<=9) [RHS<=8]` | #1213, #1238, #1321 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1214 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #1346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1217 `phone <- (addr<=9, class<=13, name<=7, type<=9) [RHS<=8]` | #1234, #1313, #1325 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1220 `phone <- (addr<=13, class<=2, name<=7, type<=10) [RHS<=8]` | #1287 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1224 `phone <- (addr<=14, class<=2, name<=8, type<=6) [RHS<=8]` | #1226, #1327 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1228 `phone <- (addr<=14, class<=12, name<=4, type<=8) [RHS<=8]` | #1248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1231, #1265, #1266, #1286, #1395 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #1232 `phone <- (addr<=9, class<=15, name<=6, type<=9) [RHS<=8]` | #1312 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1233 `phone <- (addr<=7, class<=15, name<=7, type<=9) [RHS<=8]` | #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | #1240, #1315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1242 `phone <- (addr<=13, class<=3, name<=7, type<=9) [RHS<=8]` | #1320 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1243 `phone <- (addr<=8, class<=2, name<=11, type<=10) [RHS<=8]` | #1276, #1324 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1247 `phone <- (addr<=14, class<=3, name<=8, type<=4) [RHS<=8]` | #1334 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1374 `phone <- (city<=7, name<=1) [RHS<=8]` | #1252 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1253 `phone <- (city<=8, name<=1, type<=10) [RHS<=8]` | #1254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1258 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1264 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #1268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1267 `phone <- (addr<=9, city<=9, name<=3) [RHS<=8]` | #1380, #1415 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1409 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1272 `phone <- (addr<=14, city<=8, name<=2) [RHS<=8]` | #1410 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1283 `phone <- (addr<=13, city<=10, class<=1, name<=12, type<=7) [RHS<=8]` | #1274, #1284, #1289, #1290, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=phone, soglia 8 | #1277 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #1275, #1310 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1280 `phone <- (addr<=10, city<=12, class<=2, name<=14, type<=8) [RHS<=8]` | #1297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1281 `phone <- (addr<=11, city<=12, class<=1, name<=14, type<=7) [RHS<=8]` | #1307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1282 `phone <- (addr<=9, city<=12, class<=11, name<=12, type<=5) [RHS<=8]` | #1318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1288 `phone <- (addr<=10, city<=8, class<=3, name<=14, type<=8) [RHS<=8]` | #1323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1341 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #1296, #1305, #1336, #1337 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1298 `phone <- (addr<=12, city<=8, class<=3, name<=13, type<=6) [RHS<=8]` | #1311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1340 `phone <- (addr<=13, city<=4, class<=3, name<=8) [RHS<=8]` | #1302 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1347 `phone <- (addr<=11, city<=4, class<=3, name<=11) [RHS<=8]` | #1303, #1322 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1304 `phone <- (addr<=12, city<=7, class<=3, name<=10, type<=8) [RHS<=8]` | #1309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1317 `phone <- (addr<=8, city<=12, class<=8, name<=10, type<=7) [RHS<=8]` | #1319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1333 `phone <- (addr<=13, city<=6, class<=1, name<=11, type<=10) [RHS<=8]` | #1338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1377 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #1339, #1348, #1354, #1381, #1382 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1385 `phone <- (addr<=5, class<=14, name<=12) [RHS<=8]` | #1349 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1389 `phone <- (addr<=6, class<=5, name<=14) [RHS<=8]` | #1350 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1376 `phone <- (addr<=14, class<=3, name<=5) [RHS<=8]` | #1351 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1359 `phone <- (addr<=6, name<=3) [RHS<=8]` | #1393, #1398, #1404 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1375 `phone <- (addr<=4, class<=2) [RHS<=8]` | #1362, #1363 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1401 `phone <- (addr<=9, city<=9, name<=5, type<=2) [RHS<=8]` | #1412, #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1416 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #1417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1422 `phone <- (city<=8, class<=1, name<=9, type<=3) [RHS<=8]` | #1423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1426 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #1427, #1433, #1434 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #1428 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #1432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1435 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #1437, #1438 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1440 `phone <- (addr<=4, city<=4, class<=1) [RHS<=7]` | #1471, #1489, #1525, #1547, #1550 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1441 `phone <- (addr<=2, city<=4, class<=15) [RHS<=7]` | #1572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1442 `phone <- (addr<=8, class<=2, name<=10, type<=5) [RHS<=7]` | #1493, #1537 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1443 `phone <- (addr<=6, class<=3, name<=14, type<=5) [RHS<=7]` | #1455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1445 `phone <- (addr<=8, class<=1, name<=14, type<=5) [RHS<=7]` | #1446, #1452, #1492, #1494, #1499, #1501, #1524, #1536 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1449 `phone <- (addr<=11, class<=3, name<=7, type<=5) [RHS<=7]` | #1450, #1454, #1478, #1496, #1497, #1498, #1502, #1514, #1515 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #1451 `phone <- (addr<=13, class<=1, name<=9, type<=4) [RHS<=7]` | #1469, #1500, #1522, #1539 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1453 `phone <- (addr<=13, class<=1, name<=10, type<=3) [RHS<=7]` | #1523 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1457 `phone <- (addr<=5, class<=15, name<=8, type<=4) [RHS<=7]` | #1508, #1510 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1458 `phone <- (addr<=4, class<=8, name<=14, type<=5) [RHS<=7]` | #1516 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1459 `phone <- (addr<=6, class<=12, name<=13, type<=2) [RHS<=7]` | #1467, #1473, #1506, #1517, #1530, #1531 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1460 `phone <- (addr<=7, class<=6, name<=13, type<=4) [RHS<=7]` | #1507, #1533 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1474 `phone <- (addr<=8, class<=4, name<=13, type<=3) [RHS<=7]` | #1532 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1479 `phone <- (addr<=6, class<=4, name<=13, type<=5) [RHS<=7]` | #1513, #1534 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1566 `phone <- (city<=7, name<=0) [RHS<=7]` | #1484 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1549 `phone <- (addr<=7, city<=4, class<=1, name<=8) [RHS<=7]` | #1535 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1570 `phone <- (addr<=14, class<=3, name<=3) [RHS<=7]` | #1542, #1543 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1544 `phone <- (addr<=15, city<=4, class<=15, name<=4) [RHS<=7]` | #1548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1546 `phone <- (addr<=3, city<=4, class<=6, name<=14) [RHS<=7]` | #1552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1554 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1574, #1575, #1582, #1583 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #1555 `phone <- (addr<=5, name<=3) [RHS<=7]` | #1569, #1573 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1557 `phone <- (addr<=2, class<=15, type<=10) [RHS<=7]` | #1561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1559 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #1562, #1580 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1560 `phone <- (addr<=5, class<=3, type<=4) [RHS<=7]` | #1579 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1581 `phone <- (class<=0) [RHS<=7]` | #1564, #1578 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1632 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1584 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1585 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #1606, #1613, #1626, #1627 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1595 `phone <- (addr<=6, class<=4, name<=10, type<=1) [RHS<=6]` | #1615 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1630 `phone <- (addr<=2, class<=15, type<=2) [RHS<=6]` | #1598 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1599 `phone <- (addr<=4, class<=3, name<=12, type<=2) [RHS<=6]` | #1625 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1605 `phone <- (addr<=13, city<=7, name<=2) [RHS<=6]` | #1607 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1609 `phone <- (addr<=8, city<=4, class<=1, name<=7, type<=4) [RHS<=6]` | #1622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1633 `phone <- (addr<=1, class<=7, name<=15) [RHS<=6]` | #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1684 `phone <- (addr<=1, class<=15, type<=6) [RHS<=5]` | #1639 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1688 `phone <- (addr<=2, class<=13, name<=5) [RHS<=5]` | #1642, #1665, #1667, #1689, #1691 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #1685 `phone <- (addr<=2, class<=10, type<=2) [RHS<=5]` | #1644 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1670 `phone <- (city<=4, class<=15, name<=2) [RHS<=5]` | #1679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1682, #1692, #1694 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1683 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1686, #1687, #1695 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 4 | #1698 `phone <- (city<=4, class<=0) [RHS<=4]` | #1705, #1712, #1714 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1710 `phone <- (addr<=13, name<=1) [RHS<=4]` | #1699, #1700, #1702, #1703, #1704, #1706, #1720, #1721 | condizione ridondante × 8 |
| RHS=phone, soglia 4 | #1707 `phone <- (addr<=14, city<=4, name<=2) [RHS<=4]` | #1717, #1719, #1723 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 4 | #1709 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1711, #1718, #1722 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1715 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1713, #1724, #1726 | condizione ridondante × 3 |
| RHS=phone, soglia 3 | #1727 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1749 `phone <- (addr<=0, name<=0) [RHS<=2]` | #1730, #1731, #1732, #1733, #1734, #1736, #1737, #1741, #1756, #1761, #1762 | condizione ridondante × 11 |
| RHS=phone, soglia 2 | #1742 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1751 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #1754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1755 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #1757, #1759, #1760 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1769 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #1764, #1765, #1770, #1771, #1772, #1773, #1774, #1775, #1776, #1784, #1785 | condizione ridondante × 11 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1791 `type <- (addr<=1, city<=4, class<=1) [RHS<=14]` | #1793, #1806, #1807, #1808, #1809, #1810, #1811, #1824, #1827 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1792 `type <- (addr<=2, city<=4, class<=0) [RHS<=14]` | #1794, #1796, #1797, #1798, #1799, #1814, #1825, #1826 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1830 `type <- (city<=4, class<=15, name<=5, phone<=4) [RHS<=14]` | #1800, #1802, #1835, #1836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1803 `type <- (city<=4, class<=10, name<=3) [RHS<=14]` | #1834 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1805 `type <- (city<=4, class<=0, name<=11) [RHS<=14]` | #1829, #1831, #1832, #1833, #1837, #1838 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1816 `type <- (addr<=5, city<=4, class<=15, name<=6) [RHS<=14]` | #1817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1818 `type <- (addr<=9, city<=4, class<=2, name<=9) [RHS<=14]` | #1819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1821 `type <- (addr<=9, city<=4, class<=3, name<=7) [RHS<=14]` | #1822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1842 `type <- (addr<=10, city<=4, name<=5, phone<=4) [RHS<=14]` | #1841, #1843 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 6 | #1854 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1855 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1861 `class <- (addr<=2, phone<=1, type<=8) [RHS<=2]` | #1862 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1863 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1866 `class <- (name<=3, phone<=3, type<=10) [RHS<=1]` | #1884 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1874 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1867, #1878, #1881, #1882, #1883 | condizione ridondante × 5 |
| RHS=class, soglia 1 | #1873 `class <- (city<=6, name<=10, phone<=1, type<=5) [RHS<=1]` | #1879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1917 `class <- (addr<=13, name<=1) [RHS<=0]` | #1885, #1886, #1887, #1911, #1912, #1913, #1915, #1918, #1926 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=class, soglia 0 | #1919 `class <- (addr<=3, name<=3) [RHS<=0]` | #1888, #1889, #1914 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=class, soglia 0 | #1890 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1893, #1894, #1898, #1902, #1903, #1921, #1934, #1936, #1937, #1938, #1942, #1943 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1891 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1897, #1924, #1925 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1892 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #1901, #1906, #1909, #1910, #1927, #1928, #1930, #1931, #1932, #1933, #1940, #1941, #1946, #1947, #1949, #1950, #1951, #1954, #1955, #1956, #1957, #1960 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1929 `class <- (addr<=15, name<=2, phone<=5, type<=9) [RHS<=0]` | #1904, #1905, #1952, #1959 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1916 `class <- (addr<=14, city<=4, name<=2) [RHS<=0]` | #1907, #1958 | condizione ridondante × 2 |
| RHS=class, soglia 0 | #1920 `class <- (city<=10, name<=3, phone<=3, type<=10) [RHS<=0]` | #1923, #1953 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 821 | `phone <- (city<=15) [RHS<=12]` | 28789 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 18809 |

Copertura: Cov(A→B) = 61.20%, Cov(B→A) = 98.33%; il minimo è 61.20%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1344 regole riduce il termine quadratico di circa **2.1 volte** ((1961/1344)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 158 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_155_3/soglia_15/rfd_potate_restaurant_155_3_soglia_15.csv`
