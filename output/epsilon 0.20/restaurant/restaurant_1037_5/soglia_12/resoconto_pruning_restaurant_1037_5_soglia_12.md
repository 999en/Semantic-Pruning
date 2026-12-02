# Potatura semantica delle RFD — restaurant_1037_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_1037_5.csv`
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
| Cluster con più di una RFD | 220 |
| Cluster da una sola RFD | 624 |
| RFD con donor set vuoto (non fuse) | 83 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.24x |

## Lettura del risultato

La riduzione è 33.1% (418 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 220 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 2 regole; rappresentante scelta: #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 637 | `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | 4 | 59 | 0.0000 | 0.0000 | **rappresentante** |
| 661 | `phone <- (addr<=9, city<=11, class<=9, name<=11, type<=9) [RHS<=9]` | 5 | 21 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #661 ha 5 attributi LHS contro 4 di #637, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #1244 `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1244 | `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]` | 4 | 6 | 0.1667 | 0.0000 | **rappresentante** |
| 1245 | `class <- (addr<=7, name<=10, phone<=2, type<=6) [RHS<=0]` | 4 | 6 | 0.6667 | 0.1667 | sbilanciata (somma distanze 0.6667 contro 0.1667) |
| 1251 | `class <- (addr<=2, name<=5, phone<=4, type<=8) [RHS<=0]` | 4 | 6 | 0.1667 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1244 ha la somma di distanze minima (0.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1245 (0.6667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #9 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #77 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #38 `city <- (addr<=8, class<=2, name<=10) [RHS<=12]` | #13 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #18 `city <- (addr<=12, class<=2, name<=10, phone<=7) [RHS<=12]` | #22 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #35 `city <- (addr<=9, class<=12, name<=7) [RHS<=12]` | #19, #24 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #40 `city <- (addr<=7, class<=1) [RHS<=12]` | #94 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #42 `city <- (addr<=6, class<=10) [RHS<=12]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #54 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #56 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #57 `city <- (addr<=10, name<=9, phone<=8, type<=4) [RHS<=12]` | #74 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #58 `city <- (addr<=12, name<=10, phone<=7, type<=1) [RHS<=12]` | #72 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #75 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #114 `city <- (addr<=6, name<=8, type<=8) [RHS<=12]` | #78 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #92 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #82 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #99 `city <- (addr<=8, class<=12, phone<=6) [RHS<=12]` | #83 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #100 `city <- (addr<=10, phone<=6, type<=3) [RHS<=12]` | #104 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #183 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #125 `city <- (addr<=12, class<=12, name<=7, type<=5) [RHS<=11]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #128, #178 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #129 `city <- (addr<=10, class<=12, name<=6, type<=9) [RHS<=11]` | #176, #177 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #133 `city <- (addr<=7, class<=12, name<=10, type<=9) [RHS<=11]` | #191 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #138 `city <- (addr<=6, class<=10, name<=12, type<=9) [RHS<=11]` | #134, #136 | sbilanciata × 2 |
| RHS=city, soglia 11 | #137 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #148, #149, #150 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #152 `city <- (addr<=12, class<=12, phone<=4, type<=9) [RHS<=11]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #153 `city <- (addr<=12, class<=12, phone<=5, type<=6) [RHS<=11]` | #170 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #204 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #158 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #211 `city <- (addr<=6, class<=10, type<=9) [RHS<=11]` | #161 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #168 `city <- (addr<=9, class<=12, name<=11, phone<=6, type<=9) [RHS<=11]` | #179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #171 `city <- (addr<=12, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #175 `city <- (addr<=10, class<=12, name<=8, phone<=7, type<=9) [RHS<=11]` | #182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #195 `city <- (class<=12, name<=5, type<=5) [RHS<=11]` | #267 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #196 `city <- (class<=12, name<=4, type<=9) [RHS<=11]` | #275 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #203 `city <- (addr<=12, class<=0, type<=9) [RHS<=11]` | #250 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #207 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #213 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #217 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #224 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #225 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #227, #248 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #241 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #247 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #264 `city <- (class<=12, name<=9, phone<=5, type<=8) [RHS<=11]` | #276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #266 `city <- (class<=12, name<=5, phone<=7, type<=9) [RHS<=11]` | #272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #268 `city <- (class<=11, name<=6, phone<=7, type<=6) [RHS<=11]` | #271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #279 `city <- (addr<=10, class<=8, name<=10, type<=4) [RHS<=10]` | #281, #311 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 10 | #310 `city <- (addr<=1, type<=6) [RHS<=10]` | #280, #325, #328 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #282 `city <- (addr<=7, class<=12, name<=10, type<=5) [RHS<=10]` | #320 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #283 `city <- (addr<=9, class<=12, name<=9, type<=4) [RHS<=10]` | #314 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #284 `city <- (addr<=7, class<=12, name<=9, type<=6) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #308 `city <- (addr<=12, class<=1, phone<=6, type<=6) [RHS<=10]` | #286, #290, #291 | sbilanciata × 3 |
| RHS=city, soglia 10 | #287 `city <- (addr<=10, class<=12, name<=6, type<=6) [RHS<=10]` | #318 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #288 `city <- (addr<=9, class<=12, name<=7, type<=6) [RHS<=10]` | #319 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #292 `city <- (addr<=8, class<=2, name<=9, type<=6) [RHS<=10]` | #304, #351 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 10 | #295 `city <- (addr<=8, class<=4, name<=8, type<=6) [RHS<=10]` | #349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #309 `city <- (name<=1, type<=6) [RHS<=10]` | #296, #322, #324, #365 | condizione ridondante × 4 |
| RHS=city, soglia 10 | #300 `city <- (name<=12, phone<=2, type<=6) [RHS<=10]` | #323, #367 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 10 | #327 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #307 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #342 `city <- (addr<=6, name<=4, type<=6) [RHS<=10]` | #358 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #343 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #360 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #350 `city <- (addr<=8, name<=7, phone<=5, type<=6) [RHS<=10]` | #359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #429 `city <- (addr<=1, type<=5) [RHS<=5]` | #390, #399, #402, #408, #444, #445, #448 | condizione ridondante × 7 |
| RHS=city, soglia 5 | #391 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #439 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #393 `city <- (addr<=9, class<=12, name<=9, type<=1) [RHS<=5]` | #403, #433, #442, #475 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=city, soglia 5 | #394 `city <- (addr<=9, class<=12, name<=8, type<=4) [RHS<=5]` | #438 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #395 `city <- (addr<=9, class<=8, name<=10, type<=1) [RHS<=5]` | #420, #436, #469 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #396 `city <- (addr<=9, class<=6, name<=12, type<=3) [RHS<=5]` | #443 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #400 `city <- (addr<=9, class<=3, name<=12, type<=4) [RHS<=5]` | #425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #404 `city <- (addr<=9, class<=6, name<=11, type<=4) [RHS<=5]` | #440 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #410 `city <- (name<=3, phone<=5, type<=5) [RHS<=5]` | #456, #457 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #416 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #419 `city <- (addr<=12, class<=12, phone<=4, type<=5) [RHS<=5]` | #432 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #452 `city <- (addr<=10, class<=2, type<=2) [RHS<=5]` | #422 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #431 `city <- (addr<=9, class<=12, name<=11, phone<=6, type<=5) [RHS<=5]` | #441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #460 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #468 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #481 `city <- (class<=12, name<=8, phone<=4, type<=5) [RHS<=5]` | #484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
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
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #620, #691 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #629 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #624 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #631 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #633 `phone <- (addr<=12, class<=3, name<=9, type<=8) [RHS<=9]` | #666 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #661 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #639 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #638, #640, #662 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #642 `phone <- (addr<=9, class<=12, name<=11, type<=5) [RHS<=9]` | #641, #643, #668 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #664 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #647 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #656, #714, #719, #721 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 9 | #654 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #658 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #657, #660, #716, #720, #723 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #665 `phone <- (addr<=12, city<=9, class<=3, name<=12, type<=8) [RHS<=9]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #676 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #706 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #674 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #712 `phone <- (class<=5, name<=4) [RHS<=9]` | #680 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #687 `phone <- (addr<=8, class<=12, type<=4) [RHS<=9]` | #689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #697 `phone <- (city<=8, name<=1) [RHS<=9]` | #711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #707 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #725 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #715 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #717 `phone <- (addr<=9, city<=11, name<=4, type<=5) [RHS<=9]` | #718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #727 `phone <- (addr<=9, city<=4, class<=5, type<=5) [RHS<=8]` | #752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #836 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #729, #731 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #838 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #730, #734 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #837 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #735 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #737 `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #738 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #743 `phone <- (addr<=9, class<=12, name<=12, type<=3) [RHS<=8]` | #744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #805 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #748 `phone <- (addr<=12, class<=1, name<=9, type<=7) [RHS<=8]` | #793, #798, #800 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #749 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #782, #806, #807, #808, #812 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #814 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #751 `phone <- (addr<=7, class<=6, name<=12, type<=9) [RHS<=8]` | #810 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #753 `phone <- (addr<=12, class<=2, name<=7, type<=10) [RHS<=8]` | #790, #809 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #755 `phone <- (addr<=12, class<=12, name<=4, type<=8) [RHS<=8]` | #868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #854 `phone <- (addr<=7, class<=2, name<=12) [RHS<=8]` | #759, #784, #813 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #760 `phone <- (addr<=12, class<=3, name<=8, type<=7) [RHS<=8]` | #815 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #847 `phone <- (city<=7, name<=1) [RHS<=8]` | #764, #765 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #766 `phone <- (city<=9, name<=1, type<=9) [RHS<=8]` | #777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #769 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #883 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #772 `phone <- (city<=7, class<=1, name<=5) [RHS<=8]` | #876, #877, #879 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #845 `phone <- (city<=6, name<=2) [RHS<=8]` | #773 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #776 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #778, #779, #872 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #797 `phone <- (addr<=12, city<=7, class<=3, name<=10, type<=8) [RHS<=8]` | #783, #801 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #802 `phone <- (addr<=11, city<=10, class<=3, name<=12, type<=7) [RHS<=8]` | #785, #791, #796 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #817 `phone <- (addr<=8, city<=12, class<=12, name<=12, type<=5) [RHS<=8]` | #786, #816, #818, #819 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #859 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #788, #799 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #789 `phone <- (addr<=12, city<=8, class<=2, name<=12, type<=7) [RHS<=8]` | #792, #794 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #828 `phone <- (addr<=12, city<=4, class<=3, name<=8) [RHS<=8]` | #795 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #852 `phone <- (addr<=10, class<=12, name<=4) [RHS<=8]` | #824, #853 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #827 `phone <- (addr<=9, city<=4, class<=4, name<=11) [RHS<=8]` | #829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #851, #863 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #850 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #858 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #865, #873, #875 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #860 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #866, #869 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #862 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #864, #867, #874 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #878 `phone <- (city<=8, class<=12, name<=4, type<=7) [RHS<=8]` | #882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #933 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #885, #891 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #886 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #887, #893, #906, #909, #942 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #895 `phone <- (city<=8, class<=3, name<=6, type<=3) [RHS<=7]` | #897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #896 `phone <- (city<=7, class<=3, name<=5, type<=5) [RHS<=7]` | #898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #900 `phone <- (addr<=4, city<=4, class<=1) [RHS<=7]` | #949 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #902 `phone <- (addr<=8, class<=2, name<=10, type<=5) [RHS<=7]` | #940, #971 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #905 `phone <- (addr<=8, class<=1, name<=12, type<=5) [RHS<=7]` | #939, #941, #943, #945, #960 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #907 `phone <- (addr<=11, class<=1, name<=12, type<=4) [RHS<=7]` | #953 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #908 `phone <- (addr<=12, class<=3, name<=6, type<=5) [RHS<=7]` | #929, #970 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #990 `phone <- (addr<=3, class<=4, type<=5) [RHS<=7]` | #910 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #911 `phone <- (addr<=10, class<=3, name<=8, type<=4) [RHS<=7]` | #928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #912 `phone <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=7]` | #947, #950, #968 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #913 `phone <- (addr<=10, class<=3, name<=12, type<=3) [RHS<=7]` | #925, #948, #967 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #914 `phone <- (addr<=5, class<=12, name<=8, type<=4) [RHS<=7]` | #951 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #987 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #915, #920 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #917 `phone <- (addr<=7, class<=12, name<=12, type<=1) [RHS<=7]` | #955, #956, #964, #965 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #918 `phone <- (addr<=8, class<=12, name<=6, type<=5) [RHS<=7]` | #927, #957 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #921, #996, #997, #999 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #923 `phone <- (addr<=8, class<=12, name<=8, type<=2) [RHS<=7]` | #952 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #924 `phone <- (addr<=8, class<=8, name<=12, type<=1) [RHS<=7]` | #954, #966 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #993 `phone <- (city<=7, name<=0) [RHS<=7]` | #931, #991 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1003 `phone <- (class<=12, name<=2) [RHS<=7]` | #932, #934 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #936 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #973, #974 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1005 `phone <- (addr<=4, city<=4, class<=4, type<=6) [RHS<=7]` | #946 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #980 `phone <- (addr<=5, city<=4, class<=12, name<=6) [RHS<=7]` | #961, #963 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #972 `phone <- (addr<=12, city<=4, class<=1, name<=6) [RHS<=7]` | #977, #978 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #981 `phone <- (addr<=0, type<=7) [RHS<=7]` | #995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #982 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1008 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #994 `phone <- (addr<=2, class<=2) [RHS<=7]` | #985, #998 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1009 `phone <- (addr<=1, city<=5, class<=7) [RHS<=6]` | #1010, #1029, #1032 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1014 `phone <- (addr<=12, class<=3, name<=4, type<=4) [RHS<=6]` | #1015, #1016, #1018, #1020, #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 6 | #1019 `phone <- (addr<=6, class<=4, name<=10, type<=1) [RHS<=6]` | #1033 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1021 `phone <- (addr<=4, class<=3, name<=12, type<=2) [RHS<=6]` | #1042 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1026 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #1052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1048 `phone <- (city<=4, name<=1) [RHS<=6]` | #1027, #1028 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1043 `phone <- (addr<=2, city<=4, class<=10, name<=7) [RHS<=6]` | #1044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1045 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1046 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1050 `phone <- (addr<=1, class<=11, name<=12) [RHS<=6]` | #1051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1089 `phone <- (addr<=0, name<=6) [RHS<=5]` | #1057, #1077, #1088, #1090, #1093, #1094, #1095, #1096, #1097, #1098, #1100 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=phone, soglia 5 | #1087 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1060, #1061, #1062, #1063, #1069, #1075, #1076, #1078, #1091 | condizione ridondante × 9 |
| RHS=phone, soglia 4 | #1104 `phone <- (city<=4, class<=0) [RHS<=4]` | #1109 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1112 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1105, #1106, #1108, #1116 | condizione ridondante × 4 |
| RHS=phone, soglia 4 | #1117 `phone <- (city<=4, name<=0) [RHS<=4]` | #1110 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1113 `phone <- (addr<=12, name<=1) [RHS<=4]` | #1111, #1114, #1115, #1125 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1120, #1121, #1122, #1123, #1124 | condizione ridondante × 5 |
| RHS=phone, soglia 4 | #1127 `phone <- (addr<=0, city<=5, class<=5) [RHS<=4]` | #1126 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1144 `phone <- (addr<=0, name<=0) [RHS<=2]` | #1131, #1132, #1133, #1146, #1148, #1149 | condizione ridondante × 6 |
| RHS=phone, soglia 2 | #1143 `phone <- (class<=12, name<=2, type<=5) [RHS<=2]` | #1134, #1135, #1136, #1145 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1141 `phone <- (class<=0, type<=9) [RHS<=2]` | #1138, #1142, #1150, #1151, #1152 | condizione ridondante × 5 |
| RHS=phone, soglia 2 | #1139 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1153 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1159 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #1155, #1156, #1160, #1161, #1162 | condizione ridondante × 5 |
| RHS=phone, soglia 1 | #1158 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1167, #1171 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 6 | #1179 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1180 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1185 `class <- (addr<=2, phone<=1, type<=8) [RHS<=2]` | #1186 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1188 `class <- (name<=12, phone<=1, type<=2) [RHS<=1]` | #1191, #1192, #1197, #1198, #1199 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1196 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1190, #1202, #1203, #1204 | condizione ridondante × 4 |
| RHS=class, soglia 1 | #1195 `class <- (city<=6, name<=10, phone<=1, type<=5) [RHS<=1]` | #1200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1227 `class <- (addr<=9, name<=2) [RHS<=0]` | #1205, #1206, #1207, #1226, #1228, #1254 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1209 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1215, #1220, #1233, #1234, #1257, #1258, #1259, #1260 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1211 `class <- (name<=10, phone<=1, type<=5) [RHS<=0]` | #1216, #1219, #1240, #1241, #1242, #1246, #1247 | condizione ridondante × 7 |
| RHS=class, soglia 0 | #1212 `class <- (name<=8, phone<=2, type<=4) [RHS<=0]` | #1217, #1230, #1243, #1248, #1249 | condizione ridondante × 5 |
| RHS=class, soglia 0 | #1213 `class <- (name<=4, phone<=3, type<=3) [RHS<=0]` | #1231, #1238, #1239 | condizione ridondante × 3 |
| RHS=class, soglia 0 | #1244 `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]` | #1218, #1245, #1251, #1253 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=class, soglia 0 | #1235 `class <- (city<=6, name<=0) [RHS<=0]` | #1221, #1222, #1223, #1224 | sbilanciata × 4 |
| RHS=class, soglia 0 | #1236 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1229, #1232, #1237, #1250, #1255, #1256, #1261 | condizione ridondante × 7 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 487 | `phone <- (city<=12) [RHS<=12]` | 74553 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 76015 |

Copertura: Cov(A→B) = 48.82%, Cov(B→A) = 98.65%; il minimo è 48.82%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 844 regole riduce il termine quadratico di circa **2.2 volte** ((1262/844)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 83 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_1037_5/soglia_12/rfd_potate_restaurant_1037_5_soglia_12.csv`
