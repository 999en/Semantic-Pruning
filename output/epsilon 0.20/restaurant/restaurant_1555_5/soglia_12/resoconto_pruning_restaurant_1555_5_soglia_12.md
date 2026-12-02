# Potatura semantica delle RFD — restaurant_1555_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_1555_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 914 |
| RFD rimosse | 348 |
| Riduzione | 27.6% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 914 |
| Cluster con più di una RFD | 183 |
| Cluster da una sola RFD | 731 |
| RFD con donor set vuoto (non fuse) | 228 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.91x |

## Lettura del risultato

La riduzione è 27.6% (348 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 183 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 2 regole; rappresentante scelta: #669 `phone <- (name<=0) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 669 | `phone <- (name<=0) [RHS<=9]` | 1 | 35 | 0.0000 | 0.0000 | **rappresentante** |
| 697 | `phone <- (city<=8, name<=1) [RHS<=9]` | 2 | 12 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #697 ha 2 attributi LHS contro 1 di #669, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=9. Cluster di 4 regole; rappresentante scelta: #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 653 | `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | 3 | 35 | 0.1111 | 0.0000 | **rappresentante** |
| 707 | `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | 3 | 31 | 0.3333 | 0.1111 | sbilanciata (somma distanze 0.3333 contro 0.1111) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #653 ha la somma di distanze minima (0.1111). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #707 (0.3333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #18 `city <- (addr<=12, class<=2, name<=10, phone<=7) [RHS<=12]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #25 `city <- (phone<=2) [RHS<=12]` | #80 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #40 `city <- (addr<=7, class<=1) [RHS<=12]` | #94 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #42 `city <- (addr<=6, class<=10) [RHS<=12]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #51 `city <- (addr<=9, phone<=4) [RHS<=12]` | #101 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #54 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #56 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #107 `city <- (addr<=9, name<=9, type<=4) [RHS<=12]` | #57 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #75 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #183 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #125 `city <- (addr<=12, class<=12, name<=7, type<=5) [RHS<=11]` | #181, #189 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #128, #178, #266, #267, #272 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=city, soglia 11 | #127 `city <- (addr<=12, class<=12, name<=6, type<=6) [RHS<=11]` | #129, #176 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #207 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #132 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #135 `city <- (addr<=6, class<=12, name<=11, type<=6) [RHS<=11]` | #191 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #136 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #139 `city <- (addr<=12, class<=7, name<=10, type<=4) [RHS<=11]` | #184, #187, #193 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #140 `city <- (addr<=8, class<=2, name<=9, type<=9) [RHS<=11]` | #194 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #204 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #158 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #160 `city <- (addr<=9, class<=6, phone<=7, type<=5) [RHS<=11]` | #185 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #211 `city <- (addr<=6, class<=10, type<=9) [RHS<=11]` | #161 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #166 `city <- (addr<=1, type<=9) [RHS<=11]` | #199, #203 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #264 `city <- (class<=12, name<=9, phone<=5, type<=8) [RHS<=11]` | #167 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #172 `city <- (addr<=12, class<=7, name<=8, phone<=7, type<=9) [RHS<=11]` | #182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #173 `city <- (addr<=11, class<=2, name<=12, phone<=6, type<=9) [RHS<=11]` | #174, #188 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #198 `city <- (class<=7, name<=6, type<=5) [RHS<=11]` | #177, #268, #270, #271, #273 | condizione ridondante × 5 |
| RHS=city, soglia 11 | #180 `city <- (addr<=12, class<=12, name<=10, phone<=6, type<=6) [RHS<=11]` | #179, #192 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #223 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #225 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #248 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #227 `city <- (addr<=7, name<=3, type<=9) [RHS<=11]` | #249 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #234 `city <- (addr<=12, name<=4, phone<=5, type<=9) [RHS<=11]` | #239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #241 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #254 `city <- (addr<=9, name<=10, phone<=4, type<=9) [RHS<=11]` | #261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #258 `city <- (addr<=9, name<=12, phone<=4, type<=3) [RHS<=11]` | #259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #325 `city <- (addr<=2, class<=12, type<=6) [RHS<=10]` | #278 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #279 `city <- (addr<=10, class<=8, name<=10, type<=4) [RHS<=10]` | #317 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #310 `city <- (addr<=1, type<=6) [RHS<=10]` | #280, #322, #323, #324, #328 | condizione ridondante × 5 |
| RHS=city, soglia 10 | #281 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #283, #311, #314 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #282 `city <- (addr<=7, class<=12, name<=10, type<=5) [RHS<=10]` | #294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #284 `city <- (addr<=7, class<=12, name<=9, type<=6) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #329 `city <- (addr<=8, class<=1, type<=6) [RHS<=10]` | #286, #291, #292 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #287 `city <- (addr<=10, class<=12, name<=6, type<=6) [RHS<=10]` | #318 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #288 `city <- (addr<=9, class<=12, name<=7, type<=6) [RHS<=10]` | #319 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #327 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #290 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #296 `city <- (name<=2, phone<=6, type<=6) [RHS<=10]` | #299, #337, #361 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 10 | #298 `city <- (name<=4, phone<=5, type<=6) [RHS<=10]` | #349, #358 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #305 `city <- (addr<=7, class<=6, phone<=7, type<=5) [RHS<=10]` | #320 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #313 `city <- (addr<=10, class<=12, name<=7, phone<=8, type<=5) [RHS<=10]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #366 `city <- (class<=12, name<=8, phone<=5, type<=6) [RHS<=10]` | #315 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #332 `city <- (addr<=12, phone<=3, type<=6) [RHS<=10]` | #355 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #341 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #345 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #343 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #360 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #350 `city <- (addr<=8, name<=7, phone<=5, type<=6) [RHS<=10]` | #359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #391 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #439 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #451 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #392, #399, #405, #427 | condizione ridondante × 4 |
| RHS=city, soglia 5 | #393 `city <- (addr<=9, class<=12, name<=9, type<=1) [RHS<=5]` | #442 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #394 `city <- (addr<=9, class<=12, name<=8, type<=4) [RHS<=5]` | #438 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #395 `city <- (addr<=9, class<=8, name<=10, type<=1) [RHS<=5]` | #403, #423 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #450 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #396, #400, #426, #455 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #401 `city <- (addr<=10, class<=2, name<=12, type<=2) [RHS<=5]` | #422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #406 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | #424, #431, #440, #441, #443 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #416 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #418 `city <- (addr<=9, class<=12, phone<=5, type<=5) [RHS<=5]` | #419, #421 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #447 `city <- (addr<=6, class<=12, type<=4) [RHS<=5]` | #437 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #457 `city <- (addr<=12, name<=2, type<=5) [RHS<=5]` | #460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #458 `city <- (addr<=3, name<=9, type<=4) [RHS<=5]` | #473 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #465 `city <- (addr<=12, name<=4, phone<=5, type<=5) [RHS<=5]` | #470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #511 `phone <- (addr<=10, type<=4) [RHS<=11]` | #502 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #534 `phone <- (addr<=10, city<=11, name<=5) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #538 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #543 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #541, #548 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #542 `phone <- (addr<=12, city<=5, name<=6) [RHS<=10]` | #546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #547 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #598 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #556 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #577 `phone <- (addr<=10, class<=10) [RHS<=10]` | #573 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #596 `phone <- (addr<=11, city<=11, name<=8, type<=2) [RHS<=10]` | #617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #611 `phone <- (addr<=11, city<=9, name<=11, type<=2) [RHS<=10]` | #599, #616 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #602 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #619 `phone <- (addr<=9, city<=9, class<=12, type<=5) [RHS<=9]` | #641, #643, #668 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #620 `phone <- (addr<=8, city<=9, class<=8, type<=8) [RHS<=9]` | #621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #628 `phone <- (addr<=7, city<=7, class<=12) [RHS<=9]` | #622 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #691 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #623 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #629 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #624 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #633 `phone <- (addr<=12, class<=3, name<=9, type<=8) [RHS<=9]` | #674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #689 `phone <- (addr<=9, class<=11, type<=4) [RHS<=9]` | #636, #687 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #661, #675 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #638 `phone <- (addr<=8, class<=9, name<=12, type<=8) [RHS<=9]` | #639, #662 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #664 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #646 `phone <- (city<=4, name<=4, type<=8) [RHS<=9]` | #651, #681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #647 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #707, #714, #721 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 9 | #656 `phone <- (addr<=8, city<=9, name<=4) [RHS<=9]` | #719, #725 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #658 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #657, #660 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #665 `phone <- (addr<=12, city<=9, class<=3, name<=12, type<=8) [RHS<=9]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #705 `phone <- (addr<=12, class<=2, name<=9) [RHS<=9]` | #666 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #697 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #690 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #709 `phone <- (addr<=9, name<=3, type<=7) [RHS<=9]` | #722 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #715 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #717, #718, #724 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 9 | #723 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #716, #720 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #837 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #730, #731, #734 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #841 `phone <- (addr<=7, class<=3, type<=5) [RHS<=8]` | #737, #752 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #844 `phone <- (addr<=12, class<=3, type<=2) [RHS<=8]` | #739 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #741 `phone <- (addr<=9, class<=12, name<=10, type<=4) [RHS<=8]` | #819 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #742 `phone <- (addr<=7, class<=12, name<=12, type<=5) [RHS<=8]` | #786, #816, #817, #818 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #747, #830 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #805 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #748 `phone <- (addr<=12, class<=1, name<=9, type<=7) [RHS<=8]` | #760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #749 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #782 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #814 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #751 `phone <- (addr<=7, class<=6, name<=12, type<=9) [RHS<=8]` | #810 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #850 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #753 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #754 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #784, #792, #796, #813, #821, #829 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #759 `phone <- (addr<=8, class<=2, name<=11, type<=10) [RHS<=8]` | #789, #794, #803, #820, #823 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #761 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #847 `phone <- (city<=7, name<=1) [RHS<=8]` | #764, #765 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #769 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #876, #880 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #770 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #878, #882 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #845 `phone <- (city<=6, name<=2) [RHS<=8]` | #772, #773 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #774 `phone <- (city<=4, class<=3, name<=5) [RHS<=8]` | #879, #883 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #776 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #779, #872 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #777, #851 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #778 `phone <- (addr<=9, city<=9, name<=3) [RHS<=8]` | #863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #783 `phone <- (addr<=11, city<=11, class<=3, name<=10, type<=7) [RHS<=8]` | #797, #801 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #785 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #791, #802, #811, #812 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 8 | #806 `phone <- (addr<=8, city<=9, class<=8, name<=12, type<=8) [RHS<=8]` | #807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #853 `phone <- (addr<=12, class<=11, name<=4) [RHS<=8]` | #824, #852 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #832 `phone <- (addr<=2, name<=7) [RHS<=8]` | #857 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #848 `phone <- (addr<=4, class<=2) [RHS<=8]` | #842, #843 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #858 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #865, #873, #875 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #859 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #868 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #862 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #864, #867, #874 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #935 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #885, #890, #891 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #895 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #901 `phone <- (addr<=2, city<=4, class<=12) [RHS<=7]` | #985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #987 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #903, #904, #988, #989, #990 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #913 `phone <- (addr<=10, class<=3, name<=12, type<=3) [RHS<=7]` | #925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #915 `phone <- (addr<=4, class<=8, name<=12, type<=5) [RHS<=7]` | #946, #964 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #917 `phone <- (addr<=7, class<=12, name<=12, type<=1) [RHS<=7]` | #916, #924, #947, #955, #965 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #920 `phone <- (addr<=4, class<=12, name<=12, type<=4) [RHS<=7]` | #954 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #926 `phone <- (addr<=8, class<=12, name<=9, type<=1) [RHS<=7]` | #956 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #991 `phone <- (city<=6, name<=1) [RHS<=7]` | #931, #993 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1006 `phone <- (class<=0) [RHS<=7]` | #932, #934 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #977 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #963 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #995 `phone <- (addr<=1, class<=12) [RHS<=7]` | #973 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #996, #997 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1003 `phone <- (class<=12, name<=2) [RHS<=7]` | #999 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1049 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1009, #1027, #1028 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1013 `phone <- (addr<=3, class<=4, name<=12, type<=2) [RHS<=6]` | #1021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1025 `phone <- (addr<=4, class<=9, name<=9, type<=2) [RHS<=6]` | #1036 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1046 `phone <- (addr<=1, class<=7, type<=10) [RHS<=6]` | #1050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1057, #1089, #1093, #1096, #1097 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1090 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1077, #1100 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1091 `phone <- (addr<=1, class<=12, type<=6) [RHS<=5]` | #1094, #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 5 | #1095 `phone <- (addr<=2, class<=12, name<=5) [RHS<=5]` | #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1105, #1106, #1108, #1116, #1120, #1122, #1124 | condizione ridondante × 7 |
| RHS=phone, soglia 4 | #1111 `phone <- (class<=0, type<=10) [RHS<=4]` | #1112, #1113, #1115 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1114 `phone <- (addr<=9, name<=2) [RHS<=4]` | #1121, #1123, #1125, #1127 | condizione ridondante × 4 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1146 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #1131, #1132, #1133, #1148 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1141 `phone <- (class<=0, type<=9) [RHS<=2]` | #1138, #1142, #1149, #1150, #1151, #1152 | condizione ridondante × 6 |
| RHS=phone, soglia 1 | #1170 `phone <- (addr<=3, city<=4, name<=3, type<=9) [RHS<=1]` | #1171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 11 | #1177 `class <- (addr<=12, name<=12, phone<=2, type<=2) [RHS<=11]` | #1178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1188 `class <- (name<=12, phone<=1, type<=2) [RHS<=1]` | #1197, #1198, #1199, #1200 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1194 `class <- (name<=1, phone<=5) [RHS<=1]` | #1189 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1201 `class <- (addr<=0, name<=12, phone<=4, type<=8) [RHS<=1]` | #1202, #1203, #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1205 `class <- (addr<=12, name<=2, phone<=5) [RHS<=0]` | #1206, #1207, #1225 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1208 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1211, #1212, #1213, #1238, #1239, #1240, #1241, #1242, #1243, #1246, #1247, #1248, #1249 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1209 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1210, #1215, #1236, #1237, #1244, #1245, #1250, #1251, #1252, #1253, #1255, #1256, #1257, #1258, #1259, #1260 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1221 `class <- (name<=0, phone<=6) [RHS<=0]` | #1222, #1223, #1224, #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=class, soglia 0 | #1226 `class <- (addr<=12, name<=1) [RHS<=0]` | #1261 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1227 `class <- (addr<=9, name<=2) [RHS<=0]` | #1228, #1254 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 487 | `phone <- (city<=12) [RHS<=12]` | 57499 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 88385 |

Copertura: Cov(A→B) = 46.07%, Cov(B→A) = 97.07%; il minimo è 46.07%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 914 regole riduce il termine quadratico di circa **1.9 volte** ((1262/914)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 228 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_1555_5/soglia_12/rfd_potate_restaurant_1555_5_soglia_12.csv`
