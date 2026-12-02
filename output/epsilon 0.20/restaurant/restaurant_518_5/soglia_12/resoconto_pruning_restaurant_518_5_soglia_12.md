# Potatura semantica delle RFD — restaurant_518_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_518_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 860 |
| RFD rimosse | 402 |
| Riduzione | 31.9% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 860 |
| Cluster con più di una RFD | 213 |
| Cluster da una sola RFD | 647 |
| RFD con donor set vuoto (non fuse) | 43 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.15x |

## Lettura del risultato

La riduzione è 31.9% (402 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 213 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 2 regole; rappresentante scelta: #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 746 | `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | 4 | 40 | 0.0000 | 0.0000 | **rappresentante** |
| 805 | `phone <- (addr<=6, city<=11, class<=8, name<=12, type<=9) [RHS<=8]` | 5 | 35 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #805 ha 5 attributi LHS contro 4 di #746, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=5. Cluster di 13 regole; rappresentante scelta: #409 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 409 | `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | 3 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 410 | `city <- (name<=3, phone<=5, type<=5) [RHS<=5]` | 3 | 4 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 414 | `city <- (name<=12, phone<=2, type<=5) [RHS<=5]` | 3 | 5 | 1.4000 | 0.2000 | sbilanciata (somma distanze 1.4000 contro 0.2000) |
| 461 | `city <- (addr<=12, name<=1, type<=6) [RHS<=5]` | 3 | 5 | 1.2000 | 0.0000 | sbilanciata (somma distanze 1.2000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #409 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #414 (1.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #35 `city <- (addr<=9, class<=12, name<=7) [RHS<=12]` | #19 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #40 `city <- (addr<=7, class<=1) [RHS<=12]` | #94 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #75 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #92 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #82 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #99 `city <- (addr<=8, class<=12, phone<=6) [RHS<=12]` | #83 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #122 `city <- (addr<=12, class<=12, name<=10, type<=3) [RHS<=11]` | #123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #183 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #125 `city <- (addr<=12, class<=12, name<=7, type<=5) [RHS<=11]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #129 `city <- (addr<=10, class<=12, name<=6, type<=9) [RHS<=11]` | #176 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #207 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #132, #208 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #136 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #137 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #139 `city <- (addr<=12, class<=7, name<=10, type<=4) [RHS<=11]` | #184 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #142 `city <- (name<=3, phone<=5, type<=9) [RHS<=11]` | #234, #249 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #196 `city <- (class<=12, name<=4, type<=9) [RHS<=11]` | #144, #275 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #148, #199, #226, #233 | condizione ridondante × 4 |
| RHS=city, soglia 11 | #164 `city <- (name<=2, type<=5) [RHS<=11]` | #149, #150, #203 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #204 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #158 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #211 `city <- (addr<=6, class<=10, type<=9) [RHS<=11]` | #161 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #171 `city <- (addr<=12, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #188 `city <- (addr<=12, class<=2, name<=12, phone<=6, type<=6) [RHS<=11]` | #194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #217 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #223 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #224 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #225 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #248 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #238 `city <- (addr<=12, name<=7, phone<=5, type<=4) [RHS<=11]` | #243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #265 `city <- (class<=12, name<=6, phone<=6, type<=6) [RHS<=11]` | #268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #266 `city <- (class<=12, name<=5, phone<=7, type<=9) [RHS<=11]` | #272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #269 `city <- (class<=11, name<=6, phone<=6, type<=9) [RHS<=11]` | #270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #271 `city <- (class<=7, name<=6, phone<=8, type<=6) [RHS<=11]` | #273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #274 `city <- (class<=5, name<=9, phone<=5, type<=9) [RHS<=11]` | #276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #278 `city <- (addr<=12, class<=1, name<=7, type<=6) [RHS<=10]` | #308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #309 `city <- (name<=1, type<=6) [RHS<=10]` | #280, #296, #322, #323, #324, #328, #337, #345, #361 | condizione ridondante × 9 |
| RHS=city, soglia 10 | #281 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #311 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #282 `city <- (addr<=7, class<=12, name<=10, type<=5) [RHS<=10]` | #320 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #283 `city <- (addr<=9, class<=12, name<=9, type<=4) [RHS<=10]` | #314 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #284 `city <- (addr<=7, class<=12, name<=9, type<=6) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #327 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #286, #290, #292, #295 | condizione ridondante × 4 |
| RHS=city, soglia 10 | #287 `city <- (addr<=10, class<=12, name<=6, type<=6) [RHS<=10]` | #318 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #288 `city <- (addr<=9, class<=12, name<=7, type<=6) [RHS<=10]` | #319 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #325 `city <- (addr<=2, class<=12, type<=6) [RHS<=10]` | #291, #329, #350, #359 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #298 `city <- (name<=4, phone<=5, type<=6) [RHS<=10]` | #293, #349 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #303 `city <- (addr<=10, class<=2, phone<=6, type<=6) [RHS<=10]` | #307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #342 `city <- (addr<=6, name<=4, type<=6) [RHS<=10]` | #333, #358, #363 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 10 | #343 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #360 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #365 `city <- (class<=1, name<=6, phone<=7, type<=6) [RHS<=10]` | #367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #372 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #383 | condizione ridondante × 1 |
| RHS=city, soglia 8 | #384 `city <- (addr<=12, class<=1, name<=7, type<=5) [RHS<=8]` | #386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #412 `city <- (name<=4, phone<=5, type<=4) [RHS<=5]` | #390, #398, #401, #408, #423, #435, #436, #452, #465, #476 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=city, soglia 5 | #391 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #439 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #392 `city <- (addr<=12, class<=1, name<=10, type<=4) [RHS<=5]` | #422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #393 `city <- (addr<=9, class<=12, name<=9, type<=1) [RHS<=5]` | #442 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #394 `city <- (addr<=9, class<=12, name<=8, type<=4) [RHS<=5]` | #438 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #395 `city <- (addr<=9, class<=8, name<=10, type<=1) [RHS<=5]` | #396, #403 | sbilanciata × 2 |
| RHS=city, soglia 5 | #462 `city <- (addr<=2, name<=9, type<=5) [RHS<=5]` | #399, #407, #427 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #409 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #402, #410, #414, #416, #444, #445, #446, #448, #456, #457, #461, #472 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=city, soglia 5 | #404 `city <- (addr<=9, class<=6, name<=11, type<=4) [RHS<=5]` | #437, #440 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #453 `city <- (addr<=12, class<=1, type<=2) [RHS<=5]` | #405 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #406 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | #443 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #413 `city <- (name<=9, phone<=3, type<=1) [RHS<=5]` | #417, #474 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #421 `city <- (addr<=10, class<=4, phone<=5, type<=5) [RHS<=5]` | #434 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #455 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #425 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #450 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #426 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #431 `city <- (addr<=9, class<=12, name<=11, phone<=6, type<=5) [RHS<=5]` | #441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #451 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #463, #470, #471, #475 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 5 | #460 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #468 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #481 `city <- (class<=12, name<=8, phone<=4, type<=5) [RHS<=5]` | #482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #513 `phone <- (addr<=10, name<=8) [RHS<=11]` | #498 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #511 `phone <- (addr<=10, type<=4) [RHS<=11]` | #502 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #510 `phone <- (addr<=12, type<=1) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #534 `phone <- (addr<=10, city<=11, name<=5) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #538 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #541 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #543, #548 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #542 `phone <- (addr<=12, city<=5, name<=6) [RHS<=10]` | #546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #547 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #598 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #556 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #577 `phone <- (addr<=10, class<=10) [RHS<=10]` | #573 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #595 `phone <- (addr<=9, city<=9, name<=9, type<=4) [RHS<=10]` | #608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #599 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #602 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #607 `phone <- (addr<=12, city<=5, name<=12, type<=3) [RHS<=10]` | #616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #620 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #629 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #624 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #627 `phone <- (addr<=6, city<=9, class<=12) [RHS<=9]` | #628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #633 `phone <- (addr<=12, class<=3, name<=9, type<=8) [RHS<=9]` | #666 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #661 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #639 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #640, #662 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #642 `phone <- (addr<=9, class<=12, name<=11, type<=5) [RHS<=9]` | #641, #668 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #664 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #714 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #654 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #658 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #657, #660 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #665 `phone <- (addr<=12, city<=9, class<=3, name<=12, type<=8) [RHS<=9]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #676, #697 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #706 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #672, #674 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #707 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #725 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #709 `phone <- (addr<=9, name<=3, type<=7) [RHS<=9]` | #722 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #711 `phone <- (class<=12, name<=3) [RHS<=9]` | #712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #715 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #723 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #716, #720 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #717 `phone <- (addr<=9, city<=11, name<=4, type<=5) [RHS<=9]` | #718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #719 `phone <- (addr<=12, city<=7, name<=4, type<=9) [RHS<=9]` | #721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #730 `phone <- (addr<=11, city<=12, class<=1, type<=5) [RHS<=8]` | #734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #738 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #743 `phone <- (addr<=9, class<=12, name<=12, type<=3) [RHS<=8]` | #744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #808 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #805 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #748 `phone <- (addr<=12, class<=1, name<=9, type<=7) [RHS<=8]` | #788, #793, #798, #799, #800 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #814 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #753 `phone <- (addr<=12, class<=2, name<=7, type<=10) [RHS<=8]` | #758, #790, #809 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #754 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #851 `phone <- (addr<=12, class<=12, name<=3) [RHS<=8]` | #755 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #757 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #804 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #760 `phone <- (addr<=12, class<=3, name<=8, type<=7) [RHS<=8]` | #815 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #847 `phone <- (city<=7, name<=1) [RHS<=8]` | #764, #765, #845 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #766 `phone <- (city<=9, name<=1, type<=9) [RHS<=8]` | #879 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #769 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #772, #883 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #773 `phone <- (city<=8, class<=12, name<=3) [RHS<=8]` | #878 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #779 `phone <- (addr<=11, city<=8, name<=3) [RHS<=8]` | #776, #872 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #778, #863 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #783 `phone <- (addr<=11, city<=11, class<=3, name<=10, type<=7) [RHS<=8]` | #801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #784 `phone <- (addr<=10, city<=11, class<=2, name<=11, type<=10) [RHS<=8]` | #811, #813, #820 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #802 `phone <- (addr<=11, city<=10, class<=3, name<=12, type<=7) [RHS<=8]` | #785, #803 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #818 `phone <- (addr<=9, city<=9, class<=12, name<=12, type<=5) [RHS<=8]` | #786, #816 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #789 `phone <- (addr<=12, city<=8, class<=2, name<=12, type<=7) [RHS<=8]` | #792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #791 `phone <- (addr<=10, city<=8, class<=3, name<=12, type<=8) [RHS<=8]` | #812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #794 `phone <- (addr<=12, city<=4, class<=2, name<=12, type<=9) [RHS<=8]` | #796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #797 `phone <- (addr<=12, city<=7, class<=3, name<=10, type<=8) [RHS<=8]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #852 `phone <- (addr<=10, class<=12, name<=4) [RHS<=8]` | #824, #853 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #832 `phone <- (addr<=2, name<=7) [RHS<=8]` | #857 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #840 `phone <- (addr<=12, class<=2, type<=3) [RHS<=8]` | #844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #842 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #850 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #858 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #865, #875 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #859 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #868 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #862 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #864, #867, #874 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #866 `phone <- (addr<=12, city<=9, name<=3, type<=2) [RHS<=8]` | #869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #876 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #877, #880 | sbilanciata × 2 |
| RHS=phone, soglia 7 | #886 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #887, #893, #896, #898 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=phone, soglia 7 | #888 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #933 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #891, #935 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #895 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #986 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #903, #989 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #904 `phone <- (addr<=10, class<=2, name<=12, type<=4) [RHS<=7]` | #913, #940, #971 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #905 `phone <- (addr<=8, class<=1, name<=12, type<=5) [RHS<=7]` | #968 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #906 `phone <- (addr<=12, class<=2, name<=7, type<=5) [RHS<=7]` | #909, #942 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #908 `phone <- (addr<=12, class<=3, name<=6, type<=5) [RHS<=7]` | #929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #912 `phone <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=7]` | #967 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #915 `phone <- (addr<=4, class<=8, name<=12, type<=5) [RHS<=7]` | #919, #920 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #917 `phone <- (addr<=7, class<=12, name<=12, type<=1) [RHS<=7]` | #955, #964, #965 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #921 `phone <- (addr<=12, class<=12, name<=3, type<=7) [RHS<=7]` | #973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #925 `phone <- (addr<=8, class<=4, name<=12, type<=3) [RHS<=7]` | #966 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #991 `phone <- (city<=6, name<=1) [RHS<=7]` | #931, #932, #934, #993, #1003 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #939 `phone <- (addr<=11, city<=12, class<=1, name<=11, type<=5) [RHS<=7]` | #941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #947 `phone <- (addr<=9, city<=4, class<=9, name<=12, type<=2) [RHS<=7]` | #956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #975 `phone <- (addr<=3, city<=4, class<=12, name<=11) [RHS<=7]` | #976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #982 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1000 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #996, #997 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #995 `phone <- (addr<=1, class<=12) [RHS<=7]` | #985 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1049 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1009, #1046 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1011 `phone <- (addr<=12, class<=3, name<=5, type<=3) [RHS<=6]` | #1014, #1015, #1016, #1017, #1018, #1019, #1020, #1023, #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=phone, soglia 6 | #1012 `phone <- (addr<=5, class<=7, name<=9, type<=1) [RHS<=6]` | #1053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1047 `phone <- (addr<=2, class<=12, type<=2) [RHS<=6]` | #1013, #1021, #1022 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1027 `phone <- (addr<=12, city<=7, name<=2) [RHS<=6]` | #1028, #1051 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 6 | #1043 `phone <- (addr<=2, city<=4, class<=10, name<=7) [RHS<=6]` | #1029, #1032, #1044 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1037 `phone <- (addr<=3, city<=4, class<=4, name<=12, type<=2) [RHS<=6]` | #1040, #1041, #1042 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 5 | #1055 `phone <- (addr<=6, class<=3, name<=8, type<=2) [RHS<=5]` | #1056, #1058, #1059, #1060, #1061, #1062, #1064, #1066, #1067, #1069, #1070, #1071, #1072, #1073, #1075, #1076, #1078, #1079, #1080, #1083, #1085, #1103 | a parità di distanza, si tiene la prima nell'ordine del file × 20; condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1090 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1057, #1091, #1093, #1094 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1065 `phone <- (addr<=5, class<=7, name<=8, type<=2) [RHS<=5]` | #1068, #1074, #1082, #1084, #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1098 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #1077, #1100 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1087 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1099 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1089, #1095 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1096 `phone <- (addr<=1, class<=11, name<=11) [RHS<=5]` | #1097, #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 4 | #1106 `phone <- (addr<=1, class<=11, name<=11, type<=12) [RHS<=4]` | #1105, #1108 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1109 `phone <- (city<=6, name<=0, type<=10) [RHS<=4]` | #1115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1112 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1120, #1121, #1122, #1123, #1124 | condizione ridondante × 5 |
| RHS=phone, soglia 4 | #1114 `phone <- (addr<=9, name<=2) [RHS<=4]` | #1113, #1125 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1116 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1127 `phone <- (addr<=0, city<=5, class<=5) [RHS<=4]` | #1126 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1130 `phone <- (city<=8, class<=4, name<=3, type<=1) [RHS<=2]` | #1134, #1136, #1137, #1140 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1148 `phone <- (addr<=0, class<=1, type<=9) [RHS<=2]` | #1131, #1132, #1133, #1146 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 2 | #1145 `phone <- (addr<=1, class<=10, type<=5) [RHS<=2]` | #1135 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1149 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #1138, #1150, #1152 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1139 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1144 `phone <- (addr<=0, name<=0) [RHS<=2]` | #1151, #1153 | condizione ridondante × 2 |
| RHS=phone, soglia 1 | #1154 `phone <- (addr<=1, city<=4, class<=10, type<=5) [RHS<=1]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1156 `phone <- (addr<=0, city<=4, class<=1, type<=9) [RHS<=1]` | #1161, #1162 | condizione ridondante × 2 |
| RHS=phone, soglia 1 | #1159 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #1170, #1171 | condizione ridondante × 2 |
| RHS=class, soglia 6 | #1179 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1180 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1188 `class <- (name<=12, phone<=1, type<=2) [RHS<=1]` | #1195 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1194 `class <- (name<=1, phone<=5) [RHS<=1]` | #1189 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1202 `class <- (addr<=1, name<=12, phone<=3, type<=8) [RHS<=1]` | #1190, #1203, #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=class, soglia 0 | #1226 `class <- (addr<=12, name<=1) [RHS<=0]` | #1205, #1206, #1207, #1227, #1228, #1254 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1208 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1211, #1212, #1213, #1230, #1231 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1235 `class <- (city<=6, name<=0) [RHS<=0]` | #1209, #1215, #1229, #1232, #1233, #1234 | condizione ridondante × 6 |
| RHS=class, soglia 0 | #1236 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1218, #1220, #1237, #1244, #1250, #1251, #1253, #1255, #1257, #1258, #1259, #1260 | condizione ridondante × 12 |
| RHS=class, soglia 0 | #1221 `class <- (name<=0, phone<=6) [RHS<=0]` | #1222, #1223, #1224 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=class, soglia 0 | #1245 `class <- (addr<=7, name<=10, phone<=2, type<=6) [RHS<=0]` | #1252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1256 `class <- (addr<=12, name<=2, phone<=8, type<=9) [RHS<=0]` | #1261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 487 | `phone <- (city<=12) [RHS<=12]` | 70989 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 47323 |

Copertura: Cov(A→B) = 46.69%, Cov(B→A) = 98.82%; il minimo è 46.69%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 860 regole riduce il termine quadratico di circa **2.2 volte** ((1262/860)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 43 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_518_5/soglia_12/rfd_potate_restaurant_518_5_soglia_12.csv`
