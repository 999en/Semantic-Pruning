# Potatura semantica delle RFD — restaurant_259_2, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_259_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1238 |
| RFD rimosse | 723 |
| Riduzione | 36.9% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1238 |
| Cluster con più di una RFD | 358 |
| Cluster da una sola RFD | 880 |
| RFD con donor set vuoto (non fuse) | 27 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.51x |

## Lettura del risultato

La riduzione è 36.9% (723 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 358 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 5 regole; rappresentante scelta: #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1065 | `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | 4 | 90 | 0.5176 | 0.0000 | **rappresentante** |
| 1066 | `phone <- (addr<=7, class<=15, name<=12, type<=8) [RHS<=9]` | 4 | 98 | 0.5256 | 0.1735 | sbilanciata (somma distanze 0.5256 contro 0.5176) |
| 1104 | `phone <- (addr<=7, city<=11, class<=15, name<=10, type<=9) [RHS<=9]` | 5 | 64 | 0.5089 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1104 ha 5 attributi LHS contro 4 di #1065, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=7. Cluster di 10 regole; rappresentante scelta: #1426 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1426 | `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | 4 | 5 | 0.8000 | 0.0000 | **rappresentante** |
| 1427 | `phone <- (city<=8, class<=5, name<=4, type<=5) [RHS<=7]` | 4 | 5 | 0.8000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 1428 | `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | 4 | 4 | 1.6000 | 0.2000 | sbilanciata (somma distanze 1.6000 contro 0.8000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1426 ha la somma di distanze minima (0.8000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1428 (1.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 15 | #6 `city <- (class<=3, phone<=8, type<=10) [RHS<=15]` | #21 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 15 | #25 `city <- (class<=2, phone<=8) [RHS<=15]` | #27 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #122 `city <- (addr<=13, phone<=5) [RHS<=13]` | #65 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #72 `city <- (addr<=13, class<=15, name<=15, type<=3) [RHS<=13]` | #75 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #74 `city <- (addr<=15, class<=7, name<=13, type<=15) [RHS<=13]` | #79 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #139 `city <- (addr<=15, class<=14, phone<=6) [RHS<=13]` | #78 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #149 `city <- (addr<=14, phone<=7, type<=1) [RHS<=13]` | #81 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #91 `city <- (class<=11, name<=9, type<=3) [RHS<=13]` | #160 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #99 `city <- (addr<=8, name<=15) [RHS<=13]` | #120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #102 `city <- (addr<=15, class<=9, type<=3) [RHS<=13]` | #128, #132 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #105 `city <- (addr<=10, class<=10) [RHS<=13]` | #137 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #117 `city <- (class<=7, name<=8, phone<=7) [RHS<=13]` | #162 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #150 `city <- (addr<=9, phone<=8, type<=4) [RHS<=13]` | #155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #158 `city <- (class<=14, name<=7, phone<=8, type<=7) [RHS<=13]` | #159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #163 `city <- (class<=7, name<=9, phone<=8, type<=9) [RHS<=13]` | #164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #212 `city <- (addr<=7, name<=5) [RHS<=12]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #171 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #264 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #176 `city <- (addr<=13, class<=7, name<=6, type<=7) [RHS<=12]` | #287 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #178 `city <- (addr<=15, class<=7, name<=10, type<=4) [RHS<=12]` | #183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #179 `city <- (addr<=15, class<=7, name<=9, type<=4) [RHS<=12]` | #293 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #299 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #184 `city <- (phone<=3, type<=10) [RHS<=12]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #186 `city <- (addr<=9, class<=2, name<=14, phone<=7) [RHS<=12]` | #277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #304 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #187 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #305 `city <- (addr<=15, class<=2, phone<=6) [RHS<=12]` | #188, #197 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #220 `city <- (addr<=8, class<=1, name<=15) [RHS<=12]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #191 `city <- (addr<=11, class<=15, name<=7, phone<=7) [RHS<=12]` | #193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #196 `city <- (addr<=15, class<=15, name<=15, phone<=5) [RHS<=12]` | #280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #219 `city <- (addr<=9, class<=15, name<=7) [RHS<=12]` | #199 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #205 `city <- (addr<=13, class<=7, name<=8, phone<=7) [RHS<=12]` | #288 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #216 `city <- (addr<=12, class<=3, name<=7) [RHS<=12]` | #217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #224 `city <- (addr<=7, class<=1) [RHS<=12]` | #306 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #226 `city <- (addr<=6, class<=10) [RHS<=12]` | #307 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #233 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #239 `city <- (addr<=9, name<=8, phone<=7, type<=7) [RHS<=12]` | #256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #251 `city <- (addr<=14, name<=14, phone<=5, type<=4) [RHS<=12]` | #243, #250 | sbilanciata × 2 |
| RHS=city, soglia 12 | #244 `city <- (addr<=11, name<=14, phone<=6, type<=3) [RHS<=12]` | #268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #253 `city <- (addr<=15, name<=14, phone<=5, type<=3) [RHS<=12]` | #269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #262 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #336 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #270 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #278 `city <- (addr<=15, class<=13, phone<=6, type<=4) [RHS<=12]` | #281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #314 `city <- (addr<=8, class<=15, phone<=6) [RHS<=12]` | #279 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #311 `city <- (addr<=12, class<=15, phone<=5) [RHS<=12]` | #312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #374 `city <- (addr<=12, class<=14, name<=10, type<=3) [RHS<=11]` | #339, #340, #461 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #441 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #343 `city <- (addr<=11, class<=15, name<=5, type<=9) [RHS<=11]` | #345, #426 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #344 `city <- (addr<=12, class<=15, name<=6, type<=6) [RHS<=11]` | #431 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #347 `city <- (addr<=10, class<=15, name<=6, type<=9) [RHS<=11]` | #423, #424, #440 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #348 `city <- (addr<=15, class<=7, name<=6, type<=6) [RHS<=11]` | #442 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #473 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #350, #393 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #351 `city <- (addr<=14, class<=7, name<=10, type<=4) [RHS<=11]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #352 `city <- (addr<=15, class<=8, name<=10, type<=2) [RHS<=11]` | #373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #355 `city <- (addr<=14, class<=14, name<=10, type<=1) [RHS<=11]` | #404, #437 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #359 `city <- (addr<=15, class<=6, name<=7, type<=5) [RHS<=11]` | #356, #451 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #357 `city <- (addr<=12, class<=3, name<=7, type<=9) [RHS<=11]` | #358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #360, #367 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #361 `city <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=11]` | #453 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #364 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #365 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #368 `city <- (addr<=15, class<=6, name<=12, type<=2) [RHS<=11]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #372 `city <- (addr<=15, class<=15, name<=8, type<=1) [RHS<=11]` | #460 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #402 `city <- (name<=1, type<=9) [RHS<=11]` | #376, #383, #384, #385, #439, #468, #472, #491, #492, #496, #497, #503, #509, #516, #528 | condizione ridondante × 15 |
| RHS=city, soglia 11 | #389 `city <- (addr<=12, class<=4, phone<=5, type<=9) [RHS<=11]` | #412, #448 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #394 `city <- (addr<=12, class<=14, phone<=6, type<=3) [RHS<=11]` | #390, #398 | sbilanciata × 2 |
| RHS=city, soglia 11 | #392 `city <- (addr<=12, class<=2, phone<=6, type<=6) [RHS<=11]` | #450 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #420 `city <- (addr<=13, class<=15, name<=13, phone<=5, type<=6) [RHS<=11]` | #406, #411, #458 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #408 `city <- (addr<=15, class<=15, name<=10, phone<=5, type<=9) [RHS<=11]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #410 `city <- (addr<=15, class<=15, name<=12, phone<=4, type<=9) [RHS<=11]` | #413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #415 `city <- (addr<=11, class<=2, name<=15, phone<=6, type<=9) [RHS<=11]` | #416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #430 `city <- (addr<=12, class<=11, name<=8, phone<=6, type<=9) [RHS<=11]` | #417, #419 | sbilanciata × 2 |
| RHS=city, soglia 11 | #435 `city <- (addr<=14, class<=7, name<=13, phone<=6, type<=4) [RHS<=11]` | #436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #445 `city <- (addr<=15, class<=6, name<=10, phone<=6, type<=6) [RHS<=11]` | #454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #456 `city <- (addr<=12, class<=15, name<=13, phone<=6, type<=4) [RHS<=11]` | #459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #464 `city <- (class<=15, name<=4, type<=9) [RHS<=11]` | #559 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #465 `city <- (class<=13, name<=5, type<=5) [RHS<=11]` | #547 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #481 `city <- (addr<=8, phone<=5, type<=4) [RHS<=11]` | #539 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #482 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #519 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #487 `city <- (addr<=8, phone<=4, type<=8) [RHS<=11]` | #486, #540 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #489 `city <- (addr<=2, phone<=6, type<=8) [RHS<=11]` | #531 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #493 `city <- (addr<=6, name<=4, type<=9) [RHS<=11]` | #520 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #494 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #495 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #512 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #505 `city <- (addr<=15, name<=7, phone<=4, type<=9) [RHS<=11]` | #506, #508 | sbilanciata × 2 |
| RHS=city, soglia 11 | #510 `city <- (addr<=12, name<=4, phone<=5, type<=9) [RHS<=11]` | #529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #517 `city <- (addr<=12, name<=8, phone<=5, type<=2) [RHS<=11]` | #518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #522 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #527 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #537 `city <- (addr<=9, name<=12, phone<=4, type<=3) [RHS<=11]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #545 `city <- (class<=14, name<=6, phone<=6, type<=6) [RHS<=11]` | #550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #552 `city <- (class<=7, name<=6, phone<=8, type<=6) [RHS<=11]` | #548, #554 | sbilanciata × 2 |
| RHS=city, soglia 11 | #549 `city <- (class<=13, name<=5, phone<=7, type<=9) [RHS<=11]` | #553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #592 `city <- (name<=1, type<=6) [RHS<=10]` | #560, #563, #579, #587, #591, #604, #605, #606, #607, #612, #621, #627, #634, #647, #648 | condizione ridondante × 15 |
| RHS=city, soglia 10 | #583 `city <- (name<=13, phone<=2, type<=6) [RHS<=10]` | #561, #640 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #564 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #562, #594 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 10 | #566 `city <- (addr<=9, class<=15, name<=9, type<=4) [RHS<=10]` | #597 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #567 `city <- (addr<=7, class<=15, name<=9, type<=6) [RHS<=10]` | #603 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #569 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #576, #578 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 10 | #608 `city <- (addr<=6, class<=13, type<=5) [RHS<=10]` | #570 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #571 `city <- (addr<=10, class<=15, name<=6, type<=6) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #572 `city <- (addr<=9, class<=15, name<=7, type<=6) [RHS<=10]` | #601 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #574 `city <- (addr<=6, class<=2, name<=12, type<=6) [RHS<=10]` | #575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #609 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #617 `city <- (addr<=2, phone<=5, type<=6) [RHS<=10]` | #638 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #625 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #629, #643 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #626 `city <- (addr<=6, name<=4, type<=6) [RHS<=10]` | #633, #644, #651 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #653 `city <- (class<=1, name<=6, phone<=7, type<=6) [RHS<=10]` | #657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #663 `city <- (addr<=15, class<=1, name<=8, type<=4) [RHS<=9]` | #662, #666, #667 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=city, soglia 9 | #674 `city <- (addr<=12, phone<=3, type<=5) [RHS<=9]` | #683 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #675 `city <- (addr<=3, phone<=6, type<=3) [RHS<=9]` | #679, #682, #684, #685 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 9 | #681 `city <- (addr<=6, name<=15, phone<=5, type<=4) [RHS<=9]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #725 `city <- (name<=9, phone<=3, type<=1) [RHS<=5]` | #695, #701, #707, #710, #735, #771, #772, #776, #785, #787, #789, #798, #803, #805, #806, #815 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=city, soglia 5 | #696 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #751, #754 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #697 `city <- (addr<=12, class<=1, name<=10, type<=4) [RHS<=5]` | #711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #698 `city <- (addr<=14, class<=1, name<=13, type<=1) [RHS<=5]` | #718, #767 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #699 `city <- (addr<=9, class<=15, name<=8, type<=4) [RHS<=5]` | #752 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #702 `city <- (addr<=9, class<=14, name<=9, type<=1) [RHS<=5]` | #766 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #703 `city <- (addr<=9, class<=8, name<=10, type<=1) [RHS<=5]` | #714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #704 `city <- (addr<=9, class<=6, name<=15, type<=3) [RHS<=5]` | #755 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #706 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #708, #717, #739, #782 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 5 | #779 `city <- (addr<=10, class<=2, type<=2) [RHS<=5]` | #709 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #784 `city <- (addr<=6, class<=13, type<=4) [RHS<=5]` | #713, #775 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #781 `city <- (addr<=7, class<=6, type<=4) [RHS<=5]` | #715 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #719 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | #770 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #724 `city <- (name<=4, phone<=5, type<=4) [RHS<=5]` | #811, #816, #817 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #773 `city <- (class<=15, name<=1, type<=6) [RHS<=5]` | #728, #790, #794 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #732 `city <- (addr<=12, class<=13, phone<=5, type<=4) [RHS<=5]` | #736, #742, #760, #762 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #733 `city <- (addr<=10, class<=4, phone<=5, type<=5) [RHS<=5]` | #748 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #738 `city <- (addr<=7, class<=14, phone<=6, type<=5) [RHS<=5]` | #757 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #747 `city <- (addr<=12, class<=13, name<=11, phone<=5, type<=4) [RHS<=5]` | #758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #749 `city <- (addr<=13, class<=13, name<=6, phone<=5, type<=5) [RHS<=5]` | #764, #765 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #759 `city <- (addr<=15, class<=15, name<=10, phone<=5, type<=1) [RHS<=5]` | #750, #768 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #778 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #786 `city <- (addr<=3, name<=9, type<=4) [RHS<=5]` | #804 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #792 `city <- (addr<=6, name<=4, type<=5) [RHS<=5]` | #801 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #795 `city <- (addr<=15, name<=4, phone<=5, type<=5) [RHS<=5]` | #799, #808 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #807 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #881 `phone <- (addr<=14, class<=11, name<=13, type<=6) [RHS<=10]` | #878, #879 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #890 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #896 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #898 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #996 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #899 `phone <- (addr<=14, city<=4, name<=9) [RHS<=10]` | #998 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #904 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #914 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #915 `phone <- (addr<=8, city<=7, type<=6) [RHS<=10]` | #988 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #918 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #1011, #1012 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #939, #971 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #972 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #937 `phone <- (addr<=14, class<=11, type<=6) [RHS<=10]` | #938, #973 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #958 `phone <- (addr<=14, name<=3, type<=6) [RHS<=10]` | #965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #977 `phone <- (addr<=11, city<=11, name<=8, type<=2) [RHS<=10]` | #1014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #985 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1017 `phone <- (addr<=15, city<=9, class<=2, type<=6) [RHS<=9]` | #1019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1124 `phone <- (addr<=13, class<=1, type<=8) [RHS<=9]` | #1018 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1020 `phone <- (addr<=15, city<=10, class<=2, type<=5) [RHS<=9]` | #1023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1126 `phone <- (addr<=12, class<=3, type<=4) [RHS<=9]` | #1022 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1025, #1138 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1026 `phone <- (addr<=9, city<=7, class<=12, type<=8) [RHS<=9]` | #1027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1131 `phone <- (addr<=15, class<=3, type<=2) [RHS<=9]` | #1029, #1139 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1037 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #1030 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1125 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #1031 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1133 `phone <- (addr<=7, class<=15, type<=6) [RHS<=9]` | #1032 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1035 `phone <- (addr<=6, city<=9, class<=15) [RHS<=9]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1040 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #1090 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1041 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #1046, #1103 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1102 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1043 `phone <- (addr<=14, class<=2, name<=9, type<=9) [RHS<=9]` | #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1047 `phone <- (addr<=15, class<=3, name<=14, type<=4) [RHS<=9]` | #1052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1048 `phone <- (addr<=15, class<=2, name<=13, type<=6) [RHS<=9]` | #1093 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1050 `phone <- (addr<=8, class<=15, name<=15, type<=4) [RHS<=9]` | #1049, #1051 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #1091, #1092 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1056 `phone <- (addr<=8, class<=9, name<=12, type<=8) [RHS<=9]` | #1057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1059 `phone <- (addr<=9, class<=7, name<=13, type<=8) [RHS<=9]` | #1058, #1061 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1066, #1067, #1096, #1104 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1069, #1105 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1078 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1081 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1085 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #1087, #1172 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1141, #1161 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1117 `phone <- (addr<=2, type<=9) [RHS<=9]` | #1089 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1099 `phone <- (addr<=12, city<=9, class<=3, name<=14, type<=8) [RHS<=9]` | #1100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1148 `phone <- (addr<=12, class<=2, name<=9) [RHS<=9]` | #1111, #1112 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1145 `phone <- (addr<=13, class<=1, name<=11) [RHS<=9]` | #1113 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1162 `phone <- (class<=5, name<=4) [RHS<=9]` | #1120 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1122 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1128 `phone <- (addr<=8, class<=13, type<=4) [RHS<=9]` | #1130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1155 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #1169, #1170, #1177 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1159 `phone <- (addr<=12, name<=3, type<=4) [RHS<=9]` | #1160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1164 `phone <- (addr<=14, city<=4, name<=4, type<=12) [RHS<=9]` | #1171, #1175 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1165 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #1181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1167 `phone <- (addr<=9, city<=9, name<=5, type<=8) [RHS<=9]` | #1178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1173 `phone <- (addr<=12, city<=9, name<=3, type<=6) [RHS<=9]` | #1174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1176 `phone <- (addr<=13, city<=7, name<=4, type<=9) [RHS<=9]` | #1179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1362 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #1187, #1363 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1188 `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]` | #1190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1366 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #1189, #1194 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1368 `phone <- (addr<=12, class<=2, type<=3) [RHS<=8]` | #1191 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1371 `phone <- (addr<=7, class<=3, type<=5) [RHS<=8]` | #1195 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1365 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #1196 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1198 `phone <- (addr<=7, city<=4, class<=12) [RHS<=8]` | #1197 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1201 `phone <- (addr<=12, class<=3, name<=14, type<=4) [RHS<=8]` | #1229, #1239 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1202 `phone <- (addr<=10, class<=1, name<=14, type<=5) [RHS<=8]` | #1241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1204 `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | #1219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1208 `phone <- (addr<=7, class<=15, name<=14, type<=5) [RHS<=8]` | #1291, #1292, #1293, #1295, #1326 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #1209 `phone <- (addr<=9, class<=13, name<=14, type<=3) [RHS<=8]` | #1223, #1245 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1211 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #1317 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1212 `phone <- (addr<=6, class<=8, name<=14, type<=6) [RHS<=8]` | #1279 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1217 `phone <- (addr<=9, class<=13, name<=7, type<=9) [RHS<=8]` | #1233, #1313, #1325 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1218 `phone <- (addr<=7, class<=6, name<=14, type<=9) [RHS<=8]` | #1238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1220 `phone <- (addr<=13, class<=2, name<=7, type<=10) [RHS<=8]` | #1287 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1221 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #1335 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1222 `phone <- (addr<=13, class<=1, name<=9, type<=7) [RHS<=8]` | #1286 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1224 `phone <- (addr<=14, class<=2, name<=8, type<=6) [RHS<=8]` | #1299, #1327 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1369 `phone <- (addr<=12, class<=3, type<=2) [RHS<=8]` | #1230 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1232 `phone <- (addr<=9, class<=15, name<=6, type<=9) [RHS<=8]` | #1312 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1235 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #1314 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | #1240, #1315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1242 `phone <- (addr<=13, class<=3, name<=7, type<=9) [RHS<=8]` | #1320 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1243 `phone <- (addr<=8, class<=2, name<=11, type<=10) [RHS<=8]` | #1276, #1324 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1397 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #1247, #1334, #1403, #1413 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1377 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #1248, #1354 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1249 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #1256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1252 `phone <- (city<=9, name<=0, type<=11) [RHS<=8]` | #1253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1257 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #1421, #1424 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1258 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #1262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1259 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #1260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1374 `phone <- (city<=7, name<=1) [RHS<=8]` | #1261 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1264 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #1268, #1405 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1359 `phone <- (addr<=6, name<=3) [RHS<=8]` | #1267, #1381 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1269 `phone <- (addr<=15, city<=7, name<=2) [RHS<=8]` | #1272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1409 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1333 `phone <- (addr<=13, city<=6, class<=1, name<=11, type<=10) [RHS<=8]` | #1274, #1338 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1277 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #1275, #1309, #1310 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1294 `phone <- (addr<=9, city<=11, class<=15, name<=13, type<=4) [RHS<=8]` | #1278, #1329, #1330 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #1280 `phone <- (addr<=10, city<=12, class<=2, name<=14, type<=8) [RHS<=8]` | #1297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1283 `phone <- (addr<=13, city<=10, class<=1, name<=12, type<=7) [RHS<=8]` | #1281, #1285, #1307, #1308 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1331 `phone <- (addr<=9, city<=12, class<=15, name<=11, type<=5) [RHS<=8]` | #1282, #1332 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1284 `phone <- (addr<=13, city<=9, class<=1, name<=14, type<=7) [RHS<=8]` | #1289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1288 `phone <- (addr<=10, city<=8, class<=3, name<=14, type<=8) [RHS<=8]` | #1303, #1323 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1337 `phone <- (addr<=12, city<=7, class<=2, name<=12, type<=8) [RHS<=8]` | #1296, #1305 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1298 `phone <- (addr<=12, city<=8, class<=3, name<=13, type<=6) [RHS<=8]` | #1311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1340 `phone <- (addr<=13, city<=4, class<=3, name<=8) [RHS<=8]` | #1302 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1316 `phone <- (addr<=8, city<=9, class<=8, name<=14, type<=8) [RHS<=8]` | #1321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1347 `phone <- (addr<=11, city<=4, class<=3, name<=11) [RHS<=8]` | #1322 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1341 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #1336 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1390 `phone <- (addr<=9, class<=5, name<=6) [RHS<=8]` | #1339, #1348 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1385 `phone <- (addr<=5, class<=14, name<=12) [RHS<=8]` | #1349 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1389 `phone <- (addr<=6, class<=5, name<=14) [RHS<=8]` | #1350, #1386 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1376 `phone <- (addr<=14, class<=3, name<=5) [RHS<=8]` | #1351 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1352 `phone <- (addr<=7, city<=4, class<=15, name<=14) [RHS<=8]` | #1353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1398 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1379 `phone <- (addr<=9, class<=15, name<=4) [RHS<=8]` | #1380, #1382 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1392 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #1401 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1393 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #1404, #1411 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1394 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #1402, #1406, #1407 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1395 `phone <- (addr<=14, name<=1, type<=9) [RHS<=8]` | #1415 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1400 `phone <- (addr<=15, city<=5, name<=3, type<=9) [RHS<=8]` | #1408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1412 `phone <- (addr<=9, city<=11, name<=5, type<=1) [RHS<=8]` | #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1416 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #1417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1426 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #1427, #1428, #1432, #1433, #1434, #1435, #1436, #1437, #1438 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 4 |
| RHS=phone, soglia 7 | #1488 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #1431 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1443 `phone <- (addr<=6, class<=3, name<=14, type<=5) [RHS<=7]` | #1455, #1479, #1480, #1534 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1445 `phone <- (addr<=8, class<=1, name<=14, type<=5) [RHS<=7]` | #1447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1576 `phone <- (addr<=4, name<=4, type<=5) [RHS<=7]` | #1446, #1448, #1449, #1461, #1462, #1464, #1472, #1476, #1495, #1496, #1497, #1499, #1529, #1539, #1540 | condizione ridondante × 15 |
| RHS=phone, soglia 7 | #1575 `phone <- (addr<=2, name<=7, type<=2) [RHS<=7]` | #1450, #1452, #1454, #1469, #1482 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #1451 `phone <- (addr<=13, class<=1, name<=9, type<=4) [RHS<=7]` | #1453, #1470 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1458 `phone <- (addr<=4, class<=8, name<=14, type<=5) [RHS<=7]` | #1477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1459 `phone <- (addr<=6, class<=12, name<=13, type<=2) [RHS<=7]` | #1467, #1519, #1530, #1531 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1460 `phone <- (addr<=7, class<=6, name<=13, type<=4) [RHS<=7]` | #1512, #1533 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1463 `phone <- (addr<=8, class<=15, name<=8, type<=2) [RHS<=7]` | #1498 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1466 `phone <- (addr<=4, class<=15, name<=14, type<=4) [RHS<=7]` | #1516 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1573 `phone <- (addr<=6, name<=3, type<=11) [RHS<=7]` | #1471 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1473 `phone <- (addr<=8, class<=8, name<=13, type<=1) [RHS<=7]` | #1506 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1474 `phone <- (addr<=8, class<=4, name<=13, type<=3) [RHS<=7]` | #1532 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1566 `phone <- (city<=7, name<=0) [RHS<=7]` | #1485, #1487, #1564, #1578 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1492 `phone <- (addr<=11, city<=12, class<=1, name<=11, type<=5) [RHS<=7]` | #1494, #1524 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1493 `phone <- (addr<=10, city<=12, class<=2, name<=14, type<=5) [RHS<=7]` | #1537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1500 `phone <- (addr<=13, city<=4, class<=1, name<=9, type<=5) [RHS<=7]` | #1502, #1520, #1522, #1536 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 7 | #1503 `phone <- (addr<=7, city<=4, class<=3, name<=14, type<=6) [RHS<=7]` | #1526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1582 `phone <- (addr<=2, city<=4, name<=7, type<=5) [RHS<=7]` | #1508, #1510, #1523, #1538 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #1514 `phone <- (addr<=9, city<=4, class<=14, name<=7, type<=4) [RHS<=7]` | #1515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1541 `phone <- (addr<=15, city<=4, class<=1, name<=6) [RHS<=7]` | #1525 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1547 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #1528 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1555 `phone <- (addr<=5, name<=3) [RHS<=7]` | #1542, #1543, #1569, #1570 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #1544 `phone <- (addr<=15, city<=4, class<=15, name<=4) [RHS<=7]` | #1548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1546 `phone <- (addr<=3, city<=4, class<=6, name<=14) [RHS<=7]` | #1552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1557 `phone <- (addr<=2, class<=15, type<=10) [RHS<=7]` | #1561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1559 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #1560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1579 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #1580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1632 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1584, #1629 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1587 `phone <- (addr<=14, class<=3, name<=5, type<=3) [RHS<=6]` | #1590, #1591, #1592, #1596, #1600, #1601, #1602, #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1588 `phone <- (addr<=5, class<=7, name<=9, type<=1) [RHS<=6]` | #1603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1630 `phone <- (addr<=2, class<=15, type<=2) [RHS<=6]` | #1589, #1597, #1598 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1593 `phone <- (addr<=14, class<=15, name<=3, type<=2) [RHS<=6]` | #1594, #1614 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1599 `phone <- (addr<=4, class<=3, name<=12, type<=2) [RHS<=6]` | #1595, #1625 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1605 `phone <- (addr<=13, city<=7, name<=2) [RHS<=6]` | #1606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1626 `phone <- (addr<=2, city<=4, class<=10, name<=7) [RHS<=6]` | #1607, #1613, #1627 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1608 `phone <- (addr<=15, city<=4, class<=3, name<=5, type<=3) [RHS<=6]` | #1609, #1611, #1616, #1617, #1620, #1622 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=phone, soglia 6 | #1610 `phone <- (addr<=5, city<=4, class<=7, name<=9, type<=1) [RHS<=6]` | #1618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1619 `phone <- (addr<=3, city<=4, class<=4, name<=12, type<=2) [RHS<=6]` | #1623, #1624 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #1633 `phone <- (addr<=1, class<=7, name<=15) [RHS<=6]` | #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1683 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1639, #1684, #1686, #1687 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1693 `phone <- (addr<=2, name<=5, type<=2) [RHS<=5]` | #1640, #1641, #1643, #1645, #1646, #1648, #1649, #1650, #1651, #1652, #1653, #1654, #1655, #1656, #1657, #1659, #1660, #1661, #1662, #1663, #1664, #1666, #1668, #1669, #1674, #1678 | condizione ridondante × 26 |
| RHS=phone, soglia 5 | #1685 `phone <- (addr<=2, class<=10, type<=2) [RHS<=5]` | #1644 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1647 `phone <- (addr<=10, class<=11, name<=3, type<=4) [RHS<=5]` | #1658, #1672, #1696 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1694 `phone <- (addr<=0, name<=9, type<=9) [RHS<=5]` | #1667, #1673, #1697 | condizione ridondante × 3 |
| RHS=phone, soglia 5 | #1692 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #1677 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1679 `phone <- (class<=15, name<=2, type<=10) [RHS<=5]` | #1690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1689 `phone <- (addr<=1, class<=11, name<=11) [RHS<=5]` | #1691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1699 `phone <- (addr<=1, class<=3, name<=14, type<=15) [RHS<=4]` | #1700, #1702, #1703, #1704 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=phone, soglia 4 | #1705 `phone <- (city<=6, name<=0, type<=10) [RHS<=4]` | #1712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1706 `phone <- (addr<=15, city<=8, name<=1) [RHS<=4]` | #1720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1710 `phone <- (addr<=13, name<=1) [RHS<=4]` | #1709, #1711, #1721 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1715 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1713, #1724, #1726 | condizione ridondante × 3 |
| RHS=phone, soglia 4 | #1717 `phone <- (addr<=1, class<=1, name<=15) [RHS<=4]` | #1718, #1719, #1723 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 3 | #1727 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1729 `phone <- (city<=8, class<=4, name<=3, type<=1) [RHS<=2]` | #1735, #1739, #1740, #1744, #1760 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1730 `phone <- (addr<=1, class<=3, name<=15, type<=9) [RHS<=2]` | #1731, #1732, #1733, #1734, #1737 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 2 | #1736 `phone <- (addr<=1, class<=15, name<=10, type<=9) [RHS<=2]` | #1743, #1745 | condizione ridondante × 2 |
| RHS=phone, soglia 2 | #1756 `phone <- (addr<=13, name<=1, type<=9) [RHS<=2]` | #1741, #1755, #1759, #1761, #1762 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1742 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1752 `phone <- (addr<=0, class<=15, type<=2) [RHS<=2]` | #1750, #1753 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1751 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #1754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1763 `phone <- (addr<=1, city<=4, class<=10, type<=5) [RHS<=1]` | #1766, #1767 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 1 | #1764 `phone <- (addr<=1, city<=4, class<=1, type<=8) [RHS<=1]` | #1765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1770 `phone <- (addr<=1, city<=4, class<=3, name<=15, type<=9) [RHS<=1]` | #1771, #1772, #1773, #1774, #1776, #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=phone, soglia 1 | #1784 `phone <- (addr<=3, city<=4, name<=3, type<=9) [RHS<=1]` | #1785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1791 `type <- (addr<=1, city<=4, class<=1) [RHS<=14]` | #1792, #1794, #1797, #1798, #1799, #1802, #1806, #1807, #1808, #1809, #1810, #1811, #1825, #1826, #1827 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1803 `type <- (city<=4, class<=10, name<=3) [RHS<=14]` | #1829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1805 `type <- (city<=4, class<=0, name<=11) [RHS<=14]` | #1832, #1833, #1835, #1836, #1837, #1838 | condizione ridondante × 6 |
| RHS=type, soglia 14 | #1816 `type <- (addr<=5, city<=4, class<=15, name<=6) [RHS<=14]` | #1817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1818 `type <- (addr<=9, city<=4, class<=2, name<=9) [RHS<=14]` | #1820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1819 `type <- (addr<=7, city<=4, class<=2, name<=10) [RHS<=14]` | #1822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1830 `type <- (city<=4, class<=15, name<=5, phone<=4) [RHS<=14]` | #1834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1842 `type <- (addr<=10, city<=4, name<=5, phone<=4) [RHS<=14]` | #1843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 11 | #1852 `class <- (addr<=3, name<=9, phone<=4, type<=4) [RHS<=11]` | #1851, #1853 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 6 | #1854 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1855 | condizione ridondante × 1 |
| RHS=class, soglia 4 | #1856 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #1857 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1858 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #1862 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1863 `class <- (addr<=15, name<=2, phone<=5) [RHS<=1]` | #1865, #1869, #1873, #1875, #1876, #1877, #1878, #1879, #1884 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 1 | #1874 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1867, #1880, #1881, #1882, #1883 | condizione ridondante × 5 |
| RHS=class, soglia 0 | #1885 `class <- (addr<=15, name<=1, phone<=7) [RHS<=0]` | #1886, #1887, #1888, #1889, #1890, #1892, #1893, #1894, #1895, #1897, #1898, #1899, #1902, #1903, #1904, #1905, #1906, #1909, #1915, #1921, #1925, #1928, #1930, #1932, #1934, #1936, #1938, #1942, #1944, #1946, #1950, #1952, #1954, #1959, #1960 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=class, soglia 0 | #1891 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1924 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1940 `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]` | #1901, #1910, #1941, #1948, #1949, #1955, #1956, #1957 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1911 `class <- (name<=0, phone<=6) [RHS<=0]` | #1912, #1913, #1914, #1926 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=class, soglia 0 | #1917 `class <- (addr<=13, name<=1) [RHS<=0]` | #1918, #1919, #1922, #1927, #1929, #1931, #1933, #1935, #1937, #1939, #1943, #1945, #1947, #1951, #1953 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1920 `class <- (city<=10, name<=3, phone<=3, type<=10) [RHS<=0]` | #1923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 821 | `phone <- (city<=15) [RHS<=12]` | 52603 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 41274 |

Copertura: Cov(A→B) = 65.21%, Cov(B→A) = 99.92%; il minimo è 65.21%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1238 regole riduce il termine quadratico di circa **2.5 volte** ((1961/1238)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 27 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_259_2/soglia_15/rfd_potate_restaurant_259_2_soglia_15.csv`
