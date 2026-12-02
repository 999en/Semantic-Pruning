# Potatura semantica delle RFD — restaurant_518_4, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_518_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 908 |
| RFD rimosse | 354 |
| Riduzione | 28.1% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 908 |
| Cluster con più di una RFD | 220 |
| Cluster da una sola RFD | 688 |
| RFD con donor set vuoto (non fuse) | 72 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.93x |

## Lettura del risultato

La riduzione è 28.1% (354 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 220 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 5 regole; rappresentante scelta: #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 637 | `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | 4 | 79 | 0.5195 | 0.0000 | **rappresentante** |
| 639 | `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | 4 | 75 | 0.6618 | 0.1646 | sbilanciata (somma distanze 0.6618 contro 0.5195) |
| 661 | `phone <- (addr<=9, city<=11, class<=9, name<=11, type<=9) [RHS<=9]` | 5 | 44 | 0.5374 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #661 ha 5 attributi LHS contro 4 di #637, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=7. Cluster di 6 regole; rappresentante scelta: #917 `phone <- (addr<=7, class<=12, name<=12, type<=1) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 916 | `phone <- (addr<=6, class<=12, name<=12, type<=2) [RHS<=7]` | 4 | 9 | 0.9000 | 0.1000 | sbilanciata (somma distanze 0.9000 contro 0.1000) |
| 917 | `phone <- (addr<=7, class<=12, name<=12, type<=1) [RHS<=7]` | 4 | 10 | 0.1000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #917 ha la somma di distanze minima (0.1000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #916 (0.9000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #9 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #77 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #12 `city <- (addr<=12, class<=7, name<=8, phone<=7) [RHS<=12]` | #24 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #18 `city <- (addr<=12, class<=2, name<=10, phone<=7) [RHS<=12]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #40 `city <- (addr<=7, class<=1) [RHS<=12]` | #94 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #42 `city <- (addr<=6, class<=10) [RHS<=12]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #54 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #56 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #107 `city <- (addr<=9, name<=9, type<=4) [RHS<=12]` | #57 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #58 `city <- (addr<=12, name<=10, phone<=7, type<=1) [RHS<=12]` | #72 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #120 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #67 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #115 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #68 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #69, #75 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #114 `city <- (addr<=6, name<=8, type<=8) [RHS<=12]` | #78 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #92 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #82 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #99 `city <- (addr<=8, class<=12, phone<=6) [RHS<=12]` | #83 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #183 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #125 `city <- (addr<=12, class<=12, name<=7, type<=5) [RHS<=11]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #128 `city <- (addr<=12, class<=11, name<=5, type<=9) [RHS<=11]` | #126, #178 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #129 `city <- (addr<=10, class<=12, name<=6, type<=9) [RHS<=11]` | #176, #177 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #136 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #137 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #148, #149, #199 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #204 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #158 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #211 `city <- (addr<=6, class<=10, type<=9) [RHS<=11]` | #161 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #171 `city <- (addr<=12, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #172 `city <- (addr<=12, class<=7, name<=8, phone<=7, type<=9) [RHS<=11]` | #175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #184 `city <- (addr<=12, class<=7, name<=10, phone<=7, type<=5) [RHS<=11]` | #193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #195 `city <- (class<=12, name<=5, type<=5) [RHS<=11]` | #267 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #196 `city <- (class<=12, name<=4, type<=9) [RHS<=11]` | #275 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #200 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #226 `city <- (addr<=12, name<=2, type<=9) [RHS<=11]` | #203, #249 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #213 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #217 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #222 `city <- (addr<=6, name<=4, type<=9) [RHS<=11]` | #239 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #224 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #225 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #227, #248 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #234 `city <- (addr<=12, name<=4, phone<=5, type<=9) [RHS<=11]` | #251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #241 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #258 `city <- (addr<=9, name<=12, phone<=4, type<=3) [RHS<=11]` | #259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #271 `city <- (class<=7, name<=6, phone<=8, type<=6) [RHS<=11]` | #273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #281 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #279, #311 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 10 | #337 `city <- (addr<=12, name<=2, type<=6) [RHS<=10]` | #280, #361 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #282 `city <- (addr<=7, class<=12, name<=10, type<=5) [RHS<=10]` | #294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #283 `city <- (addr<=9, class<=12, name<=9, type<=4) [RHS<=10]` | #314 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #284 `city <- (addr<=7, class<=12, name<=9, type<=6) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #286 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #287 `city <- (addr<=10, class<=12, name<=6, type<=6) [RHS<=10]` | #318 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #288 `city <- (addr<=9, class<=12, name<=7, type<=6) [RHS<=10]` | #319 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #327 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #290 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #329 `city <- (addr<=8, class<=1, type<=6) [RHS<=10]` | #291 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #309 `city <- (name<=1, type<=6) [RHS<=10]` | #296, #322, #323, #324 | condizione ridondante × 4 |
| RHS=city, soglia 10 | #304 `city <- (addr<=12, class<=2, phone<=5, type<=6) [RHS<=10]` | #315 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #333 `city <- (addr<=2, phone<=5, type<=6) [RHS<=10]` | #325, #328 | sbilanciata × 2 |
| RHS=city, soglia 10 | #332 `city <- (addr<=12, phone<=3, type<=6) [RHS<=10]` | #355 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #342 `city <- (addr<=6, name<=4, type<=6) [RHS<=10]` | #358 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #343 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #360 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #349 `city <- (addr<=12, name<=4, phone<=5, type<=6) [RHS<=10]` | #363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #390 `city <- (addr<=12, class<=1, name<=6, type<=5) [RHS<=5]` | #399, #407, #435, #436 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=city, soglia 5 | #391 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #439 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #392 `city <- (addr<=12, class<=1, name<=10, type<=4) [RHS<=5]` | #408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #393 `city <- (addr<=9, class<=12, name<=9, type<=1) [RHS<=5]` | #442 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #394 `city <- (addr<=9, class<=12, name<=8, type<=4) [RHS<=5]` | #438 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #421 `city <- (addr<=10, class<=4, phone<=5, type<=5) [RHS<=5]` | #398, #434 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #450 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #400, #425 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #452 `city <- (addr<=10, class<=2, type<=2) [RHS<=5]` | #401 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #448 `city <- (addr<=12, class<=0, type<=5) [RHS<=5]` | #402, #456, #457, #472 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=city, soglia 5 | #404 `city <- (addr<=9, class<=6, name<=11, type<=4) [RHS<=5]` | #440 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #453 `city <- (addr<=12, class<=1, type<=2) [RHS<=5]` | #405 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #406 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | #443 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #409 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #410, #444, #445, #481 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=city, soglia 5 | #416 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #422 `city <- (addr<=10, class<=2, phone<=6, type<=5) [RHS<=5]` | #426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #424 `city <- (addr<=7, class<=12, phone<=6, type<=5) [RHS<=5]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #451 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #427 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #431 `city <- (addr<=9, class<=12, name<=11, phone<=6, type<=5) [RHS<=5]` | #441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #460 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #468 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #475 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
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
| RHS=phone, soglia 10 | #559 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #577 `phone <- (addr<=10, class<=10) [RHS<=10]` | #573 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #599 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #602 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #607 `phone <- (addr<=12, city<=5, name<=12, type<=3) [RHS<=10]` | #616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #620, #694 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #691 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #623 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #629 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #624 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #627 `phone <- (addr<=6, city<=9, class<=12) [RHS<=9]` | #628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #633 `phone <- (addr<=12, class<=3, name<=9, type<=8) [RHS<=9]` | #631, #666 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #667 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #639, #640, #661, #662 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 9 | #642 `phone <- (addr<=9, class<=12, name<=11, type<=5) [RHS<=9]` | #641, #668 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #664 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #714 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #654 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #658 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #657, #660 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #676 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #706 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #674 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #712 `phone <- (class<=5, name<=4) [RHS<=9]` | #680 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #687 `phone <- (addr<=8, class<=12, type<=4) [RHS<=9]` | #689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #707 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #725 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #715 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #717, #718, #724 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 9 | #723 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #716, #720 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #719 `phone <- (addr<=12, city<=7, name<=4, type<=9) [RHS<=9]` | #721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #729 `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]` | #731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #838 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #730, #734, #839 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #837 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #735 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #742 `phone <- (addr<=7, class<=12, name<=12, type<=5) [RHS<=8]` | #817 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #744 `phone <- (addr<=9, class<=9, name<=12, type<=4) [RHS<=8]` | #819 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #747, #808 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #805 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #749 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #782 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #814 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #751 `phone <- (addr<=7, class<=6, name<=12, type<=9) [RHS<=8]` | #807 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #753 `phone <- (addr<=12, class<=2, name<=7, type<=10) [RHS<=8]` | #758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #754 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #821 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #851 `phone <- (addr<=12, class<=12, name<=3) [RHS<=8]` | #755, #852, #853, #868 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=phone, soglia 8 | #757 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #804 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #759 `phone <- (addr<=8, class<=2, name<=11, type<=10) [RHS<=8]` | #784, #813 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #760 `phone <- (addr<=12, class<=3, name<=8, type<=7) [RHS<=8]` | #795, #815 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #845 `phone <- (city<=6, name<=2) [RHS<=8]` | #764 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #847 `phone <- (city<=7, name<=1) [RHS<=8]` | #765, #766 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #769 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #878, #882, #883 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #774 `phone <- (city<=4, class<=3, name<=5) [RHS<=8]` | #879 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #779 `phone <- (addr<=11, city<=8, name<=3) [RHS<=8]` | #776, #778, #872 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #797 `phone <- (addr<=12, city<=7, class<=3, name<=10, type<=8) [RHS<=8]` | #783, #801 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #785 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #786 `phone <- (addr<=9, city<=12, class<=11, name<=12, type<=5) [RHS<=8]` | #816, #818 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #788 `phone <- (addr<=11, city<=12, class<=1, name<=12, type<=7) [RHS<=8]` | #793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #789 `phone <- (addr<=12, city<=8, class<=2, name<=12, type<=7) [RHS<=8]` | #803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #790 `phone <- (addr<=12, city<=8, class<=2, name<=7, type<=10) [RHS<=8]` | #809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #791 `phone <- (addr<=10, city<=8, class<=3, name<=12, type<=8) [RHS<=8]` | #796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #792 `phone <- (addr<=12, city<=7, class<=2, name<=12, type<=8) [RHS<=8]` | #794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #800 `phone <- (addr<=12, city<=10, class<=1, name<=11, type<=7) [RHS<=8]` | #799, #822 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #802 `phone <- (addr<=11, city<=10, class<=3, name<=12, type<=7) [RHS<=8]` | #812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #806 `phone <- (addr<=8, city<=9, class<=8, name<=12, type<=8) [RHS<=8]` | #810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #855 `phone <- (addr<=6, class<=5, name<=12) [RHS<=8]` | #830 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #858 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #865, #873, #875 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #860 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #870 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #862 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #864, #867, #874 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #866 `phone <- (addr<=12, city<=9, name<=3, type<=2) [RHS<=8]` | #869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #886 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #887, #893 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #935 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #890 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #895 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #905 `phone <- (addr<=8, class<=1, name<=12, type<=5) [RHS<=7]` | #907 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #909 `phone <- (addr<=11, class<=3, name<=7, type<=5) [RHS<=7]` | #910, #911, #942, #943, #970 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #912 `phone <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=7]` | #950, #967 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #917 `phone <- (addr<=7, class<=12, name<=12, type<=1) [RHS<=7]` | #916, #955, #956, #964, #965 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=phone, soglia 7 | #918 `phone <- (addr<=8, class<=12, name<=6, type<=5) [RHS<=7]` | #928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #981 `phone <- (addr<=0, type<=7) [RHS<=7]` | #921 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #924 `phone <- (addr<=8, class<=8, name<=12, type<=1) [RHS<=7]` | #947 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #925 `phone <- (addr<=8, class<=4, name<=12, type<=3) [RHS<=7]` | #966 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #927 `phone <- (addr<=9, class<=12, name<=5, type<=5) [RHS<=7]` | #957 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #993 `phone <- (city<=7, name<=0) [RHS<=7]` | #931, #991 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #932 `phone <- (city<=7, class<=12, name<=3) [RHS<=7]` | #934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #936 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #974 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #939 `phone <- (addr<=11, city<=12, class<=1, name<=11, type<=5) [RHS<=7]` | #959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #940 `phone <- (addr<=10, city<=12, class<=2, name<=12, type<=5) [RHS<=7]` | #971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #941 `phone <- (addr<=11, city<=10, class<=1, name<=12, type<=5) [RHS<=7]` | #960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1005 `phone <- (addr<=4, city<=4, class<=4, type<=6) [RHS<=7]` | #946 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #951 `phone <- (addr<=9, city<=4, class<=12, name<=7, type<=4) [RHS<=7]` | #952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #977 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #961, #963 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #973, #996, #997 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #986 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1011 `phone <- (addr<=12, class<=3, name<=5, type<=3) [RHS<=6]` | #1015, #1020 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #1012 `phone <- (addr<=5, class<=7, name<=9, type<=1) [RHS<=6]` | #1031 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1047 `phone <- (addr<=2, class<=12, type<=2) [RHS<=6]` | #1013, #1022, #1040, #1041, #1052 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1014 `phone <- (addr<=12, class<=3, name<=4, type<=4) [RHS<=6]` | #1016, #1024, #1038, #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1019 `phone <- (addr<=6, class<=4, name<=10, type<=1) [RHS<=6]` | #1025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1021 `phone <- (addr<=4, class<=3, name<=12, type<=2) [RHS<=6]` | #1037, #1042 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1027 `phone <- (addr<=12, city<=7, name<=2) [RHS<=6]` | #1028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1043 `phone <- (addr<=2, city<=4, class<=10, name<=7) [RHS<=6]` | #1029, #1032 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1045 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1051 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1049 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1046, #1050 | condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1090 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1057 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1098 `phone <- (addr<=2, name<=4, type<=9) [RHS<=5]` | #1077, #1100 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1093, #1094, #1095, #1096 | condizione ridondante × 4 |
| RHS=phone, soglia 5 | #1089 `phone <- (addr<=0, name<=6) [RHS<=5]` | #1097 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1104 `phone <- (city<=4, class<=0) [RHS<=4]` | #1107 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1119 `phone <- (addr<=12, class<=0) [RHS<=4]` | #1105, #1120 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1106, #1108, #1116, #1122 | condizione ridondante × 4 |
| RHS=phone, soglia 4 | #1112 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1113, #1114, #1121, #1123, #1124, #1125 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1127 `phone <- (addr<=0, city<=5, class<=5) [RHS<=4]` | #1126 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1148 `phone <- (addr<=0, class<=1, type<=9) [RHS<=2]` | #1131, #1132, #1133, #1146 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 2 | #1145 `phone <- (addr<=1, class<=10, type<=5) [RHS<=2]` | #1135, #1147 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1149 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #1138, #1152 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1150 `phone <- (addr<=12, name<=2, type<=7) [RHS<=2]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1167 `phone <- (city<=4, class<=0, type<=9) [RHS<=1]` | #1154, #1155, #1157, #1160, #1163 | condizione ridondante × 5 |
| RHS=class, soglia 6 | #1179 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1180 | condizione ridondante × 1 |
| RHS=class, soglia 4 | #1181 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #1182 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1183 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #1186 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1188 `class <- (name<=12, phone<=1, type<=2) [RHS<=1]` | #1195 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1194 `class <- (name<=1, phone<=5) [RHS<=1]` | #1189 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1202 `class <- (addr<=1, name<=12, phone<=3, type<=8) [RHS<=1]` | #1190, #1204 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1197 `class <- (addr<=12, phone<=1, type<=2) [RHS<=1]` | #1199, #1200 | condizione ridondante × 2 |
| RHS=class, soglia 0 | #1205 `class <- (addr<=12, name<=2, phone<=5) [RHS<=0]` | #1225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1236 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1206, #1207, #1237, #1250, #1254, #1255, #1256, #1257, #1261 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=class, soglia 0 | #1208 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1211, #1212, #1213, #1230, #1231 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1209 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1233 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1210 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #1234 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1244 `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]` | #1218, #1253 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1258 `class <- (addr<=7, name<=9, phone<=2, type<=8) [RHS<=0]` | #1220, #1245, #1259, #1260 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=class, soglia 0 | #1221 `class <- (name<=0, phone<=6) [RHS<=0]` | #1222, #1223, #1224, #1229, #1232, #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1227 `class <- (addr<=9, name<=2) [RHS<=0]` | #1226, #1228 | sbilanciata × 2 |
| RHS=class, soglia 0 | #1238 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #1239, #1240, #1241, #1242, #1243, #1246, #1247, #1248, #1249 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 487 | `phone <- (city<=12) [RHS<=12]` | 74879 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 50204 |

Copertura: Cov(A→B) = 47.45%, Cov(B→A) = 98.59%; il minimo è 47.45%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 908 regole riduce il termine quadratico di circa **1.9 volte** ((1262/908)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 72 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_518_4/soglia_12/rfd_potate_restaurant_518_4_soglia_12.csv`
