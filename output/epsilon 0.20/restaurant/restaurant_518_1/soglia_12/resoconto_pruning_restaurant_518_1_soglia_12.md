# Potatura semantica delle RFD — restaurant_518_1, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_518_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 847 |
| RFD rimosse | 415 |
| Riduzione | 32.9% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 847 |
| Cluster con più di una RFD | 231 |
| Cluster da una sola RFD | 616 |
| RFD con donor set vuoto (non fuse) | 25 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.22x |

## Lettura del risultato

La riduzione è 32.9% (415 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 231 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 2 regole; rappresentante scelta: #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 637 | `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | 4 | 86 | 0.0000 | 0.0000 | **rappresentante** |
| 661 | `phone <- (addr<=9, city<=11, class<=9, name<=11, type<=9) [RHS<=9]` | 5 | 71 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #661 ha 5 attributi LHS contro 4 di #637, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 11 regole; rappresentante scelta: #1235 `class <- (city<=6, name<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1221 | `class <- (name<=0, phone<=6) [RHS<=0]` | 2 | 14 | 0.9159 | 0.1111 | sbilanciata (somma distanze 0.9159 contro 0.7302) |
| 1224 | `class <- (name<=3, phone<=2) [RHS<=0]` | 2 | 15 | 1.1902 | 0.1111 | sbilanciata (somma distanze 1.1902 contro 0.7302) |
| 1235 | `class <- (city<=6, name<=0) [RHS<=0]` | 2 | 12 | 0.7302 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1235 ha la somma di distanze minima (0.7302). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1224 (1.1902). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #18 `city <- (addr<=12, class<=2, name<=10, phone<=7) [RHS<=12]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #40 `city <- (addr<=7, class<=1) [RHS<=12]` | #94 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #42 `city <- (addr<=6, class<=10) [RHS<=12]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #54 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #56 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #120 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #67 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #115 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #68 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #69, #75 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #92 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #82 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #99 `city <- (addr<=8, class<=12, phone<=6) [RHS<=12]` | #83 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #101 `city <- (addr<=10, phone<=4, type<=8) [RHS<=12]` | #103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #122 `city <- (addr<=12, class<=12, name<=10, type<=3) [RHS<=11]` | #123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #183 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #125 `city <- (addr<=12, class<=12, name<=7, type<=5) [RHS<=11]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #128, #178 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #127 `city <- (addr<=12, class<=12, name<=6, type<=6) [RHS<=11]` | #129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #132 `city <- (addr<=8, class<=1, name<=12, type<=9) [RHS<=11]` | #174 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #136 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #137 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #139 `city <- (addr<=12, class<=7, name<=10, type<=4) [RHS<=11]` | #184 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #142, #148, #199 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #149 `city <- (name<=2, phone<=8, type<=8) [RHS<=11]` | #150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #152 `city <- (addr<=12, class<=12, phone<=4, type<=9) [RHS<=11]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #204 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #158 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #211 `city <- (addr<=6, class<=10, type<=9) [RHS<=11]` | #161 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #171 `city <- (addr<=12, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #176 `city <- (addr<=11, class<=12, name<=6, phone<=8, type<=9) [RHS<=11]` | #177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #180 `city <- (addr<=12, class<=12, name<=10, phone<=6, type<=6) [RHS<=11]` | #192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #195 `city <- (class<=12, name<=5, type<=5) [RHS<=11]` | #267 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #196 `city <- (class<=12, name<=4, type<=9) [RHS<=11]` | #275 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #200 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #207 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #213 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #217 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #222 `city <- (addr<=6, name<=4, type<=9) [RHS<=11]` | #239 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #225 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #227, #248 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #226 `city <- (addr<=12, name<=2, type<=9) [RHS<=11]` | #249 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #238 `city <- (addr<=12, name<=7, phone<=5, type<=4) [RHS<=11]` | #243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #241 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #247 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #258 `city <- (addr<=9, name<=12, phone<=4, type<=3) [RHS<=11]` | #259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #271 `city <- (class<=7, name<=6, phone<=8, type<=6) [RHS<=11]` | #273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #337 `city <- (addr<=12, name<=2, type<=6) [RHS<=10]` | #280, #328, #349, #361 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 10 | #281 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #311 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #283 `city <- (addr<=9, class<=12, name<=9, type<=4) [RHS<=10]` | #314 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #284 `city <- (addr<=7, class<=12, name<=9, type<=6) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #286 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #287 `city <- (addr<=10, class<=12, name<=6, type<=6) [RHS<=10]` | #318 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #288 `city <- (addr<=9, class<=12, name<=7, type<=6) [RHS<=10]` | #319 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #329 `city <- (addr<=8, class<=1, type<=6) [RHS<=10]` | #291 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #296 `city <- (name<=2, phone<=6, type<=6) [RHS<=10]` | #300, #322, #323, #324 | sbilanciata × 4 |
| RHS=city, soglia 10 | #304 `city <- (addr<=12, class<=2, phone<=5, type<=6) [RHS<=10]` | #308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #342 `city <- (addr<=6, name<=4, type<=6) [RHS<=10]` | #358 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #343 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #360 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #365 `city <- (class<=1, name<=6, phone<=7, type<=6) [RHS<=10]` | #367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #390 `city <- (addr<=12, class<=1, name<=6, type<=5) [RHS<=5]` | #408, #435 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #391 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #394, #438, #439 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #393 `city <- (addr<=9, class<=12, name<=9, type<=1) [RHS<=5]` | #442 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #395 `city <- (addr<=9, class<=8, name<=10, type<=1) [RHS<=5]` | #396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #398 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #399 `city <- (addr<=8, class<=1, name<=10, type<=5) [RHS<=5]` | #407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #450 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #400 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #452 `city <- (addr<=10, class<=2, type<=2) [RHS<=5]` | #401 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #457 `city <- (addr<=12, name<=2, type<=5) [RHS<=5]` | #402, #472 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #404 `city <- (addr<=9, class<=6, name<=11, type<=4) [RHS<=5]` | #440 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #453 `city <- (addr<=12, class<=1, type<=2) [RHS<=5]` | #405 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #444 `city <- (class<=12, name<=2, type<=5) [RHS<=5]` | #409, #410, #481 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #414 `city <- (name<=12, phone<=2, type<=5) [RHS<=5]` | #445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #416 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #419 `city <- (addr<=12, class<=12, phone<=4, type<=5) [RHS<=5]` | #432 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #422 `city <- (addr<=10, class<=2, phone<=6, type<=5) [RHS<=5]` | #426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #424 `city <- (addr<=7, class<=12, phone<=6, type<=5) [RHS<=5]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #455 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #425 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #431 `city <- (addr<=9, class<=12, name<=11, phone<=6, type<=5) [RHS<=5]` | #441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #460 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #468 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #475 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #511 `phone <- (addr<=10, type<=4) [RHS<=11]` | #502 | condizione ridondante × 1 |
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
| RHS=phone, soglia 9 | #691 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #623 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #629 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #624 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #635 `phone <- (addr<=11, class<=3, name<=12, type<=8) [RHS<=9]` | #632, #665, #667 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 9 | #633 `phone <- (addr<=12, class<=3, name<=9, type<=8) [RHS<=9]` | #666 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #661 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #640 `phone <- (addr<=9, class<=8, name<=12, type<=8) [RHS<=9]` | #638, #639, #662 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #642 `phone <- (addr<=9, class<=12, name<=11, type<=5) [RHS<=9]` | #641, #668 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #664 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #647 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #651 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #656, #714 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #654 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #658 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #657, #660 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #697 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #706 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #672, #674 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #712 `phone <- (class<=5, name<=4) [RHS<=9]` | #680 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #707 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #725 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #715 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #719 `phone <- (addr<=12, city<=7, name<=4, type<=9) [RHS<=9]` | #721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #720 `phone <- (addr<=8, city<=9, name<=5, type<=10) [RHS<=9]` | #723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #737 `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | #729, #752 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #730 `phone <- (addr<=11, city<=12, class<=1, type<=5) [RHS<=8]` | #734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #731 `phone <- (addr<=11, city<=10, class<=2, type<=5) [RHS<=8]` | #735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #738 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #739 `phone <- (addr<=12, class<=3, name<=12, type<=4) [RHS<=8]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #742 `phone <- (addr<=7, class<=12, name<=12, type<=5) [RHS<=8]` | #817 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #744 `phone <- (addr<=9, class<=9, name<=12, type<=4) [RHS<=8]` | #743, #819 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #805, #810 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #749 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #782, #791, #812 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #814 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #753 `phone <- (addr<=12, class<=2, name<=7, type<=10) [RHS<=8]` | #758, #790, #809 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #754 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #795, #821 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #859 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #755, #868 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #757 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #804 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #760 `phone <- (addr<=12, class<=3, name<=8, type<=7) [RHS<=8]` | #815 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #847 `phone <- (city<=7, name<=1) [RHS<=8]` | #764, #765 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #768 `phone <- (city<=7, name<=2, type<=5) [RHS<=8]` | #866, #870 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #769 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #882, #883 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #771 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #779 `phone <- (addr<=11, city<=8, name<=3) [RHS<=8]` | #776, #778 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #783 `phone <- (addr<=11, city<=11, class<=3, name<=10, type<=7) [RHS<=8]` | #797, #801 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #784 `phone <- (addr<=10, city<=11, class<=2, name<=11, type<=10) [RHS<=8]` | #811, #813, #820 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #785 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #789, #802, #803 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #818 `phone <- (addr<=9, city<=9, class<=12, name<=12, type<=5) [RHS<=8]` | #786, #816 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #787 `phone <- (addr<=8, city<=12, class<=8, name<=12, type<=6) [RHS<=8]` | #808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #788 `phone <- (addr<=11, city<=12, class<=1, name<=12, type<=7) [RHS<=8]` | #793, #799, #800 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #792 `phone <- (addr<=12, city<=7, class<=2, name<=12, type<=8) [RHS<=8]` | #794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #806 `phone <- (addr<=8, city<=9, class<=8, name<=12, type<=8) [RHS<=8]` | #807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #823 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #852 `phone <- (addr<=10, class<=12, name<=4) [RHS<=8]` | #824, #851, #853 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #855 `phone <- (addr<=6, class<=5, name<=12) [RHS<=8]` | #830 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #836 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #858 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #865 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #860 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #869 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #862 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #874 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #864 `phone <- (addr<=12, city<=7, name<=4, type<=2) [RHS<=8]` | #867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #873 `phone <- (addr<=9, city<=11, name<=5, type<=1) [RHS<=8]` | #875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #876 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #886 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #887, #893, #894 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #888 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #935 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #890 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #895 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #896, #897, #898 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #904 `phone <- (addr<=10, class<=2, name<=12, type<=4) [RHS<=7]` | #913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #906 `phone <- (addr<=12, class<=2, name<=7, type<=5) [RHS<=7]` | #909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #907 `phone <- (addr<=11, class<=1, name<=12, type<=4) [RHS<=7]` | #960 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1001 `phone <- (addr<=4, name<=4, type<=5) [RHS<=7]` | #908, #929 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #910 `phone <- (addr<=12, class<=3, name<=7, type<=4) [RHS<=7]` | #942 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #911 `phone <- (addr<=10, class<=3, name<=8, type<=4) [RHS<=7]` | #928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #912 `phone <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=7]` | #948, #950, #967 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #915 `phone <- (addr<=4, class<=8, name<=12, type<=5) [RHS<=7]` | #919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #917 `phone <- (addr<=7, class<=12, name<=12, type<=1) [RHS<=7]` | #916, #955, #964 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #930 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #918, #927, #1002 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #922 `phone <- (addr<=12, class<=1, name<=10, type<=4) [RHS<=7]` | #959 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #924 `phone <- (addr<=8, class<=8, name<=12, type<=1) [RHS<=7]` | #965 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #925 `phone <- (addr<=8, class<=4, name<=12, type<=3) [RHS<=7]` | #966, #968 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1003 `phone <- (class<=12, name<=2) [RHS<=7]` | #931, #991, #993 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #932 `phone <- (city<=7, class<=12, name<=3) [RHS<=7]` | #934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #939 `phone <- (addr<=11, city<=12, class<=1, name<=11, type<=5) [RHS<=7]` | #941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #940 `phone <- (addr<=10, city<=12, class<=2, name<=12, type<=5) [RHS<=7]` | #971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #952 `phone <- (addr<=9, city<=4, class<=12, name<=8, type<=3) [RHS<=7]` | #945, #953 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #947 `phone <- (addr<=9, city<=4, class<=9, name<=12, type<=2) [RHS<=7]` | #954, #956 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #996 `phone <- (addr<=9, class<=12, name<=3) [RHS<=7]` | #973, #999 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #982 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1000 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #997 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #985 `phone <- (addr<=2, class<=12, type<=12) [RHS<=7]` | #998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #986 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #989 `phone <- (addr<=4, class<=2, type<=5) [RHS<=7]` | #990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #994 `phone <- (addr<=2, class<=2) [RHS<=7]` | #995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1049 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1009, #1046 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1026 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #1011, #1013, #1014, #1015, #1016, #1017, #1018, #1020, #1021, #1023, #1024, #1047 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1019 `phone <- (addr<=6, class<=4, name<=10, type<=1) [RHS<=6]` | #1022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1045 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1027, #1028, #1050, #1051 | condizione ridondante × 4 |
| RHS=phone, soglia 6 | #1043 `phone <- (addr<=2, city<=4, class<=10, name<=7) [RHS<=6]` | #1029, #1032, #1044 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1030 `phone <- (addr<=8, city<=4, class<=1, name<=7, type<=4) [RHS<=6]` | #1038, #1039, #1041 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 6 | #1033 `phone <- (addr<=6, city<=4, class<=4, name<=10, type<=1) [RHS<=6]` | #1040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1034 `phone <- (addr<=3, city<=4, class<=12, name<=7, type<=5) [RHS<=6]` | #1035, #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #1091 `phone <- (addr<=1, class<=12, type<=6) [RHS<=5]` | #1054 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1087 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1055, #1056, #1058, #1059, #1060, #1061, #1062, #1063, #1064, #1066, #1067, #1069, #1070, #1071, #1072, #1073, #1075, #1076, #1078, #1079, #1080, #1082, #1083, #1084, #1085, #1092, #1099, #1102, #1103 | condizione ridondante × 29 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1057, #1095, #1096 | condizione ridondante × 3 |
| RHS=phone, soglia 5 | #1065 `phone <- (addr<=5, class<=7, name<=8, type<=2) [RHS<=5]` | #1068, #1074 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #1098 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #1077, #1100 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 5 | #1089 `phone <- (addr<=0, name<=6) [RHS<=5]` | #1097 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1090 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1093, #1094 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 4 | #1113 `phone <- (addr<=12, name<=1) [RHS<=4]` | #1105, #1106, #1112, #1114, #1120, #1121, #1123, #1124, #1125 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1122 `phone <- (addr<=0, class<=5, name<=12) [RHS<=4]` | #1108 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1109 `phone <- (city<=6, name<=0, type<=10) [RHS<=4]` | #1115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1117 `phone <- (city<=4, name<=0) [RHS<=4]` | #1110 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1116, #1126, #1127 | condizione ridondante × 3 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1143 `phone <- (class<=12, name<=2, type<=5) [RHS<=2]` | #1130, #1134, #1135, #1136, #1137, #1140, #1145, #1147 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 2 | #1131 `phone <- (addr<=1, class<=3, name<=12, type<=9) [RHS<=2]` | #1132, #1133 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 2 | #1149 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #1138, #1150, #1151, #1152, #1153 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 2 | #1139 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1146 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #1148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1167 `phone <- (city<=4, class<=0, type<=9) [RHS<=1]` | #1155 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1158 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1170, #1171 | condizione ridondante × 2 |
| RHS=phone, soglia 1 | #1160 `phone <- (addr<=1, city<=4, class<=3, name<=12, type<=9) [RHS<=1]` | #1161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 6 | #1179 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1180 | condizione ridondante × 1 |
| RHS=class, soglia 4 | #1181 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #1182 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1183 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #1186 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1188 `class <- (name<=12, phone<=1, type<=2) [RHS<=1]` | #1195 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1194 `class <- (name<=1, phone<=5) [RHS<=1]` | #1189 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1196 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1190 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1197 `class <- (addr<=12, phone<=1, type<=2) [RHS<=1]` | #1191, #1192, #1198, #1199 | condizione ridondante × 4 |
| RHS=class, soglia 1 | #1202 `class <- (addr<=1, name<=12, phone<=3, type<=8) [RHS<=1]` | #1201, #1203, #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=class, soglia 0 | #1226 `class <- (addr<=12, name<=1) [RHS<=0]` | #1205, #1206, #1207, #1227, #1228, #1254, #1256 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=class, soglia 0 | #1208 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1211, #1212, #1213, #1230, #1231 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1235 `class <- (city<=6, name<=0) [RHS<=0]` | #1209, #1215, #1221, #1222, #1223, #1224, #1229, #1232, #1233, #1234 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=class, soglia 0 | #1238 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #1216, #1217, #1219, #1240, #1241, #1242, #1243, #1246, #1247, #1248, #1249 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 3 |
| RHS=class, soglia 0 | #1245 `class <- (addr<=7, name<=10, phone<=2, type<=6) [RHS<=0]` | #1218, #1220 | condizione ridondante × 2 |
| RHS=class, soglia 0 | #1236 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1237, #1250, #1251, #1255, #1257 | condizione ridondante × 5 |
| RHS=class, soglia 0 | #1258 `class <- (addr<=7, name<=9, phone<=2, type<=8) [RHS<=0]` | #1244, #1253, #1259, #1260 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 486 | `phone <- (type<=12) [RHS<=12]` | 64455 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 45946 |

Copertura: Cov(A→B) = 47.07%, Cov(B→A) = 91.08%; il minimo è 47.07%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 847 regole riduce il termine quadratico di circa **2.2 volte** ((1262/847)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 25 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_518_1/soglia_12/rfd_potate_restaurant_518_1_soglia_12.csv`
