# Potatura semantica delle RFD — restaurant_1555_2, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_1555_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 786 |
| RFD rimosse | 476 |
| Riduzione | 37.7% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 786 |
| Cluster con più di una RFD | 205 |
| Cluster da una sola RFD | 581 |
| RFD con donor set vuoto (non fuse) | 103 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.58x |

## Lettura del risultato

La riduzione è 37.7% (476 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 205 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=4. Cluster di 5 regole; rappresentante scelta: #1114 `phone <- (addr<=9, name<=2) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1112 | `phone <- (addr<=3, name<=3) [RHS<=4]` | 2 | 34 | 0.0882 | 0.0294 | sbilanciata (somma distanze 0.0882 contro 0.0588) |
| 1114 | `phone <- (addr<=9, name<=2) [RHS<=4]` | 2 | 34 | 0.0588 | 0.0000 | **rappresentante** |
| 1123 | `phone <- (addr<=1, class<=12, name<=6) [RHS<=4]` | 3 | 15 | 0.0667 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1123 ha 3 attributi LHS contro 2 di #1114, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=11. Cluster di 4 regole; rappresentante scelta: #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 126 | `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | 4 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 127 | `city <- (addr<=12, class<=12, name<=6, type<=6) [RHS<=11]` | 4 | 5 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 129 | `city <- (addr<=10, class<=12, name<=6, type<=9) [RHS<=11]` | 4 | 4 | 0.6000 | 0.2000 | sbilanciata (somma distanze 0.6000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #126 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #129 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #35 `city <- (addr<=9, class<=12, name<=7) [RHS<=12]` | #19 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #23 `city <- (addr<=12, class<=12, name<=7, phone<=7) [RHS<=12]` | #24 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #50 `city <- (class<=2, name<=6) [RHS<=12]` | #26 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #40 `city <- (addr<=7, class<=1) [RHS<=12]` | #94 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #49 `city <- (class<=12, name<=4) [RHS<=12]` | #121 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #54 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #56 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #120 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #67 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #115 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #68 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #75 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #123 `city <- (addr<=10, class<=12, name<=10, type<=4) [RHS<=11]` | #187 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #175, #181, #182, #183 | condizione ridondante × 4 |
| RHS=city, soglia 11 | #125 `city <- (addr<=12, class<=12, name<=7, type<=5) [RHS<=11]` | #189, #192 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #127, #128, #129 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #131 `city <- (addr<=12, class<=6, name<=12, type<=2) [RHS<=11]` | #158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #207 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #132, #208 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #133 `city <- (addr<=7, class<=12, name<=10, type<=9) [RHS<=11]` | #191 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #145 `city <- (name<=8, phone<=4, type<=3) [RHS<=11]` | #135, #167, #170 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #137 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #139 `city <- (addr<=12, class<=7, name<=10, type<=4) [RHS<=11]` | #184 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #225 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #141, #227 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #142 `city <- (name<=3, phone<=5, type<=9) [RHS<=11]` | #200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #143 `city <- (name<=6, phone<=4, type<=9) [RHS<=11]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #148, #149, #199, #266, #274 | condizione ridondante × 5 |
| RHS=city, soglia 11 | #164 `city <- (name<=2, type<=5) [RHS<=11]` | #150 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #151 `city <- (addr<=9, class<=12, phone<=5, type<=9) [RHS<=11]` | #153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #210 `city <- (addr<=5, class<=12, type<=9) [RHS<=11]` | #161 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #168 `city <- (addr<=9, class<=12, name<=11, phone<=6, type<=9) [RHS<=11]` | #179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #238 `city <- (addr<=12, name<=7, phone<=5, type<=4) [RHS<=11]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #205 `city <- (addr<=12, class<=3, type<=2) [RHS<=11]` | #185 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #195 `city <- (class<=12, name<=5, type<=5) [RHS<=11]` | #267 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #196 `city <- (class<=12, name<=4, type<=9) [RHS<=11]` | #272, #275 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #197 `city <- (class<=11, name<=6, type<=3) [RHS<=11]` | #271 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #217 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #223 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #224 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #235 `city <- (addr<=4, name<=7, phone<=9, type<=8) [RHS<=11]` | #240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #239 `city <- (addr<=7, name<=4, phone<=7, type<=9) [RHS<=11]` | #251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #241 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #264 `city <- (class<=12, name<=9, phone<=5, type<=8) [RHS<=11]` | #276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #343 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #280, #295 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #282 `city <- (addr<=7, class<=12, name<=10, type<=5) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #283 `city <- (addr<=9, class<=12, name<=9, type<=4) [RHS<=10]` | #314, #351 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #286 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #288 `city <- (addr<=9, class<=12, name<=7, type<=6) [RHS<=10]` | #313, #317, #319 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #329 `city <- (addr<=8, class<=1, type<=6) [RHS<=10]` | #291 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #294 `city <- (addr<=6, class<=12, name<=12, type<=5) [RHS<=10]` | #315, #346 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #309 `city <- (name<=1, type<=6) [RHS<=10]` | #296, #337, #361 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #304 `city <- (addr<=12, class<=2, phone<=5, type<=6) [RHS<=10]` | #308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #340 `city <- (addr<=3, name<=10, type<=5) [RHS<=10]` | #354 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #341 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #360 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #358 `city <- (addr<=7, name<=4, phone<=7, type<=6) [RHS<=10]` | #363, #364 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #390 `city <- (addr<=12, class<=1, name<=6, type<=5) [RHS<=5]` | #408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #391 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #439 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #415 `city <- (name<=7, phone<=4, type<=3) [RHS<=5]` | #393, #436, #438, #442, #478 | condizione ridondante × 5 |
| RHS=city, soglia 5 | #394 `city <- (addr<=9, class<=12, name<=8, type<=4) [RHS<=5]` | #432, #469 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #395 `city <- (addr<=9, class<=8, name<=10, type<=1) [RHS<=5]` | #397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #455 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #396, #404, #425, #440 | condizione ridondante × 4 |
| RHS=city, soglia 5 | #398 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #399, #406 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #450 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #400 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #452 `city <- (addr<=10, class<=2, type<=2) [RHS<=5]` | #401 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #403 `city <- (addr<=7, class<=12, name<=10, type<=1) [RHS<=5]` | #433, #475, #477, #481, #484 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #453 `city <- (addr<=12, class<=1, type<=2) [RHS<=5]` | #405 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #409 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #410, #413, #416, #417, #461, #472, #474 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=city, soglia 5 | #414 `city <- (name<=12, phone<=2, type<=5) [RHS<=5]` | #456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #421 `city <- (addr<=10, class<=4, phone<=5, type<=5) [RHS<=5]` | #427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #430 `city <- (addr<=10, class<=12, name<=10, phone<=6, type<=5) [RHS<=5]` | #431, #441 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #444 `city <- (class<=12, name<=2, type<=5) [RHS<=5]` | #457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #445 `city <- (class<=0, name<=12, type<=5) [RHS<=5]` | #448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #460 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #468 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #465 `city <- (addr<=12, name<=4, phone<=5, type<=5) [RHS<=5]` | #476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #466 `city <- (addr<=6, name<=8, phone<=6, type<=5) [RHS<=5]` | #473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #470 `city <- (addr<=7, name<=4, phone<=7, type<=5) [RHS<=5]` | #471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #510 `phone <- (addr<=12, type<=1) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #534 `phone <- (addr<=10, city<=11, name<=5) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #538 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #541 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #543, #548 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 10 | #542 `phone <- (addr<=12, city<=5, name<=6) [RHS<=10]` | #546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #547 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #598 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #556 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #577 `phone <- (addr<=10, class<=10) [RHS<=10]` | #573 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #596 `phone <- (addr<=11, city<=11, name<=8, type<=2) [RHS<=10]` | #617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #599 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #602 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #607 `phone <- (addr<=12, city<=5, name<=12, type<=3) [RHS<=10]` | #616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #691 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #620 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #621 `phone <- (addr<=9, city<=7, class<=12, type<=8) [RHS<=9]` | #623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #631 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #666 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #634, #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #635 `phone <- (addr<=11, class<=3, name<=12, type<=8) [RHS<=9]` | #665 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #639, #661, #662 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #638, #664 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #641 `phone <- (addr<=9, class<=11, name<=12, type<=5) [RHS<=9]` | #642, #668 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #649 `phone <- (city<=5, name<=4, type<=3) [RHS<=9]` | #702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #651 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #654 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #656 `phone <- (addr<=8, city<=9, name<=4) [RHS<=9]` | #681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #657 `phone <- (addr<=7, city<=9, name<=5) [RHS<=9]` | #658, #660, #716, #720, #723 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #706 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #672, #674 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #687 `phone <- (addr<=8, class<=12, type<=4) [RHS<=9]` | #689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #697 `phone <- (city<=8, name<=1) [RHS<=9]` | #711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #703 `phone <- (addr<=9, class<=12, name<=6) [RHS<=9]` | #722 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #707 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #721, #725 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #714 `phone <- (addr<=12, city<=5, name<=4, type<=12) [RHS<=9]` | #719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #715 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #717, #718, #724 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #728 `phone <- (addr<=11, city<=4, class<=3, type<=6) [RHS<=8]` | #731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #729 `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]` | #730, #734, #737, #740, #783, #788, #791, #793, #798, #800, #812 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=phone, soglia 8 | #732 `phone <- (addr<=12, city<=4, class<=1, type<=8) [RHS<=8]` | #794, #796 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #838 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #738, #756, #785, #789, #792, #797, #799, #801 | condizione ridondante × 8 |
| RHS=phone, soglia 8 | #739 `phone <- (addr<=12, class<=3, name<=12, type<=4) [RHS<=8]` | #790 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #742 `phone <- (addr<=7, class<=12, name<=12, type<=5) [RHS<=8]` | #817 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #743 `phone <- (addr<=9, class<=12, name<=12, type<=3) [RHS<=8]` | #744, #819 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #806, #808, #810 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #747, #805 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #748 `phone <- (addr<=12, class<=1, name<=9, type<=7) [RHS<=8]` | #795 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #749 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #804 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #757, #814 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #751 `phone <- (addr<=7, class<=6, name<=12, type<=9) [RHS<=8]` | #807 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #752 `phone <- (addr<=9, class<=4, name<=12, type<=5) [RHS<=8]` | #782 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #753 `phone <- (addr<=12, class<=2, name<=7, type<=10) [RHS<=8]` | #758, #809, #815 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #775 `phone <- (addr<=2, city<=11, name<=9) [RHS<=8]` | #754, #821 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #766 `phone <- (city<=9, name<=1, type<=9) [RHS<=8]` | #755, #777, #880 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #854 `phone <- (addr<=7, class<=2, name<=12) [RHS<=8]` | #759, #784, #811, #813, #820, #822 | condizione ridondante × 6 |
| RHS=phone, soglia 8 | #761 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #768, #852, #853 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #764 `phone <- (city<=9, name<=0, type<=11) [RHS<=8]` | #765, #769, #882 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #771 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #883 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #845 `phone <- (city<=6, name<=2) [RHS<=8]` | #772, #773, #847 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #776 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #779, #876, #877 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #778, #824, #859, #863, #878, #879 | condizione ridondante × 6 |
| RHS=phone, soglia 8 | #786 `phone <- (addr<=9, city<=12, class<=11, name<=12, type<=5) [RHS<=8]` | #816, #818 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #802 `phone <- (addr<=11, city<=10, class<=3, name<=12, type<=7) [RHS<=8]` | #803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #823 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #855 `phone <- (addr<=6, class<=5, name<=12) [RHS<=8]` | #830 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #832 `phone <- (addr<=2, name<=7) [RHS<=8]` | #857 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #842 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #850 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #868 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #851 `phone <- (addr<=12, class<=12, name<=3) [RHS<=8]` | #872 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #856 `phone <- (addr<=9, class<=5, name<=6) [RHS<=8]` | #870 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #858 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #865, #873, #875 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #862 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #864, #867, #874 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #881 `phone <- (city<=8, class<=1, name<=9, type<=3) [RHS<=8]` | #884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #930 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #886, #887, #893, #894, #895, #896, #897, #898, #908 | condizione ridondante × 9 |
| RHS=phone, soglia 7 | #986 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #888, #892, #902, #914, #928, #989, #990 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #899 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #900, #943, #944, #950, #951, #969, #970, #976, #979, #1007 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #901 `phone <- (addr<=2, city<=4, class<=12) [RHS<=7]` | #998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #903 `phone <- (addr<=6, class<=4, name<=12, type<=5) [RHS<=7]` | #942 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #904 `phone <- (addr<=10, class<=2, name<=12, type<=4) [RHS<=7]` | #907, #966 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #905 `phone <- (addr<=8, class<=1, name<=12, type<=5) [RHS<=7]` | #913, #968 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #906 `phone <- (addr<=12, class<=2, name<=7, type<=5) [RHS<=7]` | #909, #910, #911, #922 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 7 | #912 `phone <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=7]` | #925, #967 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #916 `phone <- (addr<=6, class<=12, name<=12, type<=2) [RHS<=7]` | #917, #924 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #918 `phone <- (addr<=8, class<=12, name<=6, type<=5) [RHS<=7]` | #927, #929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #919 `phone <- (addr<=3, class<=12, name<=12, type<=5) [RHS<=7]` | #920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #999 `phone <- (addr<=6, name<=3, type<=11) [RHS<=7]` | #921, #973 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1006 `phone <- (class<=0) [RHS<=7]` | #931, #932, #934, #991, #993, #1003 | condizione ridondante × 6 |
| RHS=phone, soglia 7 | #933 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #936, #980 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #992 `phone <- (city<=4, name<=2) [RHS<=7]` | #937, #974, #977 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #939 `phone <- (addr<=11, city<=12, class<=1, name<=11, type<=5) [RHS<=7]` | #940, #941 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #945 `phone <- (addr<=9, city<=4, class<=8, name<=8, type<=5) [RHS<=7]` | #948, #952, #953 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #959 `phone <- (addr<=12, city<=4, class<=1, name<=10, type<=5) [RHS<=7]` | #960, #962, #971 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #996, #997 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #987 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #994 `phone <- (addr<=2, class<=2) [RHS<=7]` | #995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1004 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #1005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1009 `phone <- (addr<=1, city<=5, class<=7) [RHS<=6]` | #1011, #1014, #1015, #1016, #1018, #1020, #1024 | condizione ridondante × 7 |
| RHS=phone, soglia 6 | #1010 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #1029, #1030, #1032, #1034, #1035, #1036, #1038, #1039, #1041, #1044 | condizione ridondante × 10 |
| RHS=phone, soglia 6 | #1026 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #1046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1045 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1027, #1028, #1051 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1049 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1050 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1090 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1054, #1057, #1077, #1082, #1091, #1093, #1094, #1098, #1100 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=phone, soglia 5 | #1087 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1060, #1061, #1062, #1063, #1067, #1069, #1070, #1075, #1076, #1078, #1084 | condizione ridondante × 11 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1085, #1095, #1096 | condizione ridondante × 3 |
| RHS=phone, soglia 5 | #1097 `phone <- (addr<=0, class<=11, name<=12) [RHS<=5]` | #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1104 `phone <- (city<=4, class<=0) [RHS<=4]` | #1110, #1117 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 4 | #1116 `phone <- (addr<=0, class<=10, type<=10) [RHS<=4]` | #1105, #1106, #1108, #1127 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1107 `phone <- (addr<=1, class<=10, name<=12, type<=5) [RHS<=4]` | #1126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1111 `phone <- (class<=0, type<=10) [RHS<=4]` | #1109, #1115 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1114 `phone <- (addr<=9, name<=2) [RHS<=4]` | #1112, #1113, #1123, #1125 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1122 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1119 `phone <- (addr<=12, class<=0) [RHS<=4]` | #1120, #1121, #1124 | condizione ridondante × 3 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1141 `phone <- (class<=0, type<=9) [RHS<=2]` | #1131, #1132, #1133, #1138, #1142, #1146, #1148, #1149, #1150, #1151, #1152 | condizione ridondante × 11 |
| RHS=phone, soglia 2 | #1139 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1134, #1135, #1136, #1143, #1145 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 2 | #1144 `phone <- (addr<=0, name<=0) [RHS<=2]` | #1153 | condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1158 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1159, #1170, #1171 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 6 | #1179 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1180 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1188 `class <- (name<=12, phone<=1, type<=2) [RHS<=1]` | #1190, #1191, #1192, #1195, #1197, #1198, #1199 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1194 `class <- (name<=1, phone<=5) [RHS<=1]` | #1189 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1196 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1200, #1201, #1202, #1203, #1204 | condizione ridondante × 5 |
| RHS=class, soglia 0 | #1226 `class <- (addr<=12, name<=1) [RHS<=0]` | #1205, #1207, #1256 | condizione ridondante × 3 |
| RHS=class, soglia 0 | #1227 `class <- (addr<=9, name<=2) [RHS<=0]` | #1206, #1228, #1261 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1208 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1209, #1210, #1211, #1212, #1213, #1215, #1216, #1217, #1218, #1219, #1220, #1230, #1231, #1233, #1234, #1236, #1237, #1239, #1240, #1248, #1250 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=class, soglia 0 | #1235 `class <- (city<=6, name<=0) [RHS<=0]` | #1221, #1222, #1223, #1224, #1229, #1232 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1225 `class <- (addr<=12, city<=4, name<=2) [RHS<=0]` | #1254 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1238 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #1241, #1242, #1243, #1244, #1245, #1246, #1247, #1249, #1251, #1252, #1253, #1255, #1257, #1258, #1259, #1260 | a parità di distanza, si tiene la prima nell'ordine del file × 16 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 487 | `phone <- (city<=12) [RHS<=12]` | 54340 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 88231 |

Copertura: Cov(A→B) = 44.98%, Cov(B→A) = 98.50%; il minimo è 44.98%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 786 regole riduce il termine quadratico di circa **2.6 volte** ((1262/786)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 103 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_1555_2/soglia_12/rfd_potate_restaurant_1555_2_soglia_12.csv`
