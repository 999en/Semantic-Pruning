# Potatura semantica delle RFD — restaurant_1037_2, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_1037_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 882 |
| RFD rimosse | 380 |
| Riduzione | 30.1% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 882 |
| Cluster con più di una RFD | 200 |
| Cluster da una sola RFD | 682 |
| RFD con donor set vuoto (non fuse) | 104 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.05x |

## Lettura del risultato

La riduzione è 30.1% (380 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 200 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 2 regole; rappresentante scelta: #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 746 | `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | 4 | 34 | 0.0000 | 0.0000 | **rappresentante** |
| 805 | `phone <- (addr<=6, city<=11, class<=8, name<=12, type<=9) [RHS<=8]` | 5 | 17 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #805 ha 5 attributi LHS contro 4 di #746, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 11 regole; rappresentante scelta: #1235 `class <- (city<=6, name<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1221 | `class <- (name<=0, phone<=6) [RHS<=0]` | 2 | 20 | 0.6000 | 0.0000 | sbilanciata (somma distanze 0.6000 contro 0.1818) |
| 1222 | `class <- (name<=1, phone<=4) [RHS<=0]` | 2 | 20 | 0.6000 | 0.0000 | sbilanciata (somma distanze 0.6000 contro 0.1818) |
| 1235 | `class <- (city<=6, name<=0) [RHS<=0]` | 2 | 11 | 0.1818 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1235 ha la somma di distanze minima (0.1818). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1221 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #18 `city <- (addr<=12, class<=2, name<=10, phone<=7) [RHS<=12]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #42 `city <- (addr<=6, class<=10) [RHS<=12]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #44 `city <- (class<=5, name<=9, phone<=5) [RHS<=12]` | #45 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #120 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #67 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #75 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #92 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #82 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #183 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #125 `city <- (addr<=12, class<=12, name<=7, type<=5) [RHS<=11]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #129 `city <- (addr<=10, class<=12, name<=6, type<=9) [RHS<=11]` | #176, #177 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #132 `city <- (addr<=8, class<=1, name<=12, type<=9) [RHS<=11]` | #174 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #133 `city <- (addr<=7, class<=12, name<=10, type<=9) [RHS<=11]` | #191 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #136 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #137 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #148 `city <- (name<=2, phone<=6, type<=9) [RHS<=11]` | #142, #199, #203, #226 | sbilanciata × 4 |
| RHS=city, soglia 11 | #152 `city <- (addr<=12, class<=12, phone<=4, type<=9) [RHS<=11]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #154 `city <- (addr<=12, class<=4, phone<=5, type<=9) [RHS<=11]` | #186 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #204 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #158 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #209 `city <- (addr<=9, class<=6, type<=3) [RHS<=11]` | #160 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #211 `city <- (addr<=6, class<=10, type<=9) [RHS<=11]` | #161 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #172 `city <- (addr<=12, class<=7, name<=8, phone<=7, type<=9) [RHS<=11]` | #175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #185 `city <- (addr<=9, class<=6, name<=11, phone<=7, type<=5) [RHS<=11]` | #190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #195 `city <- (class<=12, name<=5, type<=5) [RHS<=11]` | #267 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #196 `city <- (class<=12, name<=4, type<=9) [RHS<=11]` | #275 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #201 `city <- (class<=3, name<=6, type<=7) [RHS<=11]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #207 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #217 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #222 `city <- (addr<=6, name<=4, type<=9) [RHS<=11]` | #239 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #223 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #224 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #225 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #227, #248, #249 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #241 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #247 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #266 `city <- (class<=12, name<=5, phone<=7, type<=9) [RHS<=11]` | #272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #296 `city <- (name<=2, phone<=6, type<=6) [RHS<=10]` | #280, #323, #337 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 10 | #281 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #311 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #282 `city <- (addr<=7, class<=12, name<=10, type<=5) [RHS<=10]` | #320 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #283 `city <- (addr<=9, class<=12, name<=9, type<=4) [RHS<=10]` | #314 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #284 `city <- (addr<=7, class<=12, name<=9, type<=6) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #286 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #287 `city <- (addr<=10, class<=12, name<=6, type<=6) [RHS<=10]` | #318 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #288 `city <- (addr<=9, class<=12, name<=7, type<=6) [RHS<=10]` | #319 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #289 `city <- (addr<=10, class<=3, name<=7, type<=6) [RHS<=10]` | #295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #329 `city <- (addr<=8, class<=1, type<=6) [RHS<=10]` | #308 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #322 `city <- (class<=1, name<=3, type<=6) [RHS<=10]` | #361 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #324 `city <- (class<=12, name<=2, type<=6) [RHS<=10]` | #343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #328 `city <- (addr<=12, class<=0, type<=6) [RHS<=10]` | #360 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #341 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #345 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #342 `city <- (addr<=6, name<=4, type<=6) [RHS<=10]` | #358 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #391 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #438 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #393 `city <- (addr<=9, class<=12, name<=9, type<=1) [RHS<=5]` | #442 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #394 `city <- (addr<=9, class<=12, name<=8, type<=4) [RHS<=5]` | #439 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #396 `city <- (addr<=9, class<=6, name<=12, type<=3) [RHS<=5]` | #440 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #398 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #404 `city <- (addr<=9, class<=6, name<=11, type<=4) [RHS<=5]` | #443 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #409 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #410, #413, #457 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 5 | #416 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #446, #461 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #419 `city <- (addr<=12, class<=12, phone<=4, type<=5) [RHS<=5]` | #432 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #420 `city <- (addr<=12, class<=12, phone<=5, type<=4) [RHS<=5]` | #421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #450 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #426 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #451 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #427 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #433 `city <- (addr<=12, class<=12, name<=11, phone<=5, type<=4) [RHS<=5]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #460 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #468, #472 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #475 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #479 `city <- (class<=12, name<=6, phone<=5, type<=5) [RHS<=5]` | #481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #513 `phone <- (addr<=10, name<=8) [RHS<=11]` | #498 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #510 `phone <- (addr<=12, type<=1) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #538 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #541 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #543, #548 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #542 `phone <- (addr<=12, city<=5, name<=6) [RHS<=10]` | #546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #547 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #598 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #556 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #577 `phone <- (addr<=10, class<=10) [RHS<=10]` | #573 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #599 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #602 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #607 `phone <- (addr<=12, city<=5, name<=12, type<=3) [RHS<=10]` | #616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #620 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #621 `phone <- (addr<=9, city<=7, class<=12, type<=8) [RHS<=9]` | #623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #629 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #624 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #633 `phone <- (addr<=12, class<=3, name<=9, type<=8) [RHS<=9]` | #631, #666, #671 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #661 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #638 `phone <- (addr<=8, class<=9, name<=12, type<=8) [RHS<=9]` | #662 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #639 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #643 `phone <- (addr<=8, class<=12, name<=12, type<=5) [RHS<=9]` | #641, #642, #668 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #664 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #656, #714 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #655 `phone <- (addr<=11, city<=9, name<=3) [RHS<=9]` | #722 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #658 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #657, #660 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #665 `phone <- (addr<=12, city<=9, class<=3, name<=12, type<=8) [RHS<=9]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #676, #697 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #706 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #674 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #687 `phone <- (addr<=8, class<=12, type<=4) [RHS<=9]` | #689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #690 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #707 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #725 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #715 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #717, #718, #724 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 9 | #723 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #716, #720 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #719 `phone <- (addr<=12, city<=7, name<=4, type<=9) [RHS<=9]` | #721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #836 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #729, #731, #841 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #838 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #730, #734 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #752 `phone <- (addr<=9, class<=4, name<=12, type<=5) [RHS<=8]` | #737, #821 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #738 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #756, #881, #884 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #741 `phone <- (addr<=9, class<=12, name<=10, type<=4) [RHS<=8]` | #819 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #742 `phone <- (addr<=7, class<=12, name<=12, type<=5) [RHS<=8]` | #786, #816, #817, #818 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #747, #787, #807, #808 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #805 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #748 `phone <- (addr<=12, class<=1, name<=9, type<=7) [RHS<=8]` | #753, #754, #798 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #749 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #782 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #814 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #751 `phone <- (addr<=7, class<=6, name<=12, type<=9) [RHS<=8]` | #810 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #851 `phone <- (addr<=12, class<=12, name<=3) [RHS<=8]` | #755, #852, #853 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #757 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #804 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #758 `phone <- (addr<=12, class<=3, name<=7, type<=9) [RHS<=8]` | #809 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #759 `phone <- (addr<=8, class<=2, name<=11, type<=10) [RHS<=8]` | #784, #813, #820 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #760 `phone <- (addr<=12, class<=3, name<=8, type<=7) [RHS<=8]` | #795, #797, #801, #815 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #847 `phone <- (city<=7, name<=1) [RHS<=8]` | #764, #765, #766, #768 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #769 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #824 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #770 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #876 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #771 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #877 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #773 `phone <- (city<=8, class<=12, name<=3) [RHS<=8]` | #777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #778 `phone <- (addr<=9, city<=9, name<=3) [RHS<=8]` | #779, #872 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #785 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #803, #811 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #788 `phone <- (addr<=11, city<=12, class<=1, name<=12, type<=7) [RHS<=8]` | #789, #792, #793 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #861 `phone <- (addr<=2, name<=12, type<=5) [RHS<=8]` | #790 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #802 `phone <- (addr<=11, city<=10, class<=3, name<=12, type<=7) [RHS<=8]` | #791, #812 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #823 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #794 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #829 `phone <- (addr<=11, city<=4, class<=3, name<=11) [RHS<=8]` | #796 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #799 `phone <- (addr<=11, city<=11, class<=1, name<=11, type<=7) [RHS<=8]` | #800, #822 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #855 `phone <- (addr<=6, class<=5, name<=12) [RHS<=8]` | #830 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #859, #863 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #850 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #858 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #865, #873, #875 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #860 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #870 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #862 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #864, #867, #874 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #866 `phone <- (addr<=12, city<=9, name<=3, type<=2) [RHS<=8]` | #869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #888 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #892, #911, #913 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #895 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #897, #908 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #900 `phone <- (addr<=4, city<=4, class<=1) [RHS<=7]` | #979, #1005, #1007 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #902 `phone <- (addr<=8, class<=2, name<=10, type<=5) [RHS<=7]` | #940, #968 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #904 `phone <- (addr<=10, class<=2, name<=12, type<=4) [RHS<=7]` | #905, #907, #922, #939, #941, #966 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #989 `phone <- (addr<=4, class<=2, type<=5) [RHS<=7]` | #906, #909, #910, #942, #987, #990 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #912 `phone <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=7]` | #967 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #914 `phone <- (addr<=5, class<=12, name<=8, type<=4) [RHS<=7]` | #928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #917 `phone <- (addr<=7, class<=12, name<=12, type<=1) [RHS<=7]` | #954, #955, #964 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #918 `phone <- (addr<=8, class<=12, name<=6, type<=5) [RHS<=7]` | #927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #919 `phone <- (addr<=3, class<=12, name<=12, type<=5) [RHS<=7]` | #920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #996 `phone <- (addr<=9, class<=12, name<=3) [RHS<=7]` | #921, #973, #997 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #924 `phone <- (addr<=8, class<=8, name<=12, type<=1) [RHS<=7]` | #947, #956, #965 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #993 `phone <- (city<=7, name<=0) [RHS<=7]` | #930, #931 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #991 `phone <- (city<=6, name<=1) [RHS<=7]` | #932, #934 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #933 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #972 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #944 `phone <- (addr<=7, city<=4, class<=4, name<=12, type<=6) [RHS<=7]` | #971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #945 `phone <- (addr<=9, city<=4, class<=8, name<=8, type<=5) [RHS<=7]` | #953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #946 `phone <- (addr<=4, city<=4, class<=8, name<=12, type<=7) [RHS<=7]` | #949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #978 `phone <- (addr<=7, city<=4, class<=1, name<=8) [RHS<=7]` | #952, #959, #960, #969 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #975 `phone <- (addr<=3, city<=4, class<=12, name<=11) [RHS<=7]` | #958 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #977 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #963 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #982 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1008 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #999 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #986 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1010 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #1029, #1030, #1032, #1034, #1035, #1038, #1039, #1041, #1043, #1044 | condizione ridondante × 10 |
| RHS=phone, soglia 6 | #1014 `phone <- (addr<=12, class<=3, name<=4, type<=4) [RHS<=6]` | #1015, #1016, #1018, #1020 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 6 | #1027 `phone <- (addr<=12, city<=7, name<=2) [RHS<=6]` | #1028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1045 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1051 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1101 `phone <- (addr<=0, city<=5, class<=11) [RHS<=5]` | #1054 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1093 `phone <- (addr<=0, class<=11, type<=10) [RHS<=5]` | #1057, #1090, #1091, #1094 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1087 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1060, #1061, #1062, #1063, #1069, #1075, #1076, #1078 | condizione ridondante × 8 |
| RHS=phone, soglia 5 | #1095 `phone <- (addr<=2, class<=12, name<=5) [RHS<=5]` | #1077 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1089, #1098, #1100 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1096 `phone <- (addr<=1, class<=11, name<=11) [RHS<=5]` | #1097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1105 `phone <- (addr<=1, class<=3, name<=12, type<=12) [RHS<=4]` | #1106, #1108 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 4 | #1114 `phone <- (addr<=9, name<=2) [RHS<=4]` | #1112, #1113, #1125 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1116 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1120 `phone <- (addr<=1, class<=1, name<=12) [RHS<=4]` | #1121, #1123, #1124 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1127 `phone <- (addr<=0, city<=5, class<=5) [RHS<=4]` | #1126 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1146 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #1131, #1132, #1133, #1148 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1143 `phone <- (class<=12, name<=2, type<=5) [RHS<=2]` | #1134, #1135, #1136, #1145 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1150 `phone <- (addr<=12, name<=2, type<=7) [RHS<=2]` | #1138, #1142, #1152 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1144 `phone <- (addr<=0, name<=0) [RHS<=2]` | #1149, #1151 | condizione ridondante × 2 |
| RHS=class, soglia 11 | #1177 `class <- (addr<=12, name<=12, phone<=2, type<=2) [RHS<=11]` | #1178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 6 | #1179 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1180 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1185 `class <- (addr<=2, phone<=1, type<=8) [RHS<=2]` | #1186 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1188 `class <- (name<=12, phone<=1, type<=2) [RHS<=1]` | #1191, #1192, #1195, #1197, #1198, #1199, #1200 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1189 `class <- (name<=3, phone<=3, type<=10) [RHS<=1]` | #1190, #1201, #1202, #1203, #1204 | condizione ridondante × 5 |
| RHS=class, soglia 0 | #1235 `class <- (city<=6, name<=0) [RHS<=0]` | #1205, #1206, #1207, #1221, #1222, #1223, #1224, #1226, #1227, #1228 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=class, soglia 0 | #1208 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1211, #1212, #1213, #1216, #1217, #1219, #1230, #1231, #1238, #1239, #1240, #1241, #1242, #1243, #1246, #1247, #1248, #1249 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1209 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1215, #1218, #1220, #1229, #1232, #1233, #1234, #1236, #1237, #1244, #1250, #1251, #1252, #1253, #1254, #1255, #1256, #1257, #1258, #1259, #1260, #1261 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1210 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #1245 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 486 | `phone <- (type<=12) [RHS<=12]` | 72995 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 69188 |

Copertura: Cov(A→B) = 45.14%, Cov(B→A) = 88.39%; il minimo è 45.14%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 882 regole riduce il termine quadratico di circa **2.0 volte** ((1262/882)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 104 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_1037_2/soglia_12/rfd_potate_restaurant_1037_2_soglia_12.csv`
