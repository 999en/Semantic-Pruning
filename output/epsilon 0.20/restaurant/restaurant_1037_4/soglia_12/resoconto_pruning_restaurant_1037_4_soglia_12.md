# Potatura semantica delle RFD — restaurant_1037_4, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_1037_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 855 |
| RFD rimosse | 407 |
| Riduzione | 32.3% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 855 |
| Cluster con più di una RFD | 202 |
| Cluster da una sola RFD | 653 |
| RFD con donor set vuoto (non fuse) | 42 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.18x |

## Lettura del risultato

La riduzione è 32.3% (407 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 202 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 3 regole; rappresentante scelta: #640 `phone <- (addr<=9, class<=8, name<=12, type<=8) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 639 | `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | 4 | 50 | 0.2180 | 0.0980 | sbilanciata (somma distanze 0.2180 contro 0.0980) |
| 640 | `phone <- (addr<=9, class<=8, name<=12, type<=8) [RHS<=9]` | 4 | 51 | 0.0980 | 0.0000 | **rappresentante** |
| 662 | `phone <- (addr<=9, city<=9, class<=9, name<=12, type<=8) [RHS<=9]` | 5 | 25 | 0.1200 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #662 ha 5 attributi LHS contro 4 di #640, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 11 regole; rappresentante scelta: #1235 `class <- (city<=6, name<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1226 | `class <- (addr<=12, name<=1) [RHS<=0]` | 2 | 25 | 0.6800 | 0.0000 | sbilanciata (somma distanze 0.6800 contro 0.1333) |
| 1228 | `class <- (addr<=3, name<=3) [RHS<=0]` | 2 | 21 | 0.6721 | 0.0667 | sbilanciata (somma distanze 0.6721 contro 0.1333) |
| 1235 | `class <- (city<=6, name<=0) [RHS<=0]` | 2 | 15 | 0.1333 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1235 ha la somma di distanze minima (0.1333). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1226 (0.6800). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #93 `city <- (addr<=12, class<=2, phone<=6) [RHS<=12]` | #17 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #40 `city <- (addr<=7, class<=1) [RHS<=12]` | #94 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #42 `city <- (addr<=6, class<=10) [RHS<=12]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #120 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #67 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #69, #75 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #92 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #82 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #183 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #125 `city <- (addr<=12, class<=12, name<=7, type<=5) [RHS<=11]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #128, #178 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #129 `city <- (addr<=10, class<=12, name<=6, type<=9) [RHS<=11]` | #176, #177 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #138 `city <- (addr<=6, class<=10, name<=12, type<=9) [RHS<=11]` | #134, #136 | sbilanciata × 2 |
| RHS=city, soglia 11 | #137 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #139 `city <- (addr<=12, class<=7, name<=10, type<=4) [RHS<=11]` | #184 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #154 `city <- (addr<=12, class<=4, phone<=5, type<=9) [RHS<=11]` | #186 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #204 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #158 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #210 `city <- (addr<=5, class<=12, type<=9) [RHS<=11]` | #161, #211 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #199, #203 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #172 `city <- (addr<=12, class<=7, name<=8, phone<=7, type<=9) [RHS<=11]` | #175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #195 `city <- (class<=12, name<=5, type<=5) [RHS<=11]` | #267 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #196 `city <- (class<=12, name<=4, type<=9) [RHS<=11]` | #275 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #200 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #225 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #241 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #247 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #258 `city <- (addr<=9, name<=12, phone<=4, type<=3) [RHS<=11]` | #259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #268 `city <- (class<=11, name<=6, phone<=7, type<=6) [RHS<=11]` | #271, #273 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 10 | #337 `city <- (addr<=12, name<=2, type<=6) [RHS<=10]` | #280, #328 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 10 | #281 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #311 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #283 `city <- (addr<=9, class<=12, name<=9, type<=4) [RHS<=10]` | #314 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #284 `city <- (addr<=7, class<=12, name<=9, type<=6) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #292 `city <- (addr<=8, class<=2, name<=9, type<=6) [RHS<=10]` | #286, #291 | sbilanciata × 2 |
| RHS=city, soglia 10 | #287 `city <- (addr<=10, class<=12, name<=6, type<=6) [RHS<=10]` | #318 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #288 `city <- (addr<=9, class<=12, name<=7, type<=6) [RHS<=10]` | #319 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #309 `city <- (name<=1, type<=6) [RHS<=10]` | #322, #323, #324 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #310 `city <- (addr<=1, type<=6) [RHS<=10]` | #325 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #340 `city <- (addr<=3, name<=10, type<=5) [RHS<=10]` | #354 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #341 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #360 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #343 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #345 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #344 `city <- (addr<=5, name<=6, type<=6) [RHS<=10]` | #362 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #390 `city <- (addr<=12, class<=1, name<=6, type<=5) [RHS<=5]` | #480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #391 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #439 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #393 `city <- (addr<=9, class<=12, name<=9, type<=1) [RHS<=5]` | #398, #403, #406, #442, #443 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=city, soglia 5 | #394 `city <- (addr<=9, class<=12, name<=8, type<=4) [RHS<=5]` | #438 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #448 `city <- (addr<=12, class<=0, type<=5) [RHS<=5]` | #402, #457 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #404 `city <- (addr<=9, class<=6, name<=11, type<=4) [RHS<=5]` | #440 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #405 `city <- (addr<=12, class<=1, name<=12, type<=2) [RHS<=5]` | #408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #421 `city <- (addr<=10, class<=4, phone<=5, type<=5) [RHS<=5]` | #434 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #451 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #427 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #431 `city <- (addr<=9, class<=12, name<=11, phone<=6, type<=5) [RHS<=5]` | #441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #435 `city <- (addr<=12, class<=12, name<=6, phone<=5, type<=5) [RHS<=5]` | #436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #444 `city <- (class<=12, name<=2, type<=5) [RHS<=5]` | #445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #458 `city <- (addr<=3, name<=9, type<=4) [RHS<=5]` | #473 | condizione ridondante × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #510 `phone <- (addr<=12, type<=1) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #538 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #541 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #543, #548 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #542 `phone <- (addr<=12, city<=5, name<=6) [RHS<=10]` | #546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #547 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #598 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #556 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #596 `phone <- (addr<=11, city<=11, name<=8, type<=2) [RHS<=10]` | #617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #607 `phone <- (addr<=12, city<=5, name<=12, type<=3) [RHS<=10]` | #616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #620, #694 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #691 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #623 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #629 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #624 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #627 `phone <- (addr<=6, city<=9, class<=12) [RHS<=9]` | #628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #633 `phone <- (addr<=12, class<=3, name<=9, type<=8) [RHS<=9]` | #631, #666 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #661 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #640 `phone <- (addr<=9, class<=8, name<=12, type<=8) [RHS<=9]` | #639, #662 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #642 `phone <- (addr<=9, class<=12, name<=11, type<=5) [RHS<=9]` | #641, #668 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #664 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #651 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #714 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #654 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #658 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #657, #660 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #665 `phone <- (addr<=12, city<=9, class<=3, name<=12, type<=8) [RHS<=9]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #697 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #706 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #674 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #687 `phone <- (addr<=8, class<=12, type<=4) [RHS<=9]` | #689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #707 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #725 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #715 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #723 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #716, #720 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #717 `phone <- (addr<=9, city<=11, name<=4, type<=5) [RHS<=9]` | #718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #719 `phone <- (addr<=12, city<=7, name<=4, type<=9) [RHS<=9]` | #721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #727 `phone <- (addr<=9, city<=4, class<=5, type<=5) [RHS<=8]` | #735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #729 `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]` | #731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #730 `phone <- (addr<=11, city<=12, class<=1, type<=5) [RHS<=8]` | #734, #738 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #737 `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | #752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #805 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #748 `phone <- (addr<=12, class<=1, name<=9, type<=7) [RHS<=8]` | #788, #793, #798, #799, #800 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #749 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #782, #791, #807, #812 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #814, #825 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #753 `phone <- (addr<=12, class<=2, name<=7, type<=10) [RHS<=8]` | #790 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #766 `phone <- (city<=9, name<=1, type<=9) [RHS<=8]` | #755 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #757 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #804 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #758 `phone <- (addr<=12, class<=3, name<=7, type<=9) [RHS<=8]` | #809 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #759 `phone <- (addr<=8, class<=2, name<=11, type<=10) [RHS<=8]` | #784, #813 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #760 `phone <- (addr<=12, class<=3, name<=8, type<=7) [RHS<=8]` | #795, #797, #801, #815 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #764 `phone <- (city<=9, name<=0, type<=11) [RHS<=8]` | #765, #773 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #770 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #876 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #845 `phone <- (city<=6, name<=2) [RHS<=8]` | #771, #772, #847 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #774 `phone <- (city<=4, class<=3, name<=5) [RHS<=8]` | #879 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #832 `phone <- (addr<=2, name<=7) [RHS<=8]` | #775 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #776 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #778, #779, #851 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #777 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #785 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #786 `phone <- (addr<=9, city<=12, class<=11, name<=12, type<=5) [RHS<=8]` | #816, #817, #818 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #789 `phone <- (addr<=12, city<=8, class<=2, name<=12, type<=7) [RHS<=8]` | #792, #794, #820 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #796 `phone <- (addr<=11, city<=4, class<=3, name<=12, type<=9) [RHS<=8]` | #811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #806 `phone <- (addr<=8, city<=9, class<=8, name<=12, type<=8) [RHS<=8]` | #810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #853 `phone <- (addr<=12, class<=11, name<=4) [RHS<=8]` | #824, #852 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #838 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #842 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #850 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #858 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #865, #873, #875 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #859 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #863, #868 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #862 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #874 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #864 `phone <- (addr<=12, city<=7, name<=4, type<=2) [RHS<=8]` | #867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #866 `phone <- (addr<=12, city<=9, name<=3, type<=2) [RHS<=8]` | #869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #882 `phone <- (city<=6, class<=12, name<=4, type<=10) [RHS<=8]` | #883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #885 `phone <- (city<=4, class<=2, name<=6, type<=7) [RHS<=7]` | #891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #930 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #886, #887, #893, #929 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #900 `phone <- (addr<=4, city<=4, class<=1) [RHS<=7]` | #958, #979 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #902 `phone <- (addr<=8, class<=2, name<=10, type<=5) [RHS<=7]` | #942, #970 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #989 `phone <- (addr<=4, class<=2, type<=5) [RHS<=7]` | #903 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #904 `phone <- (addr<=10, class<=2, name<=12, type<=4) [RHS<=7]` | #940, #971 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #905 `phone <- (addr<=8, class<=1, name<=12, type<=5) [RHS<=7]` | #939, #941, #950, #960, #968 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #906 `phone <- (addr<=12, class<=2, name<=7, type<=5) [RHS<=7]` | #909, #943, #945 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #907 `phone <- (addr<=11, class<=1, name<=12, type<=4) [RHS<=7]` | #967 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #986 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #908, #990 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #910 `phone <- (addr<=12, class<=3, name<=7, type<=4) [RHS<=7]` | #911, #928, #951, #953 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #913 `phone <- (addr<=10, class<=3, name<=12, type<=3) [RHS<=7]` | #948 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #914 `phone <- (addr<=5, class<=12, name<=8, type<=4) [RHS<=7]` | #955 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #918 `phone <- (addr<=8, class<=12, name<=6, type<=5) [RHS<=7]` | #915, #927, #957 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #916 `phone <- (addr<=6, class<=12, name<=12, type<=2) [RHS<=7]` | #917, #964 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #920 `phone <- (addr<=4, class<=12, name<=12, type<=4) [RHS<=7]` | #1008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #936 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #921, #974 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #923 `phone <- (addr<=8, class<=12, name<=8, type<=2) [RHS<=7]` | #926, #954 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #924 `phone <- (addr<=8, class<=8, name<=12, type<=1) [RHS<=7]` | #952, #965 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #925 `phone <- (addr<=8, class<=4, name<=12, type<=3) [RHS<=7]` | #966 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #932 `phone <- (city<=7, class<=12, name<=3) [RHS<=7]` | #931, #934 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #933 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #961, #963, #972 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #944 `phone <- (addr<=7, city<=4, class<=4, name<=12, type<=6) [RHS<=7]` | #962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #946 `phone <- (addr<=4, city<=4, class<=8, name<=12, type<=7) [RHS<=7]` | #949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #947 `phone <- (addr<=9, city<=4, class<=9, name<=12, type<=2) [RHS<=7]` | #956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #978 `phone <- (addr<=7, city<=4, class<=1, name<=8) [RHS<=7]` | #969 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #973, #996, #997 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #975 `phone <- (addr<=3, city<=4, class<=12, name<=11) [RHS<=7]` | #976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #982 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1000 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #985 `phone <- (addr<=2, class<=12, type<=12) [RHS<=7]` | #998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #987 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1003 `phone <- (class<=12, name<=2) [RHS<=7]` | #991, #993 | sbilanciata × 2 |
| RHS=phone, soglia 7 | #994 `phone <- (addr<=2, class<=2) [RHS<=7]` | #995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1004 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #1005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1049 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1009, #1050, #1051 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1010 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #1029, #1032, #1043, #1044, #1046 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=phone, soglia 6 | #1052 `phone <- (addr<=1, name<=12, type<=2) [RHS<=6]` | #1011, #1012, #1013, #1015, #1020, #1022, #1023, #1025, #1031 | condizione ridondante × 9 |
| RHS=phone, soglia 6 | #1014 `phone <- (addr<=12, class<=3, name<=4, type<=4) [RHS<=6]` | #1016, #1017, #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 6 | #1019 `phone <- (addr<=6, class<=4, name<=10, type<=1) [RHS<=6]` | #1021, #1033, #1037, #1041 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1024 `phone <- (addr<=6, class<=7, name<=6, type<=4) [RHS<=6]` | #1035, #1040, #1042 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1045 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1027, #1028 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1030 `phone <- (addr<=8, city<=4, class<=1, name<=7, type<=4) [RHS<=6]` | #1038, #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #1047 `phone <- (addr<=2, class<=12, type<=2) [RHS<=6]` | #1036 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1091 `phone <- (addr<=1, class<=12, type<=6) [RHS<=5]` | #1054, #1093, #1094 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1092 `phone <- (addr<=2, class<=10, type<=2) [RHS<=5]` | #1055, #1056, #1058, #1059, #1061, #1062, #1064, #1065, #1066, #1067, #1068, #1070, #1071, #1072, #1074, #1076, #1079, #1080, #1083, #1084, #1099 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1097 `phone <- (addr<=0, class<=11, name<=12) [RHS<=5]` | #1057, #1101 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 5 | #1060 `phone <- (addr<=10, class<=11, name<=3, type<=4) [RHS<=5]` | #1069, #1073, #1075, #1078 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 5 | #1090 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1077 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1081 `phone <- (city<=4, class<=12, name<=2) [RHS<=5]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1089, #1095, #1096 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1105, #1106, #1120, #1124 | condizione ridondante × 4 |
| RHS=phone, soglia 4 | #1116 `phone <- (addr<=0, class<=10, type<=10) [RHS<=4]` | #1108, #1126 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1109 `phone <- (city<=6, name<=0, type<=10) [RHS<=4]` | #1115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1117 `phone <- (city<=4, name<=0) [RHS<=4]` | #1110 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1112 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1113, #1114, #1121, #1122, #1123, #1125, #1127 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1146 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #1131, #1132, #1133, #1148 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 2 | #1134 `phone <- (addr<=12, class<=1, name<=3, type<=4) [RHS<=2]` | #1136, #1137 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 2 | #1145 `phone <- (addr<=1, class<=10, type<=5) [RHS<=2]` | #1135 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1139 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1138, #1142, #1151, #1153 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=phone, soglia 2 | #1149 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #1152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1154 `phone <- (addr<=1, city<=4, class<=10, type<=5) [RHS<=1]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1167 `phone <- (city<=4, class<=0, type<=9) [RHS<=1]` | #1155, #1156, #1160, #1161, #1162 | condizione ridondante × 5 |
| RHS=phone, soglia 1 | #1158 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1171 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1159 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #1170 | condizione ridondante × 1 |
| RHS=class, soglia 11 | #1177 `class <- (addr<=12, name<=12, phone<=2, type<=2) [RHS<=11]` | #1178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 6 | #1179 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1180 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1188 `class <- (name<=12, phone<=1, type<=2) [RHS<=1]` | #1191, #1192, #1195, #1198, #1199, #1200 | condizione ridondante × 6 |
| RHS=class, soglia 1 | #1189 `class <- (name<=3, phone<=3, type<=10) [RHS<=1]` | #1190, #1202, #1203, #1204 | condizione ridondante × 4 |
| RHS=class, soglia 0 | #1235 `class <- (city<=6, name<=0) [RHS<=0]` | #1205, #1206, #1207, #1221, #1222, #1223, #1224, #1226, #1227, #1228 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=class, soglia 0 | #1208 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1211, #1212, #1213, #1216, #1217, #1219, #1230, #1231, #1238, #1239, #1240, #1241, #1242, #1243, #1246, #1247, #1248, #1249 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1209 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1210, #1215, #1218, #1220, #1229, #1232, #1233, #1234, #1236, #1237, #1244, #1245, #1250, #1251, #1253, #1254, #1255, #1256, #1257, #1258, #1259, #1260, #1261 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 487 | `phone <- (city<=12) [RHS<=12]` | 73889 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 73399 |

Copertura: Cov(A→B) = 48.28%, Cov(B→A) = 98.05%; il minimo è 48.28%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 855 regole riduce il termine quadratico di circa **2.2 volte** ((1262/855)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 42 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_1037_4/soglia_12/rfd_potate_restaurant_1037_4_soglia_12.csv`
