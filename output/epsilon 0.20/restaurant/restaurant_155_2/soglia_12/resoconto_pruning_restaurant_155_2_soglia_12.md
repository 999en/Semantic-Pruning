# Potatura semantica delle RFD — restaurant_155_2, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_155_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 724 |
| RFD rimosse | 538 |
| Riduzione | 42.6% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 724 |
| Cluster con più di una RFD | 220 |
| Cluster da una sola RFD | 504 |
| RFD con donor set vuoto (non fuse) | 14 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.04x |

## Lettura del risultato

La riduzione è 42.6% (538 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 220 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 2 regole; rappresentante scelta: #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 637 | `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | 4 | 54 | 0.0000 | 0.0000 | **rappresentante** |
| 661 | `phone <- (addr<=9, city<=11, class<=9, name<=11, type<=9) [RHS<=9]` | 5 | 53 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #661 ha 5 attributi LHS contro 4 di #637, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=4. Cluster di 19 regole; rappresentante scelta: #1104 `phone <- (city<=4, class<=0) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1104 | `phone <- (city<=4, class<=0) [RHS<=4]` | 2 | 6 | 0.7143 | 0.0000 | **rappresentante** |
| 1111 | `phone <- (class<=0, type<=10) [RHS<=4]` | 2 | 7 | 2.4286 | 0.1429 | sbilanciata (somma distanze 2.4286 contro 0.7143) |
| 1119 | `phone <- (addr<=12, class<=0) [RHS<=4]` | 2 | 7 | 2.4286 | 0.1429 | sbilanciata (somma distanze 2.4286 contro 0.7143) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1104 ha la somma di distanze minima (0.7143). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1111 (2.4286). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #14 `city <- (addr<=12, class<=12, name<=10, phone<=6) [RHS<=12]` | #21 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #18 `city <- (addr<=12, class<=2, name<=10, phone<=7) [RHS<=12]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #35 `city <- (addr<=9, class<=12, name<=7) [RHS<=12]` | #19 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #23 `city <- (addr<=12, class<=12, name<=7, phone<=7) [RHS<=12]` | #24 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #42 `city <- (addr<=6, class<=10) [RHS<=12]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #54 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #56 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #60 `city <- (addr<=9, name<=8, phone<=7, type<=7) [RHS<=12]` | #68 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #120 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #67 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #69, #75 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #114 `city <- (addr<=6, name<=8, type<=8) [RHS<=12]` | #78 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #92 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #82 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #99 `city <- (addr<=8, class<=12, phone<=6) [RHS<=12]` | #83 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #182, #183 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #125 `city <- (addr<=12, class<=12, name<=7, type<=5) [RHS<=11]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #127, #128, #178 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #129 `city <- (addr<=10, class<=12, name<=6, type<=9) [RHS<=11]` | #176, #177 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #207 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #132, #208 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #133 `city <- (addr<=7, class<=12, name<=10, type<=9) [RHS<=11]` | #191 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #136 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #137 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #149 `city <- (name<=2, phone<=8, type<=8) [RHS<=11]` | #150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #152 `city <- (addr<=12, class<=12, phone<=4, type<=9) [RHS<=11]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #157 `city <- (addr<=12, class<=2, phone<=6, type<=6) [RHS<=11]` | #188 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #204 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #158, #205 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #211 `city <- (addr<=6, class<=10, type<=9) [RHS<=11]` | #161 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #171 `city <- (addr<=12, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #180 `city <- (addr<=12, class<=12, name<=10, phone<=6, type<=6) [RHS<=11]` | #192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #184 `city <- (addr<=12, class<=7, name<=10, phone<=7, type<=5) [RHS<=11]` | #193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #196 `city <- (class<=12, name<=4, type<=9) [RHS<=11]` | #275 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #199 `city <- (class<=0, name<=12, type<=9) [RHS<=11]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #200 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #222 `city <- (addr<=6, name<=4, type<=9) [RHS<=11]` | #239 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #224 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #225 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #227, #248 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #238 `city <- (addr<=12, name<=7, phone<=5, type<=4) [RHS<=11]` | #243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #241 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #271 `city <- (class<=7, name<=6, phone<=8, type<=6) [RHS<=11]` | #268, #273 | sbilanciata × 2 |
| RHS=city, soglia 10 | #329 `city <- (addr<=8, class<=1, type<=6) [RHS<=10]` | #278, #291 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #281 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #279, #311 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 10 | #283 `city <- (addr<=9, class<=12, name<=9, type<=4) [RHS<=10]` | #282, #314 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 10 | #284 `city <- (addr<=7, class<=12, name<=9, type<=6) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #285 `city <- (addr<=8, class<=4, name<=10, type<=5) [RHS<=10]` | #293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #286 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #289, #292 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #287 `city <- (addr<=10, class<=12, name<=6, type<=6) [RHS<=10]` | #318 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #288 `city <- (addr<=9, class<=12, name<=7, type<=6) [RHS<=10]` | #319 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #327 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #290 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #296 `city <- (name<=2, phone<=6, type<=6) [RHS<=10]` | #324, #337 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 10 | #310 `city <- (addr<=1, type<=6) [RHS<=10]` | #300 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #303 `city <- (addr<=10, class<=2, phone<=6, type<=6) [RHS<=10]` | #308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #323 `city <- (class<=0, name<=12, type<=6) [RHS<=10]` | #328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #332 `city <- (addr<=12, phone<=3, type<=6) [RHS<=10]` | #355 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #341 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #345 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #342 `city <- (addr<=6, name<=4, type<=6) [RHS<=10]` | #358 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #343 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #360 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #350 `city <- (addr<=8, name<=7, phone<=5, type<=6) [RHS<=10]` | #359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #372 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #383 | condizione ridondante × 1 |
| RHS=city, soglia 8 | #384 `city <- (addr<=12, class<=1, name<=7, type<=5) [RHS<=8]` | #386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #390 `city <- (addr<=12, class<=1, name<=6, type<=5) [RHS<=5]` | #434, #435, #436, #482 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #391 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #439 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #392 `city <- (addr<=12, class<=1, name<=10, type<=4) [RHS<=5]` | #398, #399, #407, #408 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #393 `city <- (addr<=9, class<=12, name<=9, type<=1) [RHS<=5]` | #403, #442 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #394 `city <- (addr<=9, class<=12, name<=8, type<=4) [RHS<=5]` | #437, #438 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #451 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #396, #427 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #397 `city <- (addr<=10, class<=4, name<=10, type<=4) [RHS<=5]` | #404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #400 `city <- (addr<=9, class<=3, name<=12, type<=4) [RHS<=5]` | #440 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #452 `city <- (addr<=10, class<=2, type<=2) [RHS<=5]` | #401, #405, #453, #483 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #409 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #402, #410, #444, #457, #472 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=city, soglia 5 | #406 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | #443 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #413 `city <- (name<=9, phone<=3, type<=1) [RHS<=5]` | #474 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #414 `city <- (name<=12, phone<=2, type<=5) [RHS<=5]` | #421, #445, #448, #456 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=city, soglia 5 | #415 `city <- (name<=7, phone<=4, type<=3) [RHS<=5]` | #417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #416 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #446, #461 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #419 `city <- (addr<=12, class<=12, phone<=4, type<=5) [RHS<=5]` | #418, #432 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #422 `city <- (addr<=10, class<=2, phone<=6, type<=5) [RHS<=5]` | #423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #424 `city <- (addr<=7, class<=12, phone<=6, type<=5) [RHS<=5]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #450 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #425 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #431 `city <- (addr<=9, class<=12, name<=11, phone<=6, type<=5) [RHS<=5]` | #441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #460 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #468 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #463 `city <- (addr<=6, name<=4, type<=5) [RHS<=5]` | #470 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #469 `city <- (addr<=10, name<=7, phone<=5, type<=4) [RHS<=5]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #475 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #510 `phone <- (addr<=12, type<=1) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #538 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #543 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #541, #548 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #542 `phone <- (addr<=12, city<=5, name<=6) [RHS<=10]` | #546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #547 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #598 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #551 `phone <- (name<=1) [RHS<=10]` | #569 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #556 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #577 `phone <- (addr<=10, class<=10) [RHS<=10]` | #573 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #584 `phone <- (addr<=12, name<=5, type<=1) [RHS<=10]` | #597 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #596 `phone <- (addr<=11, city<=11, name<=8, type<=2) [RHS<=10]` | #617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #599 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #602 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #607 `phone <- (addr<=12, city<=5, name<=12, type<=3) [RHS<=10]` | #616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #618 `phone <- (addr<=12, city<=9, class<=3, type<=6) [RHS<=9]` | #634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #620 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #626 `phone <- (addr<=12, city<=4, class<=2) [RHS<=9]` | #629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #627 `phone <- (addr<=6, city<=9, class<=12) [RHS<=9]` | #628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #633 `phone <- (addr<=12, class<=3, name<=9, type<=8) [RHS<=9]` | #631, #666, #671 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #635, #665, #667, #672 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #661 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #639 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #640, #662 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #642 `phone <- (addr<=9, class<=12, name<=11, type<=5) [RHS<=9]` | #641, #643, #668 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #664 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #647 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #714 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #654 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #658 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #657, #660, #720 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #676, #697, #709, #722 | condizione ridondante × 4 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #706 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #674 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #687 `phone <- (addr<=8, class<=12, type<=4) [RHS<=9]` | #689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #707 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #725 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #710 `phone <- (addr<=12, name<=3, type<=4) [RHS<=9]` | #715, #717, #724 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #719 `phone <- (addr<=12, city<=7, name<=4, type<=9) [RHS<=9]` | #721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #728 `phone <- (addr<=11, city<=4, class<=3, type<=6) [RHS<=8]` | #803 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #729 `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]` | #752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #838 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #730, #734, #836, #839, #841 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #837 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #731, #735 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #733 `phone <- (addr<=10, city<=4, class<=3, type<=9) [RHS<=8]` | #791, #812 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #844 `phone <- (addr<=12, class<=3, type<=2) [RHS<=8]` | #737, #739 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #738 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #756, #864, #866, #867, #870, #881 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=phone, soglia 8 | #840 `phone <- (addr<=12, class<=2, type<=3) [RHS<=8]` | #740 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #743 `phone <- (addr<=9, class<=12, name<=12, type<=3) [RHS<=8]` | #819 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #751, #805, #810 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #748 `phone <- (addr<=12, class<=1, name<=9, type<=7) [RHS<=8]` | #788, #793, #798, #799, #800, #822 | condizione ridondante × 6 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #814, #825 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #753 `phone <- (addr<=12, class<=2, name<=7, type<=10) [RHS<=8]` | #790 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #754 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #759, #821 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #755, #851 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #757 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #804 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #758 `phone <- (addr<=12, class<=3, name<=7, type<=9) [RHS<=8]` | #809 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #760 `phone <- (addr<=12, class<=3, name<=8, type<=7) [RHS<=8]` | #783, #795, #797, #801, #815, #828 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=phone, soglia 8 | #835 `phone <- (addr<=3, name<=5) [RHS<=8]` | #764, #765, #766, #777, #847, #857, #859, #868 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #769 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #882, #883 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #772 `phone <- (city<=7, class<=1, name<=5) [RHS<=8]` | #877 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #853 `phone <- (addr<=12, class<=11, name<=4) [RHS<=8]` | #773, #824, #852 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #832 `phone <- (addr<=2, name<=7) [RHS<=8]` | #775 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #776 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #778 `phone <- (addr<=9, city<=9, name<=3) [RHS<=8]` | #872 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #827 `phone <- (addr<=9, city<=4, class<=4, name<=11) [RHS<=8]` | #782 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #784 `phone <- (addr<=10, city<=11, class<=2, name<=11, type<=10) [RHS<=8]` | #813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #829 `phone <- (addr<=11, city<=4, class<=3, name<=11) [RHS<=8]` | #785, #796, #802, #811 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #786 `phone <- (addr<=9, city<=12, class<=11, name<=12, type<=5) [RHS<=8]` | #816, #817, #818 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #823 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #789, #792, #794, #820 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #807 `phone <- (addr<=8, city<=12, class<=6, name<=12, type<=8) [RHS<=8]` | #806, #808 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #855 `phone <- (addr<=6, class<=5, name<=12) [RHS<=8]` | #830 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #850 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #858 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #865 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #860 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #862, #869, #874 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #873 `phone <- (addr<=9, city<=11, name<=5, type<=1) [RHS<=8]` | #875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #876 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #933 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #885 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #886 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #887, #893, #894, #895, #896, #897 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3 |
| RHS=phone, soglia 7 | #982 `phone <- (addr<=1, type<=1) [RHS<=7]` | #888, #889, #905, #907, #908, #922, #929, #930, #939, #941, #959, #960, #1000, #1001, #1007 | condizione ridondante × 15 |
| RHS=phone, soglia 7 | #935 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #890 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #892 `phone <- (city<=7, class<=1, name<=8, type<=5) [RHS<=7]` | #898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #899 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #976 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #900 `phone <- (addr<=4, city<=4, class<=1) [RHS<=7]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #901 `phone <- (addr<=2, city<=4, class<=12) [RHS<=7]` | #985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #904 `phone <- (addr<=10, class<=2, name<=12, type<=4) [RHS<=7]` | #902, #906, #940, #971 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #988 `phone <- (addr<=5, class<=3, type<=4) [RHS<=7]` | #903, #968 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #909 `phone <- (addr<=11, class<=3, name<=7, type<=5) [RHS<=7]` | #910, #911, #925, #928, #942, #943, #945, #966, #970 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=phone, soglia 7 | #912 `phone <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=7]` | #950, #967 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1002 `phone <- (addr<=4, name<=5, type<=2) [RHS<=7]` | #914, #918, #927, #957 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #916 `phone <- (addr<=6, class<=12, name<=12, type<=2) [RHS<=7]` | #917, #955, #964 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #991 `phone <- (city<=6, name<=1) [RHS<=7]` | #921, #931, #937, #993 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #923 `phone <- (addr<=8, class<=12, name<=8, type<=2) [RHS<=7]` | #926, #951, #952, #953 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #924 `phone <- (addr<=8, class<=8, name<=12, type<=1) [RHS<=7]` | #947 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #932 `phone <- (city<=7, class<=12, name<=3) [RHS<=7]` | #934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #936 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1004 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #944 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1005 `phone <- (addr<=4, city<=4, class<=4, type<=6) [RHS<=7]` | #946 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #956 `phone <- (addr<=9, city<=4, class<=12, name<=12, type<=1) [RHS<=7]` | #965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #977 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #961, #963, #980 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #962 `phone <- (addr<=10, city<=4, class<=1, name<=12, type<=6) [RHS<=7]` | #969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #972 `phone <- (addr<=12, city<=4, class<=1, name<=6) [RHS<=7]` | #978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #973, #974, #996, #997 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #981 `phone <- (addr<=0, type<=7) [RHS<=7]` | #995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #986 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #987, #989, #990 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #992 `phone <- (city<=4, name<=2) [RHS<=7]` | #1003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1006 `phone <- (class<=0) [RHS<=7]` | #994 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1049 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1009, #1046 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1045 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1010, #1027, #1028, #1029, #1032, #1043, #1044, #1048, #1051 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1026 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #1011, #1012, #1013, #1014, #1015, #1016, #1017, #1018, #1019, #1020, #1021, #1022, #1023, #1024, #1025, #1030, #1031, #1033, #1034, #1035, #1036, #1037, #1039, #1040, #1041, #1042, #1052, #1053 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1091 `phone <- (addr<=1, class<=12, type<=6) [RHS<=5]` | #1054, #1090, #1093, #1094 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 5 | #1099 `phone <- (addr<=2, name<=5, type<=2) [RHS<=5]` | #1055, #1056, #1058, #1060, #1061, #1062, #1063, #1064, #1065, #1066, #1067, #1068, #1069, #1070, #1071, #1072, #1073, #1074, #1075, #1076, #1078, #1079, #1080, #1082, #1083, #1084, #1085 | condizione ridondante × 27 |
| RHS=phone, soglia 5 | #1097 `phone <- (addr<=0, class<=11, name<=12) [RHS<=5]` | #1057 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1092 `phone <- (addr<=2, class<=10, type<=2) [RHS<=5]` | #1059 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1077, #1081, #1086, #1089, #1095, #1096, #1098, #1100 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1102 `phone <- (city<=8, class<=5, name<=3, type<=1) [RHS<=5]` | #1103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1104 `phone <- (city<=4, class<=0) [RHS<=4]` | #1105, #1106, #1108, #1109, #1110, #1111, #1112, #1113, #1114, #1115, #1117, #1119, #1120, #1121, #1122, #1123, #1124, #1125 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1116, #1126, #1127 | condizione ridondante × 3 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1143 `phone <- (class<=12, name<=2, type<=5) [RHS<=2]` | #1130, #1134, #1135, #1136, #1137, #1140, #1147 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1144 `phone <- (addr<=0, name<=0) [RHS<=2]` | #1131, #1132, #1133, #1138, #1139, #1141, #1142, #1146, #1148, #1149, #1150, #1151, #1152, #1153 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=phone, soglia 1 | #1154 `phone <- (addr<=1, city<=4, class<=10, type<=5) [RHS<=1]` | #1157, #1163, #1164, #1165, #1166, #1168, #1169 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 1 | #1158 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1155, #1156, #1159, #1160, #1161, #1162, #1167, #1170, #1171 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 6 | #1179 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1180 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1188 `class <- (name<=12, phone<=1, type<=2) [RHS<=1]` | #1192, #1197, #1199, #1200 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1194 `class <- (name<=1, phone<=5) [RHS<=1]` | #1189 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1195 `class <- (city<=6, name<=10, phone<=1, type<=5) [RHS<=1]` | #1190, #1191, #1203 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1196 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1202, #1204 | condizione ridondante × 2 |
| RHS=class, soglia 0 | #1226 `class <- (addr<=12, name<=1) [RHS<=0]` | #1205, #1206, #1207, #1227, #1254 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1208 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1211, #1212, #1213, #1217, #1219, #1231, #1238, #1239, #1240, #1241, #1242, #1243, #1246, #1247, #1248, #1249 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1209 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1215, #1220, #1233, #1234, #1257, #1258, #1259, #1260 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1210 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #1216, #1218, #1230, #1244, #1251, #1253 | condizione ridondante × 6 |
| RHS=class, soglia 0 | #1221 `class <- (name<=0, phone<=6) [RHS<=0]` | #1223, #1224, #1229, #1232, #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1236 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1237, #1250, #1255, #1256, #1261 | condizione ridondante × 5 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 486 | `phone <- (type<=12) [RHS<=12]` | 23269 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 14447 |

Copertura: Cov(A→B) = 50.48%, Cov(B→A) = 89.15%; il minimo è 50.48%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 724 regole riduce il termine quadratico di circa **3.0 volte** ((1262/724)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 14 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_155_2/soglia_12/rfd_potate_restaurant_155_2_soglia_12.csv`
