# Potatura semantica delle RFD — restaurant_1555_3, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_1555_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 844 |
| RFD rimosse | 418 |
| Riduzione | 33.1% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 844 |
| Cluster con più di una RFD | 203 |
| Cluster da una sola RFD | 641 |
| RFD con donor set vuoto (non fuse) | 177 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.24x |

## Lettura del risultato

La riduzione è 33.1% (418 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 203 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 2 regole; rappresentante scelta: #696 `phone <- (city<=5, name<=3) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 645 | `phone <- (city<=6, name<=3, type<=11) [RHS<=9]` | 3 | 15 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 696 | `phone <- (city<=5, name<=3) [RHS<=9]` | 2 | 40 | 0.0000 | 0.0000 | **rappresentante** |

La regola #645 ha 3 attributi LHS contro 2 di #696, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=8. Cluster di 4 regole; rappresentante scelta: #785 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 785 | `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | 5 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 791 | `phone <- (addr<=10, city<=8, class<=3, name<=12, type<=8) [RHS<=8]` | 5 | 4 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 802 | `phone <- (addr<=11, city<=10, class<=3, name<=12, type<=7) [RHS<=8]` | 5 | 5 | 0.6000 | 0.2000 | sbilanciata (somma distanze 0.6000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #785 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #802 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #18 `city <- (addr<=12, class<=2, name<=10, phone<=7) [RHS<=12]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #25 `city <- (phone<=2) [RHS<=12]` | #80 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #42 `city <- (addr<=6, class<=10) [RHS<=12]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #70 `city <- (addr<=12, name<=8, phone<=10, type<=1) [RHS<=12]` | #73 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #75 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #99 `city <- (addr<=8, class<=12, phone<=6) [RHS<=12]` | #83 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #122 `city <- (addr<=12, class<=12, name<=10, type<=3) [RHS<=11]` | #184 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #183, #191 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #129 `city <- (addr<=10, class<=12, name<=6, type<=9) [RHS<=11]` | #167, #176, #177, #276 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #207 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #132, #208 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #136 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #137 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #142 `city <- (name<=3, phone<=5, type<=9) [RHS<=11]` | #148, #225, #227, #233, #248, #249 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #149, #150 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #209 `city <- (addr<=9, class<=6, type<=3) [RHS<=11]` | #160, #185, #190 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #170 `city <- (addr<=12, class<=12, name<=11, phone<=5, type<=6) [RHS<=11]` | #171, #186 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #195 `city <- (class<=12, name<=5, type<=5) [RHS<=11]` | #265, #267 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #197 `city <- (class<=11, name<=6, type<=3) [RHS<=11]` | #198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #226 `city <- (addr<=12, name<=2, type<=9) [RHS<=11]` | #234 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #235 `city <- (addr<=4, name<=7, phone<=9, type<=8) [RHS<=11]` | #240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #237 `city <- (addr<=12, name<=8, phone<=5, type<=2) [RHS<=11]` | #238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #239 `city <- (addr<=7, name<=4, phone<=7, type<=9) [RHS<=11]` | #251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #245 `city <- (addr<=9, name<=6, phone<=5, type<=9) [RHS<=11]` | #252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #258 `city <- (addr<=9, name<=12, phone<=4, type<=3) [RHS<=11]` | #259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #279 `city <- (addr<=10, class<=8, name<=10, type<=4) [RHS<=10]` | #312 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #322 `city <- (class<=1, name<=3, type<=6) [RHS<=10]` | #280 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #281 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #311 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #282 `city <- (addr<=7, class<=12, name<=10, type<=5) [RHS<=10]` | #305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #284 `city <- (addr<=7, class<=12, name<=9, type<=6) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #285 `city <- (addr<=8, class<=4, name<=10, type<=5) [RHS<=10]` | #306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #286 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #288 `city <- (addr<=9, class<=12, name<=7, type<=6) [RHS<=10]` | #319 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #289 `city <- (addr<=10, class<=3, name<=7, type<=6) [RHS<=10]` | #292, #295 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #329 `city <- (addr<=8, class<=1, type<=6) [RHS<=10]` | #291 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #294 `city <- (addr<=6, class<=12, name<=12, type<=5) [RHS<=10]` | #320 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #296 `city <- (name<=2, phone<=6, type<=6) [RHS<=10]` | #343, #357, #361 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #300 `city <- (name<=12, phone<=2, type<=6) [RHS<=10]` | #350, #351, #356, #359, #364 | condizione ridondante × 5 |
| RHS=city, soglia 10 | #336 `city <- (addr<=4, name<=12, type<=2) [RHS<=10]` | #354 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #337 `city <- (addr<=12, name<=2, type<=6) [RHS<=10]` | #345, #358, #363 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #341 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #349, #360 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #344 `city <- (addr<=5, name<=6, type<=6) [RHS<=10]` | #362 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #369 `city <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=9]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #390 `city <- (addr<=12, class<=1, name<=6, type<=5) [RHS<=5]` | #392, #405, #408 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 5 | #393 `city <- (addr<=9, class<=12, name<=9, type<=1) [RHS<=5]` | #395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #396 `city <- (addr<=9, class<=6, name<=12, type<=3) [RHS<=5]` | #404, #425 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #398 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #401, #407 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #400 `city <- (addr<=9, class<=3, name<=12, type<=4) [RHS<=5]` | #440 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #409 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #410, #412, #416, #457, #470 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=city, soglia 5 | #411 `city <- (name<=6, phone<=4, type<=5) [RHS<=5]` | #415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #413 `city <- (name<=9, phone<=3, type<=1) [RHS<=5]` | #414, #417, #467, #471, #474, #475, #476, #477, #478 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #453 `city <- (addr<=12, class<=1, type<=2) [RHS<=5]` | #423 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #455 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #437 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #447 `city <- (addr<=6, class<=12, type<=4) [RHS<=5]` | #454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #460 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #465 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #461 `city <- (addr<=12, name<=1, type<=6) [RHS<=5]` | #472 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #463 `city <- (addr<=6, name<=4, type<=5) [RHS<=5]` | #468 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #466 `city <- (addr<=6, name<=8, phone<=6, type<=5) [RHS<=5]` | #473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #510 `phone <- (addr<=12, type<=1) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #538 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #543 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #541, #548 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #542 `phone <- (addr<=12, city<=5, name<=6) [RHS<=10]` | #546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #547 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #598 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #556 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #577 `phone <- (addr<=10, class<=10) [RHS<=10]` | #573 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #596 `phone <- (addr<=11, city<=11, name<=8, type<=2) [RHS<=10]` | #617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #599 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #602 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #607 `phone <- (addr<=12, city<=5, name<=12, type<=3) [RHS<=10]` | #616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #642 `phone <- (addr<=9, class<=12, name<=11, type<=5) [RHS<=9]` | #619, #636, #668 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #620, #694 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #622, #664 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #691 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #623 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #627 `phone <- (addr<=6, city<=9, class<=12) [RHS<=9]` | #628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #631 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #633, #666 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #640 `phone <- (addr<=9, class<=8, name<=12, type<=8) [RHS<=9]` | #637, #639, #661, #662 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #651 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #714 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #654 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #655, #709 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #658 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #657, #660 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #665 `phone <- (addr<=12, city<=9, class<=3, name<=12, type<=8) [RHS<=9]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #699 `phone <- (addr<=3, class<=12) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #706 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #674 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #676 `phone <- (name<=1, type<=9) [RHS<=9]` | #697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #712 `phone <- (class<=5, name<=4) [RHS<=9]` | #680 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #687 `phone <- (addr<=8, class<=12, type<=4) [RHS<=9]` | #688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #698 `phone <- (addr<=7, class<=2) [RHS<=9]` | #722 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #707 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #725 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #723 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #716, #720 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #719 `phone <- (addr<=12, city<=7, name<=4, type<=9) [RHS<=9]` | #721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #726 `phone <- (addr<=8, city<=4, class<=5, type<=9) [RHS<=8]` | #751, #757, #804, #807, #808, #830 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #727 `phone <- (addr<=9, city<=4, class<=5, type<=5) [RHS<=8]` | #752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #729 `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]` | #731, #735, #737, #870 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 8 | #777 `phone <- (addr<=12, city<=9, name<=2) [RHS<=8]` | #732, #748 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #733 `phone <- (addr<=10, city<=4, class<=3, type<=9) [RHS<=8]` | #796 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #738 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #739 `phone <- (addr<=12, class<=3, name<=12, type<=4) [RHS<=8]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #742 `phone <- (addr<=7, class<=12, name<=12, type<=5) [RHS<=8]` | #817 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #747, #806, #810 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #805 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #814 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #846 `phone <- (city<=4, name<=3) [RHS<=8]` | #753 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #776 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #754, #759, #779, #784, #813, #821, #872 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #778 `phone <- (addr<=9, city<=9, name<=3) [RHS<=8]` | #755, #790 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #758 `phone <- (addr<=12, class<=3, name<=7, type<=9) [RHS<=8]` | #760, #783, #795, #801, #809, #815 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #763 `phone <- (city<=5, name<=3, type<=7) [RHS<=8]` | #773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #845 `phone <- (city<=6, name<=2) [RHS<=8]` | #764, #765, #766, #772, #847, #877 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #768 `phone <- (city<=7, name<=2, type<=5) [RHS<=8]` | #881 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #769 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #876, #878, #879, #880, #882, #883 | condizione ridondante × 6 |
| RHS=phone, soglia 8 | #775 `phone <- (addr<=2, city<=11, name<=9) [RHS<=8]` | #857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #856 `phone <- (addr<=9, class<=5, name<=6) [RHS<=8]` | #782 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #785 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #791, #802, #812 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #786 `phone <- (addr<=9, city<=12, class<=11, name<=12, type<=5) [RHS<=8]` | #816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #831 `phone <- (addr<=1, type<=7) [RHS<=8]` | #788 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #789 `phone <- (addr<=12, city<=8, class<=2, name<=12, type<=7) [RHS<=8]` | #792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #832 `phone <- (addr<=2, name<=7) [RHS<=8]` | #793 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #797 `phone <- (addr<=12, city<=7, class<=3, name<=10, type<=8) [RHS<=8]` | #811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #833 `phone <- (addr<=1, name<=12) [RHS<=8]` | #798 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #835 `phone <- (addr<=3, name<=5) [RHS<=8]` | #799 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #848 `phone <- (addr<=4, class<=2) [RHS<=8]` | #800, #822, #843 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #818 `phone <- (addr<=9, city<=9, class<=12, name<=12, type<=5) [RHS<=8]` | #819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #853 `phone <- (addr<=12, class<=11, name<=4) [RHS<=8]` | #824 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #850 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #828 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #859, #863 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #837 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #842 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #868 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #851 `phone <- (addr<=12, class<=12, name<=3) [RHS<=8]` | #852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #862 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #874 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #873 `phone <- (addr<=9, city<=11, name<=5, type<=1) [RHS<=8]` | #865, #875 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #866 `phone <- (addr<=12, city<=9, name<=3, type<=2) [RHS<=8]` | #869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #935 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #885, #890, #891 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #886 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #887, #893, #894, #895, #896, #897, #898 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=phone, soglia 7 | #930 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #888, #889, #892 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #994 `phone <- (addr<=2, class<=2) [RHS<=7]` | #899, #900, #946, #979, #995 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=phone, soglia 7 | #901 `phone <- (addr<=2, city<=4, class<=12) [RHS<=7]` | #985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #902 `phone <- (addr<=8, class<=2, name<=10, type<=5) [RHS<=7]` | #904, #911, #913, #928, #943, #971 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #903 `phone <- (addr<=6, class<=4, name<=12, type<=5) [RHS<=7]` | #912, #948, #966, #968 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #906 `phone <- (addr<=12, class<=2, name<=7, type<=5) [RHS<=7]` | #909, #910, #942, #970 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #907 `phone <- (addr<=11, class<=1, name<=12, type<=4) [RHS<=7]` | #922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #908 `phone <- (addr<=12, class<=3, name<=6, type<=5) [RHS<=7]` | #940, #953 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #914 `phone <- (addr<=5, class<=12, name<=8, type<=4) [RHS<=7]` | #918, #929, #951 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #915 `phone <- (addr<=4, class<=8, name<=12, type<=5) [RHS<=7]` | #919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #916 `phone <- (addr<=6, class<=12, name<=12, type<=2) [RHS<=7]` | #947, #964 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #917 `phone <- (addr<=7, class<=12, name<=12, type<=1) [RHS<=7]` | #954, #965 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #936 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #921, #1004 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #924 `phone <- (addr<=8, class<=8, name<=12, type<=1) [RHS<=7]` | #955 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #925 `phone <- (addr<=8, class<=4, name<=12, type<=3) [RHS<=7]` | #950, #967 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #927 `phone <- (addr<=9, class<=12, name<=5, type<=5) [RHS<=7]` | #945, #957 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1003 `phone <- (class<=12, name<=2) [RHS<=7]` | #931, #991, #993 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #932 `phone <- (city<=7, class<=12, name<=3) [RHS<=7]` | #934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #981 `phone <- (addr<=0, type<=7) [RHS<=7]` | #933 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #937 `phone <- (addr<=3, city<=4, name<=5) [RHS<=7]` | #962, #1005 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #938 `phone <- (addr<=1, city<=4, name<=7) [RHS<=7]` | #969 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #949, #973, #999 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #988 `phone <- (addr<=5, class<=3, type<=4) [RHS<=7]` | #952 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #984 `phone <- (addr<=0, name<=12) [RHS<=7]` | #958 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #996 `phone <- (addr<=9, class<=12, name<=3) [RHS<=7]` | #974, #997 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #998 `phone <- (addr<=2, class<=12, name<=12) [RHS<=7]` | #975, #976 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #977 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #986 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #987 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1049 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1009, #1010, #1029, #1032 | condizione ridondante × 4 |
| RHS=phone, soglia 6 | #1011 `phone <- (addr<=12, class<=3, name<=5, type<=3) [RHS<=6]` | #1014, #1015, #1016, #1018, #1020, #1024, #1038, #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1019 `phone <- (addr<=6, class<=4, name<=10, type<=1) [RHS<=6]` | #1033 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1026 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #1053 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1045 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1027, #1028, #1046 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1051 `phone <- (addr<=2, class<=12, name<=6) [RHS<=6]` | #1043, #1044 | condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1081 `phone <- (city<=4, class<=12, name<=2) [RHS<=5]` | #1054, #1057, #1093 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1060 `phone <- (addr<=10, class<=11, name<=3, type<=4) [RHS<=5]` | #1078, #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1090 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1077, #1094, #1098, #1100, #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1087 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1099 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1089, #1095, #1096, #1097 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1102 `phone <- (city<=8, class<=5, name<=3, type<=1) [RHS<=5]` | #1103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1104 `phone <- (city<=4, class<=0) [RHS<=4]` | #1105, #1106, #1108, #1116, #1119, #1126 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1111 `phone <- (class<=0, type<=10) [RHS<=4]` | #1109, #1115 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1117 `phone <- (city<=4, name<=0) [RHS<=4]` | #1110 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1114 `phone <- (addr<=9, name<=2) [RHS<=4]` | #1112, #1113, #1120, #1121, #1122, #1123, #1124, #1125 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1127 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1143 `phone <- (class<=12, name<=2, type<=5) [RHS<=2]` | #1130 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1144 `phone <- (addr<=0, name<=0) [RHS<=2]` | #1131, #1132, #1133, #1138, #1146, #1148, #1149, #1150, #1151, #1152, #1153 | condizione ridondante × 11 |
| RHS=phone, soglia 2 | #1141 `phone <- (class<=0, type<=9) [RHS<=2]` | #1139, #1142 | condizione ridondante × 2 |
| RHS=phone, soglia 1 | #1158 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1155, #1156, #1160, #1162, #1171 | condizione ridondante × 5 |
| RHS=phone, soglia 1 | #1159 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #1161, #1167, #1170 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 11 | #1177 `class <- (addr<=12, name<=12, phone<=2, type<=2) [RHS<=11]` | #1178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1196 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1197, #1198, #1199, #1200, #1202, #1203, #1204 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1227 `class <- (addr<=9, name<=2) [RHS<=0]` | #1205, #1206, #1207, #1226, #1228 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=class, soglia 0 | #1208 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1210, #1213 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1209 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1211, #1212, #1215 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1221 `class <- (name<=0, phone<=6) [RHS<=0]` | #1222, #1223, #1224, #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=class, soglia 0 | #1236 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1261 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1240 `class <- (addr<=12, name<=10, phone<=2, type<=5) [RHS<=0]` | #1241, #1242, #1243, #1244, #1245, #1246, #1247, #1248, #1249, #1251, #1253, #1257, #1258, #1259, #1260 | a parità di distanza, si tiene la prima nell'ordine del file × 15 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 487 | `phone <- (city<=12) [RHS<=12]` | 55346 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 86791 |

Copertura: Cov(A→B) = 50.20%, Cov(B→A) = 97.96%; il minimo è 50.20%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 844 regole riduce il termine quadratico di circa **2.2 volte** ((1262/844)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 177 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_1555_3/soglia_12/rfd_potate_restaurant_1555_3_soglia_12.csv`
