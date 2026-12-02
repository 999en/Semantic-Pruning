# Potatura semantica delle RFD — restaurant_206_4, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_206_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1166 |
| RFD rimosse | 795 |
| Riduzione | 40.5% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1166 |
| Cluster con più di una RFD | 374 |
| Cluster da una sola RFD | 792 |
| RFD con donor set vuoto (non fuse) | 13 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.83x |

## Lettura del risultato

La riduzione è 40.5% (795 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 374 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 4 regole; rappresentante scelta: #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1063 | `phone <- (addr<=9, class<=11, name<=12, type<=5) [RHS<=9]` | 4 | 21 | 0.4037 | 0.1304 | sbilanciata (somma distanze 0.4037 contro 0.2609) |
| 1068 | `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | 4 | 23 | 0.2609 | 0.0000 | **rappresentante** |
| 1105 | `phone <- (addr<=9, city<=11, class<=15, name<=11, type<=5) [RHS<=9]` | 5 | 23 | 0.2609 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1105 ha 5 attributi LHS contro 4 di #1068, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=2. Cluster di 7 regole; rappresentante scelta: #1755 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1755 | `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | 3 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 1756 | `phone <- (addr<=13, name<=1, type<=9) [RHS<=2]` | 3 | 5 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 1758 | `phone <- (addr<=13, name<=2, type<=6) [RHS<=2]` | 3 | 4 | 1.0000 | 0.2000 | sbilanciata (somma distanze 1.0000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1755 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1758 (1.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 14 | #43 `city <- (addr<=15, class<=15, type<=1) [RHS<=14]` | #32 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #71 `city <- (addr<=15, class<=15, name<=15, type<=1) [RHS<=13]` | #134 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #72 `city <- (addr<=13, class<=15, name<=15, type<=3) [RHS<=13]` | #75 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #74 `city <- (addr<=15, class<=7, name<=13, type<=15) [RHS<=13]` | #79 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #82 `city <- (addr<=14, name<=7, phone<=10, type<=5) [RHS<=13]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #91 `city <- (class<=11, name<=9, type<=3) [RHS<=13]` | #160 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #102 `city <- (addr<=15, class<=9, type<=3) [RHS<=13]` | #100, #132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #112 `city <- (class<=14, name<=6, phone<=7) [RHS<=13]` | #156 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #117 `city <- (class<=7, name<=8, phone<=7) [RHS<=13]` | #162 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #127 `city <- (addr<=14, class<=15, phone<=7, type<=3) [RHS<=13]` | #128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #158 `city <- (class<=14, name<=7, phone<=8, type<=7) [RHS<=13]` | #159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #163 `city <- (class<=7, name<=9, phone<=8, type<=9) [RHS<=13]` | #164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #168 `city <- (addr<=14, name<=15, phone<=4) [RHS<=12]` | #252 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #170 `city <- (addr<=6, name<=8, phone<=6) [RHS<=12]` | #171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #175 `city <- (addr<=15, class<=6, name<=6, type<=7) [RHS<=12]` | #176, #287 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #178 `city <- (addr<=15, class<=7, name<=10, type<=4) [RHS<=12]` | #183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #179 `city <- (addr<=15, class<=7, name<=9, type<=4) [RHS<=12]` | #293 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #299 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #182 `city <- (addr<=12, class<=15, name<=10, type<=3) [RHS<=12]` | #300 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #222 `city <- (addr<=8, class<=2, name<=10) [RHS<=12]` | #187 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #188 `city <- (addr<=15, class<=2, name<=15, phone<=6) [RHS<=12]` | #197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #218 `city <- (addr<=12, class<=15, name<=6) [RHS<=12]` | #190 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #198 `city <- (addr<=15, class<=2, name<=10, phone<=7) [RHS<=12]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #205 `city <- (addr<=13, class<=7, name<=8, phone<=7) [RHS<=12]` | #288 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #207 `city <- (class<=2, name<=6) [RHS<=12]` | #208 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #214 `city <- (addr<=6, name<=7) [RHS<=12]` | #335 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #238 `city <- (addr<=15, name<=13, phone<=6, type<=1) [RHS<=12]` | #255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #251 `city <- (addr<=14, name<=14, phone<=5, type<=4) [RHS<=12]` | #243, #250 | sbilanciata × 2 |
| RHS=city, soglia 12 | #244 `city <- (addr<=11, name<=14, phone<=6, type<=3) [RHS<=12]` | #268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #253 `city <- (addr<=15, name<=14, phone<=5, type<=3) [RHS<=12]` | #269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #258 `city <- (addr<=12, name<=8, phone<=10, type<=1) [RHS<=12]` | #260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #262 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #334 `city <- (addr<=12, name<=7, type<=1) [RHS<=12]` | #270 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #314 `city <- (addr<=8, class<=15, phone<=6) [RHS<=12]` | #279 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #289 `city <- (addr<=15, class<=13, name<=7, phone<=7, type<=9) [RHS<=12]` | #290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #311 `city <- (addr<=12, class<=15, phone<=5) [RHS<=12]` | #312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #317 `city <- (addr<=14, phone<=5, type<=4) [RHS<=12]` | #320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #339 `city <- (addr<=11, class<=15, name<=10, type<=3) [RHS<=11]` | #340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #441 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #343 `city <- (addr<=11, class<=15, name<=5, type<=9) [RHS<=11]` | #426, #431 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #344 `city <- (addr<=12, class<=15, name<=6, type<=6) [RHS<=11]` | #433, #462 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #347 `city <- (addr<=10, class<=15, name<=6, type<=9) [RHS<=11]` | #423 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #351 `city <- (addr<=14, class<=7, name<=10, type<=4) [RHS<=11]` | #353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #352 `city <- (addr<=15, class<=8, name<=10, type<=2) [RHS<=11]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #355 `city <- (addr<=14, class<=14, name<=10, type<=1) [RHS<=11]` | #437 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #356 `city <- (addr<=14, class<=8, name<=7, type<=5) [RHS<=11]` | #359, #451, #513 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 11 | #360 `city <- (addr<=8, class<=1, name<=15, type<=9) [RHS<=11]` | #367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #364 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #368 `city <- (addr<=15, class<=6, name<=12, type<=2) [RHS<=11]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #369 `city <- (addr<=8, class<=2, name<=9, type<=9) [RHS<=11]` | #455 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #372 `city <- (addr<=15, class<=15, name<=8, type<=1) [RHS<=11]` | #460 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #374 `city <- (addr<=12, class<=14, name<=10, type<=3) [RHS<=11]` | #404, #421, #461 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #382 `city <- (name<=13, phone<=2, type<=9) [RHS<=11]` | #376, #383, #468 | sbilanciata × 3 |
| RHS=city, soglia 11 | #390 `city <- (addr<=11, class<=15, phone<=6, type<=3) [RHS<=11]` | #394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #473 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #393 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #479 `city <- (addr<=5, class<=15, type<=9) [RHS<=11]` | #397 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #408 `city <- (addr<=15, class<=15, name<=10, phone<=5, type<=9) [RHS<=11]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #409 `city <- (addr<=9, class<=15, name<=11, phone<=6, type<=9) [RHS<=11]` | #457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #410 `city <- (addr<=15, class<=15, name<=12, phone<=4, type<=9) [RHS<=11]` | #413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #411 `city <- (addr<=15, class<=15, name<=11, phone<=5, type<=6) [RHS<=11]` | #420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #412 `city <- (addr<=15, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #417 `city <- (addr<=13, class<=11, name<=8, phone<=6, type<=9) [RHS<=11]` | #430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #424 `city <- (addr<=12, class<=11, name<=6, phone<=9, type<=9) [RHS<=11]` | #440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #425 `city <- (addr<=15, class<=6, name<=6, phone<=9, type<=7) [RHS<=11]` | #442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #435 `city <- (addr<=14, class<=7, name<=13, phone<=6, type<=4) [RHS<=11]` | #436, #449 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #444 `city <- (addr<=12, class<=7, name<=10, phone<=7, type<=5) [RHS<=11]` | #447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #465 `city <- (class<=13, name<=5, type<=5) [RHS<=11]` | #463, #547 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #464 `city <- (class<=15, name<=4, type<=9) [RHS<=11]` | #559 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #469 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #470, #471 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #483 `city <- (addr<=5, phone<=6, type<=4) [RHS<=11]` | #534 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #487 `city <- (addr<=8, phone<=4, type<=8) [RHS<=11]` | #540 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #489 `city <- (addr<=2, phone<=6, type<=8) [RHS<=11]` | #531 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #491 `city <- (addr<=13, name<=2, type<=9) [RHS<=11]` | #510 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #492 `city <- (addr<=15, name<=2, type<=8) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #494 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #495 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #512 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #497 `city <- (addr<=7, name<=3, type<=9) [RHS<=11]` | #496, #528 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #506 `city <- (addr<=12, name<=8, phone<=4, type<=9) [RHS<=11]` | #508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #511 `city <- (addr<=4, name<=7, phone<=9, type<=8) [RHS<=11]` | #521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #514 `city <- (addr<=12, name<=6, phone<=5, type<=5) [RHS<=11]` | #524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #515 `city <- (addr<=15, name<=10, phone<=4, type<=5) [RHS<=11]` | #537, #538 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #517 `city <- (addr<=12, name<=8, phone<=5, type<=2) [RHS<=11]` | #518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #522 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #548 `city <- (class<=11, name<=6, phone<=7, type<=6) [RHS<=11]` | #552, #554 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #549 `city <- (class<=13, name<=5, phone<=7, type<=9) [RHS<=11]` | #553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #579 `city <- (name<=2, phone<=6, type<=6) [RHS<=10]` | #560, #561, #563, #657 | condizione ridondante × 4 |
| RHS=city, soglia 10 | #562 `city <- (addr<=10, class<=8, name<=10, type<=4) [RHS<=10]` | #602 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #564 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #566, #594, #597 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #567 `city <- (addr<=7, class<=15, name<=9, type<=6) [RHS<=10]` | #603 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #570 `city <- (addr<=6, class<=15, name<=15, type<=5) [RHS<=10]` | #577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #571 `city <- (addr<=10, class<=15, name<=6, type<=6) [RHS<=10]` | #572, #600, #601 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #609 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #574 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #576 `city <- (addr<=8, class<=2, name<=9, type<=6) [RHS<=10]` | #578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #583 `city <- (name<=13, phone<=2, type<=6) [RHS<=10]` | #591, #605 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #586 `city <- (addr<=10, class<=2, phone<=6, type<=6) [RHS<=10]` | #587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #606 `city <- (class<=15, name<=2, type<=6) [RHS<=10]` | #633, #634 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #617 `city <- (addr<=2, phone<=5, type<=6) [RHS<=10]` | #638 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #625 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #629, #645 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #627 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #647 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #628 `city <- (addr<=5, name<=6, type<=6) [RHS<=10]` | #649 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #678 `city <- (addr<=14, name<=1, type<=6) [RHS<=9]` | #661, #662, #663, #666, #667, #688 | condizione ridondante × 6 |
| RHS=city, soglia 9 | #676 `city <- (addr<=3, phone<=5, type<=5) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #673 `city <- (addr<=5, phone<=5, type<=4) [RHS<=9]` | #681 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #675 `city <- (addr<=3, phone<=6, type<=3) [RHS<=9]` | #682, #684, #685 | condizione ridondante × 3 |
| RHS=city, soglia 8 | #689 `city <- (addr<=14, class<=1, name<=7, type<=5) [RHS<=8]` | #691, #692 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #721 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #695, #697, #698, #701, #707, #710, #711, #718, #722, #726, #728, #735, #748, #794, #795, #814 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 5 | #696 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #700, #751, #754, #769 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #699 `city <- (addr<=9, class<=15, name<=8, type<=4) [RHS<=5]` | #752 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #702 `city <- (addr<=9, class<=14, name<=9, type<=1) [RHS<=5]` | #766 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #704 `city <- (addr<=9, class<=6, name<=15, type<=3) [RHS<=5]` | #703, #716 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #708 `city <- (addr<=9, class<=3, name<=15, type<=4) [RHS<=5]` | #705, #717 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #706 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #709, #720 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #784 `city <- (addr<=6, class<=13, type<=4) [RHS<=5]` | #713 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #781 `city <- (addr<=7, class<=6, type<=4) [RHS<=5]` | #714, #715, #755 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #725 `city <- (name<=9, phone<=3, type<=1) [RHS<=5]` | #729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #732 `city <- (addr<=12, class<=13, phone<=5, type<=4) [RHS<=5]` | #742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #738 `city <- (addr<=7, class<=14, phone<=6, type<=5) [RHS<=5]` | #756, #757 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #739 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #780 `city <- (addr<=12, class<=1, type<=2) [RHS<=5]` | #741 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #771 `city <- (class<=15, name<=2, type<=5) [RHS<=5]` | #749, #750, #761, #763, #764, #765, #767, #772, #776, #778, #787, #789, #790, #791, #792, #799, #805, #808, #818 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=city, soglia 5 | #758 `city <- (addr<=15, class<=10, name<=13, phone<=5, type<=1) [RHS<=5]` | #759, #768 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #760 `city <- (addr<=13, class<=15, name<=13, phone<=5, type<=1) [RHS<=5]` | #762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #773 `city <- (class<=15, name<=1, type<=6) [RHS<=5]` | #785, #798, #803, #806, #815 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #788 `city <- (addr<=4, name<=8, type<=5) [RHS<=5]` | #793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #807 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #846 `phone <- (addr<=13, type<=1) [RHS<=11]` | #839 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #866 `phone <- (addr<=15, city<=8, name<=6, type<=6) [RHS<=11]` | #872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #879 `phone <- (addr<=13, class<=12, name<=14, type<=6) [RHS<=10]` | #881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #893 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #889, #983 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #890 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #896 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #996 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #897 `phone <- (addr<=13, city<=5, name<=6) [RHS<=10]` | #999 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #898 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #899 `phone <- (addr<=14, city<=4, name<=9) [RHS<=10]` | #998 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #930 `phone <- (addr<=12, name<=2) [RHS<=10]` | #900 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #902 `phone <- (addr<=9, city<=9, name<=6) [RHS<=10]` | #903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #904 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #914 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #915 `phone <- (addr<=8, city<=7, type<=6) [RHS<=10]` | #988 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #918 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #1011 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #972, #973 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #937 `phone <- (addr<=14, class<=11, type<=6) [RHS<=10]` | #938 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #960 `phone <- (addr<=13, name<=4, type<=5) [RHS<=10]` | #961 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #1014 `phone <- (addr<=12, city<=9, name<=8, type<=2) [RHS<=10]` | #977, #1007 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #978 `phone <- (addr<=13, city<=11, name<=5, type<=5) [RHS<=10]` | #1003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #985 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #992 `phone <- (addr<=15, city<=5, name<=10, type<=3) [RHS<=10]` | #1006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #993 `phone <- (addr<=15, city<=5, name<=9, type<=4) [RHS<=10]` | #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #997 `phone <- (addr<=14, city<=5, name<=7, type<=7) [RHS<=10]` | #1008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1017 `phone <- (addr<=15, city<=9, class<=2, type<=6) [RHS<=9]` | #1019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1124 `phone <- (addr<=13, class<=1, type<=8) [RHS<=9]` | #1018 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1020 `phone <- (addr<=15, city<=10, class<=2, type<=5) [RHS<=9]` | #1094 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1133 `phone <- (addr<=7, class<=15, type<=6) [RHS<=9]` | #1021 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1052 `phone <- (addr<=15, class<=3, name<=15, type<=4) [RHS<=9]` | #1022, #1047 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1024 `phone <- (addr<=15, city<=10, class<=1, type<=6) [RHS<=9]` | #1054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1025 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1026 `phone <- (addr<=9, city<=7, class<=12, type<=8) [RHS<=9]` | #1032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1036 `phone <- (addr<=7, city<=7, class<=15) [RHS<=9]` | #1027 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1134 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #1028, #1135 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1131 `phone <- (addr<=15, class<=3, type<=2) [RHS<=9]` | #1029 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1033 `phone <- (addr<=12, city<=4, class<=2) [RHS<=9]` | #1037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1041 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #1046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1043, #1064, #1097, #1102 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1045 `phone <- (addr<=13, class<=3, name<=11, type<=6) [RHS<=9]` | #1103 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1048 `phone <- (addr<=15, class<=2, name<=13, type<=6) [RHS<=9]` | #1093 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1049 `phone <- (addr<=9, class<=15, name<=14, type<=4) [RHS<=9]` | #1050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1130 `phone <- (addr<=9, class<=11, type<=4) [RHS<=9]` | #1051, #1128 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1053 `phone <- (addr<=12, class<=2, name<=14, type<=8) [RHS<=9]` | #1099 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #1091 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1057 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #1058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1059 `phone <- (addr<=9, class<=7, name<=13, type<=8) [RHS<=9]` | #1061, #1070, #1092 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1060 `phone <- (addr<=8, class<=7, name<=15, type<=8) [RHS<=9]` | #1095 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1137 `phone <- (addr<=9, class<=5, type<=8) [RHS<=9]` | #1062 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1063, #1069, #1105 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1066 `phone <- (addr<=7, class<=15, name<=12, type<=8) [RHS<=9]` | #1067, #1096 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1080 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #1083, #1182 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1081 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1085 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #1084, #1087, #1167, #1172, #1178 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1116, #1141 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1098 `phone <- (addr<=15, city<=7, class<=2, name<=15, type<=8) [RHS<=9]` | #1100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1106 `phone <- (addr<=15, city<=4, class<=2, name<=15) [RHS<=9]` | #1109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1147 `phone <- (addr<=14, class<=2, name<=8) [RHS<=9]` | #1107 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1153 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #1108 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1111 `phone <- (addr<=14, city<=9, class<=2, name<=9) [RHS<=9]` | #1112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1145 `phone <- (addr<=13, class<=1, name<=11) [RHS<=9]` | #1113 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1122 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1125 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #1127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1132 `phone <- (addr<=13, class<=2, type<=4) [RHS<=9]` | #1126, #1139 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1149 `phone <- (addr<=15, class<=3, name<=5) [RHS<=9]` | #1150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1155 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #1175, #1180, #1183 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1159 `phone <- (addr<=12, name<=3, type<=4) [RHS<=9]` | #1168 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1164 `phone <- (addr<=14, city<=4, name<=4, type<=12) [RHS<=9]` | #1171, #1176, #1179 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1165 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #1181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1169 `phone <- (addr<=9, city<=11, name<=4, type<=5) [RHS<=9]` | #1170, #1177 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1173 `phone <- (addr<=12, city<=9, name<=3, type<=6) [RHS<=9]` | #1174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1375 `phone <- (addr<=4, class<=2) [RHS<=8]` | #1187, #1361, #1362, #1363 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1368 `phone <- (addr<=12, class<=2, type<=3) [RHS<=8]` | #1188, #1191, #1227, #1328 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1364 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #1189, #1195, #1202, #1241, #1366, #1371 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1365 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #1190, #1196, #1229 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1192 `phone <- (addr<=13, city<=4, class<=1, type<=8) [RHS<=8]` | #1290 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1367 `phone <- (addr<=13, class<=1, type<=4) [RHS<=8]` | #1194 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1198 `phone <- (addr<=7, city<=4, class<=12) [RHS<=8]` | #1197 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1199 `phone <- (addr<=10, class<=2, name<=13, type<=5) [RHS<=8]` | #1204, #1219 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1215 `phone <- (addr<=8, class<=1, name<=14, type<=8) [RHS<=8]` | #1200, #1281 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1201 `phone <- (addr<=12, class<=3, name<=14, type<=4) [RHS<=8]` | #1239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1203 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #1226, #1307 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1207 `phone <- (addr<=9, class<=15, name<=10, type<=4) [RHS<=8]` | #1245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1208 `phone <- (addr<=7, class<=15, name<=14, type<=5) [RHS<=8]` | #1292, #1332 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1211 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #1317, #1318 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1213 `phone <- (addr<=7, class<=7, name<=14, type<=7) [RHS<=8]` | #1279 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1214 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #1221, #1243 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1216 `phone <- (addr<=14, class<=1, name<=9, type<=6) [RHS<=8]` | #1222, #1423 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1217 `phone <- (addr<=9, class<=13, name<=7, type<=9) [RHS<=8]` | #1233, #1234, #1313, #1325 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1218 `phone <- (addr<=7, class<=6, name<=14, type<=9) [RHS<=8]` | #1238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1376 `phone <- (addr<=14, class<=3, name<=5) [RHS<=8]` | #1220, #1242, #1248, #1260, #1287, #1320, #1351, #1354 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1223 `phone <- (addr<=8, class<=15, name<=14, type<=3) [RHS<=8]` | #1330 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1224 `phone <- (addr<=14, class<=2, name<=8, type<=6) [RHS<=8]` | #1231, #1286, #1299, #1327, #1416, #1420 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1247 `phone <- (addr<=14, class<=3, name<=8, type<=4) [RHS<=8]` | #1225, #1334 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1380 `phone <- (addr<=10, class<=12, name<=4) [RHS<=8]` | #1228 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1369 `phone <- (addr<=12, class<=3, type<=2) [RHS<=8]` | #1230 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1232 `phone <- (addr<=9, class<=15, name<=6, type<=9) [RHS<=8]` | #1312 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1235 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #1314 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | #1240, #1315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1246 `phone <- (addr<=13, class<=3, name<=8, type<=7) [RHS<=8]` | #1302 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1373 `phone <- (city<=4, name<=3) [RHS<=8]` | #1251 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1252 `phone <- (city<=9, name<=0, type<=11) [RHS<=8]` | #1395, #1410, #1415 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1253, #1254, #1265, #1266, #1269, #1272, #1372, #1374 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=phone, soglia 8 | #1257 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #1424 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1258 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #1339, #1348 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1259 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #1342, #1417 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1267 `phone <- (addr<=9, city<=9, name<=3) [RHS<=8]` | #1264, #1268, #1400, #1405, #1408 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1409 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1333 `phone <- (addr<=13, city<=6, class<=1, name<=11, type<=10) [RHS<=8]` | #1274, #1338 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1304 `phone <- (addr<=12, city<=7, class<=3, name<=10, type<=8) [RHS<=8]` | #1275, #1309, #1335 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1276 `phone <- (addr<=10, city<=11, class<=2, name<=11, type<=10) [RHS<=8]` | #1277, #1322, #1324 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1294 `phone <- (addr<=9, city<=11, class<=15, name<=13, type<=4) [RHS<=8]` | #1278, #1329 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1280 `phone <- (addr<=10, city<=12, class<=2, name<=14, type<=8) [RHS<=8]` | #1288, #1297, #1323 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1295 `phone <- (addr<=9, city<=9, class<=14, name<=13, type<=5) [RHS<=8]` | #1282, #1291, #1293, #1301, #1326, #1331 | sbilanciata × 6 |
| RHS=phone, soglia 8 | #1284 `phone <- (addr<=13, city<=9, class<=1, name<=14, type<=7) [RHS<=8]` | #1283, #1285, #1289 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1296 `phone <- (addr<=12, city<=8, class<=2, name<=12, type<=7) [RHS<=8]` | #1303, #1305, #1310, #1336, #1337 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1298 `phone <- (addr<=12, city<=8, class<=3, name<=13, type<=6) [RHS<=8]` | #1311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1306 `phone <- (addr<=13, city<=11, class<=1, name<=10, type<=7) [RHS<=8]` | #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1316 `phone <- (addr<=8, city<=9, class<=8, name<=14, type<=8) [RHS<=8]` | #1321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1341 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #1347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1379 `phone <- (addr<=9, class<=15, name<=4) [RHS<=8]` | #1343 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1385 `phone <- (addr<=5, class<=14, name<=12) [RHS<=8]` | #1349 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1352 `phone <- (addr<=7, city<=4, class<=15, name<=14) [RHS<=8]` | #1353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1356 `phone <- (addr<=2, name<=7) [RHS<=8]` | #1391 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1359 `phone <- (addr<=6, name<=3) [RHS<=8]` | #1381 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1377 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #1390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1389 `phone <- (addr<=6, class<=5, name<=14) [RHS<=8]` | #1386, #1387, #1388 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #1392 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #1401, #1412, #1414 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1393 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #1398, #1404 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1394 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #1402, #1411 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1397 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #1399, #1403, #1413 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1406 `phone <- (addr<=11, city<=11, name<=3, type<=2) [RHS<=8]` | #1407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1425 `phone <- (city<=4, class<=2, name<=6, type<=7) [RHS<=7]` | #1438, #1525 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1426 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #1427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1428 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #1429, #1451, #1469, #1470, #1538 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1433 `phone <- (city<=6, class<=15, name<=4, type<=5) [RHS<=7]` | #1430, #1434 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1435 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #1431, #1436, #1437 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1450 `phone <- (addr<=14, class<=3, name<=7, type<=4) [RHS<=7]` | #1432, #1446, #1495, #1497, #1498, #1499, #1522, #1536, #1539, #1540 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=phone, soglia 7 | #1440 `phone <- (addr<=4, city<=4, class<=1) [RHS<=7]` | #1550 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1560 `phone <- (addr<=5, class<=3, type<=4) [RHS<=7]` | #1442, #1443, #1479, #1480 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #1444 `phone <- (addr<=10, class<=2, name<=14, type<=4) [RHS<=7]` | #1493, #1537 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1445 `phone <- (addr<=8, class<=1, name<=14, type<=5) [RHS<=7]` | #1447, #1494, #1524 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1448 `phone <- (addr<=12, class<=3, name<=6, type<=5) [RHS<=7]` | #1449, #1454, #1478, #1496, #1502 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1559 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #1452, #1477, #1558, #1562, #1563 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1453 `phone <- (addr<=13, class<=1, name<=10, type<=3) [RHS<=7]` | #1492, #1500, #1501, #1523 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #1455 `phone <- (addr<=7, class<=3, name<=14, type<=4) [RHS<=7]` | #1456, #1474, #1507, #1532 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1457 `phone <- (addr<=5, class<=15, name<=8, type<=4) [RHS<=7]` | #1508 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1458 `phone <- (addr<=4, class<=8, name<=14, type<=5) [RHS<=7]` | #1468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1467 `phone <- (addr<=7, class<=12, name<=13, type<=1) [RHS<=7]` | #1459, #1517, #1518, #1519, #1530, #1531 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1460 `phone <- (addr<=7, class<=6, name<=13, type<=4) [RHS<=7]` | #1512, #1533 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1461 `phone <- (addr<=9, class<=15, name<=4, type<=5) [RHS<=7]` | #1472, #1529 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1462 `phone <- (addr<=6, class<=15, name<=6, type<=5) [RHS<=7]` | #1515 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1463 `phone <- (addr<=8, class<=15, name<=8, type<=2) [RHS<=7]` | #1465, #1509 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1464 `phone <- (addr<=8, class<=14, name<=6, type<=5) [RHS<=7]` | #1476, #1510, #1514, #1520 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1466 `phone <- (addr<=4, class<=15, name<=14, type<=4) [RHS<=7]` | #1516 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1569 `phone <- (addr<=9, class<=15, name<=3) [RHS<=7]` | #1471, #1542, #1543 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1473 `phone <- (addr<=8, class<=8, name<=13, type<=1) [RHS<=7]` | #1506 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1571 `phone <- (addr<=2, class<=15, name<=8) [RHS<=7]` | #1481 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1486 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #1541 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1555 `phone <- (addr<=5, name<=3) [RHS<=7]` | #1487, #1570 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1489 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #1573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1581 `phone <- (class<=0) [RHS<=7]` | #1491 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1503 `phone <- (addr<=7, city<=4, class<=3, name<=14, type<=6) [RHS<=7]` | #1513, #1534 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1505 `phone <- (addr<=4, city<=4, class<=8, name<=14, type<=7) [RHS<=7]` | #1521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1511 `phone <- (addr<=5, city<=4, class<=8, name<=8, type<=7) [RHS<=7]` | #1528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1580 `phone <- (addr<=4, city<=4, class<=4, type<=6) [RHS<=7]` | #1526 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1544 `phone <- (addr<=15, city<=4, class<=15, name<=4) [RHS<=7]` | #1548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1546 `phone <- (addr<=3, city<=4, class<=6, name<=14) [RHS<=7]` | #1552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1547 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #1549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1554 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1574, #1583 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1564 `phone <- (city<=6, name<=1) [RHS<=7]` | #1556, #1565 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1557 `phone <- (addr<=2, class<=15, type<=10) [RHS<=7]` | #1561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1566 `phone <- (city<=7, name<=0) [RHS<=7]` | #1578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1567 `phone <- (addr<=2, class<=2) [RHS<=7]` | #1572 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1632 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1584, #1629 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1635 `phone <- (addr<=2, class<=15, name<=6) [RHS<=6]` | #1585, #1613, #1626, #1627 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 6 | #1591 `phone <- (addr<=9, class<=3, name<=5, type<=4) [RHS<=6]` | #1587, #1596, #1602, #1608, #1612, #1621, #1622 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1588 `phone <- (addr<=5, class<=7, name<=9, type<=1) [RHS<=6]` | #1600, #1601, #1603, #1609, #1610, #1616, #1617, #1618, #1620 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 6 | #1589 `phone <- (addr<=3, class<=4, name<=12, type<=2) [RHS<=6]` | #1595, #1597, #1599, #1615, #1619, #1623, #1624, #1625 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 6 | #1590 `phone <- (addr<=14, class<=3, name<=4, type<=4) [RHS<=6]` | #1592, #1611 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1594 `phone <- (addr<=14, class<=11, name<=3, type<=4) [RHS<=6]` | #1614 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1630 `phone <- (addr<=2, class<=15, type<=2) [RHS<=6]` | #1598 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1631 `phone <- (city<=4, name<=1) [RHS<=6]` | #1605, #1606 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1633 `phone <- (addr<=1, class<=7, name<=15) [RHS<=6]` | #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1684 `phone <- (addr<=1, class<=15, type<=6) [RHS<=5]` | #1639 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1685 `phone <- (addr<=2, class<=10, type<=2) [RHS<=5]` | #1640, #1641, #1643, #1644, #1648, #1649, #1650, #1651, #1652, #1654, #1655, #1656, #1657, #1659, #1661, #1662, #1663, #1664, #1666, #1668, #1669, #1677, #1678, #1693 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1689 `phone <- (addr<=1, class<=11, name<=11) [RHS<=5]` | #1642, #1688 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 5 | #1645 `phone <- (addr<=5, class<=15, name<=4, type<=2) [RHS<=5]` | #1646, #1653, #1660, #1674, #1676 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1647 `phone <- (addr<=10, class<=11, name<=3, type<=4) [RHS<=5]` | #1658, #1672, #1673, #1675 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1665 `phone <- (addr<=1, class<=7, name<=14, type<=7) [RHS<=5]` | #1667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1682 `phone <- (addr<=0, name<=6) [RHS<=5]` | #1670 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1671, #1690 | condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1686 `phone <- (addr<=0, class<=11, type<=10) [RHS<=5]` | #1683, #1687, #1695 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1696 `phone <- (city<=8, class<=5, name<=3, type<=1) [RHS<=5]` | #1697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1698 `phone <- (city<=4, class<=0) [RHS<=4]` | #1699, #1700, #1716, #1717, #1718, #1722, #1723 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=phone, soglia 4 | #1719 `phone <- (addr<=0, class<=5, name<=15) [RHS<=4]` | #1702, #1703, #1704 | condizione ridondante × 3 |
| RHS=phone, soglia 4 | #1705 `phone <- (city<=6, name<=0, type<=10) [RHS<=4]` | #1712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1709 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1706, #1707, #1710, #1711, #1714, #1720, #1721 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 4 | #1715 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1713, #1724, #1726 | condizione ridondante × 3 |
| RHS=phone, soglia 3 | #1727 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1748 `phone <- (class<=15, name<=2, type<=5) [RHS<=2]` | #1729, #1735, #1739, #1740, #1743, #1744, #1745, #1752 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1732 `phone <- (addr<=0, class<=10, name<=15, type<=8) [RHS<=2]` | #1730, #1733 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1742 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1731, #1737, #1754, #1761 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1746 `phone <- (class<=0, type<=9) [RHS<=2]` | #1734, #1736, #1751 | condizione ridondante × 3 |
| RHS=phone, soglia 2 | #1750 `phone <- (addr<=1, class<=10, type<=5) [RHS<=2]` | #1738, #1753 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1755 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #1741, #1756, #1757, #1758, #1759, #1760 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 2 | #1747 `phone <- (class<=15, name<=0, type<=9) [RHS<=2]` | #1762 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1763 `phone <- (addr<=1, city<=4, class<=10, type<=5) [RHS<=1]` | #1767, #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1781 `phone <- (city<=4, class<=0, type<=9) [RHS<=1]` | #1764, #1774, #1775 | condizione ridondante × 3 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1765, #1771, #1776, #1784, #1785 | condizione ridondante × 5 |
| RHS=phone, soglia 1 | #1766 `phone <- (addr<=0, city<=4, class<=15, type<=2) [RHS<=1]` | #1778, #1779, #1780, #1782, #1783 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 1 | #1772 `phone <- (addr<=0, city<=4, class<=10, name<=15, type<=8) [RHS<=1]` | #1773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 15 | #1787 `type <- (addr<=2, city<=4, class<=15, phone<=2) [RHS<=15]` | #1786 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1791 `type <- (addr<=1, city<=4, class<=1) [RHS<=14]` | #1792, #1794, #1797, #1798, #1799, #1805, #1806, #1807, #1808, #1810, #1811, #1824, #1825, #1826, #1827, #1837, #1838 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1816 `type <- (addr<=5, city<=4, class<=15, name<=6) [RHS<=14]` | #1795, #1817 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1812 `type <- (addr<=7, city<=4, name<=4) [RHS<=14]` | #1815 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1829 `type <- (city<=4, name<=7, phone<=2) [RHS<=14]` | #1840 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1835 `type <- (city<=4, class<=3, name<=7, phone<=4) [RHS<=14]` | #1836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1841 `type <- (addr<=12, city<=4, name<=7, phone<=3) [RHS<=14]` | #1842, #1844 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 11 | #1853 `class <- (addr<=13, name<=12, phone<=2, type<=2) [RHS<=11]` | #1851 | condizione ridondante × 1 |
| RHS=class, soglia 6 | #1854 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1855 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1863 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1865 `class <- (name<=15, phone<=1, type<=2) [RHS<=1]` | #1869, #1875, #1876 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1866 `class <- (name<=3, phone<=3, type<=10) [RHS<=1]` | #1878, #1884 | condizione ridondante × 2 |
| RHS=class, soglia 1 | #1874 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1867, #1880, #1881, #1883 | condizione ridondante × 4 |
| RHS=class, soglia 0 | #1885 `class <- (addr<=15, name<=1, phone<=7) [RHS<=0]` | #1887, #1889 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=class, soglia 0 | #1917 `class <- (addr<=13, name<=1) [RHS<=0]` | #1886, #1888, #1915, #1918, #1919 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=class, soglia 0 | #1890 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1893, #1894, #1903, #1921, #1936 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1891 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1892, #1897, #1920, #1923, #1924, #1925 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1895 `class <- (name<=4, phone<=3, type<=3) [RHS<=0]` | #1922, #1935 | condizione ridondante × 2 |
| RHS=class, soglia 0 | #1934 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #1898, #1902, #1937, #1938, #1942, #1943 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1939 `class <- (addr<=6, name<=9, phone<=3, type<=3) [RHS<=0]` | #1899, #1945 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1916 `class <- (addr<=14, city<=4, name<=2) [RHS<=0]` | #1900, #1907, #1958 | condizione ridondante × 3 |
| RHS=class, soglia 0 | #1940 `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]` | #1901, #1947, #1948, #1949 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=class, soglia 0 | #1927 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1904, #1905, #1906, #1909, #1928, #1929, #1930, #1931, #1932, #1933, #1946, #1950, #1952, #1953, #1959, #1960 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=class, soglia 0 | #1941 `class <- (addr<=7, name<=10, phone<=2, type<=6) [RHS<=0]` | #1910, #1951, #1954, #1955, #1956, #1957 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=class, soglia 0 | #1926 `class <- (city<=6, name<=0) [RHS<=0]` | #1911, #1912, #1913, #1914 | sbilanciata × 4 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 820 | `phone <- (type<=15) [RHS<=12]` | 31081 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 23728 |

Copertura: Cov(A→B) = 62.55%, Cov(B→A) = 93.11%; il minimo è 62.55%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1166 regole riduce il termine quadratico di circa **2.8 volte** ((1961/1166)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 13 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_206_4/soglia_15/rfd_potate_restaurant_206_4_soglia_15.csv`
