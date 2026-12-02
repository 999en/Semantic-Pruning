# Potatura semantica delle RFD — restaurant_52_4, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_52_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 709 |
| RFD rimosse | 553 |
| Riduzione | 43.8% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 709 |
| Cluster con più di una RFD | 191 |
| Cluster da una sola RFD | 518 |
| RFD con donor set vuoto (non fuse) | 84 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.17x |

## Lettura del risultato

La riduzione è 43.8% (553 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 191 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 4 regole; rappresentante scelta: #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 637 | `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | 4 | 36 | 0.3103 | 0.0000 | **rappresentante** |
| 644 | `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | 4 | 36 | 0.3103 | 0.1389 | a parità di distanza, si tiene la prima nell'ordine del file |
| 661 | `phone <- (addr<=9, city<=11, class<=9, name<=11, type<=9) [RHS<=9]` | 5 | 35 | 0.3143 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #661 ha 5 attributi LHS contro 4 di #637, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=11. Cluster di 4 regole; rappresentante scelta: #130 `city <- (addr<=12, class<=3, name<=7, type<=9) [RHS<=11]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 130 | `city <- (addr<=12, class<=3, name<=7, type<=9) [RHS<=11]` | 4 | 5 | 0.1667 | 0.0000 | **rappresentante** |
| 137 | `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | 4 | 5 | 0.1667 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 141 | `city <- (addr<=8, class<=4, name<=8, type<=9) [RHS<=11]` | 4 | 6 | 0.5000 | 0.1667 | sbilanciata (somma distanze 0.5000 contro 0.1667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #130 ha la somma di distanze minima (0.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #141 (0.5000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #29 `city <- (addr<=7, name<=5) [RHS<=12]` | #7, #110 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #9 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #77 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #38 `city <- (addr<=8, class<=2, name<=10) [RHS<=12]` | #13, #18 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #14 `city <- (addr<=12, class<=12, name<=10, phone<=6) [RHS<=12]` | #21 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #19 `city <- (addr<=8, class<=12, name<=8, phone<=8) [RHS<=12]` | #24 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #39 `city <- (addr<=8, class<=4, name<=8) [RHS<=12]` | #22 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #35 `city <- (addr<=9, class<=12, name<=7) [RHS<=12]` | #23 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #25 `city <- (phone<=2) [RHS<=12]` | #80, #85, #88 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 12 | #28 `city <- (addr<=9, name<=4) [RHS<=12]` | #111 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #40 `city <- (addr<=7, class<=1) [RHS<=12]` | #94 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #42 `city <- (addr<=6, class<=10) [RHS<=12]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #43 `city <- (class<=11, name<=6, phone<=7) [RHS<=12]` | #48 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #47 `city <- (class<=12, name<=5, phone<=7) [RHS<=12]` | #121 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #106 `city <- (addr<=7, name<=9, type<=6) [RHS<=12]` | #54 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #107 `city <- (addr<=9, name<=9, type<=4) [RHS<=12]` | #57, #74 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #60 `city <- (addr<=9, name<=8, phone<=7, type<=7) [RHS<=12]` | #63 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #120 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #67 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #69 `city <- (addr<=11, name<=9, phone<=10, type<=1) [RHS<=12]` | #70 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #109 `city <- (addr<=10, name<=8, type<=4) [RHS<=12]` | #73 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #75 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #92 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #82 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #100 `city <- (addr<=10, phone<=6, type<=3) [RHS<=12]` | #104 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #115 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #122 `city <- (addr<=12, class<=12, name<=10, type<=3) [RHS<=11]` | #139, #184 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #123 `city <- (addr<=10, class<=12, name<=10, type<=4) [RHS<=11]` | #185 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #183 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #125 `city <- (addr<=12, class<=12, name<=7, type<=5) [RHS<=11]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #178, #266 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #128 `city <- (addr<=12, class<=11, name<=5, type<=9) [RHS<=11]` | #272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #129 `city <- (addr<=10, class<=12, name<=6, type<=9) [RHS<=11]` | #176, #177 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #130 `city <- (addr<=12, class<=3, name<=7, type<=9) [RHS<=11]` | #137, #140, #141 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #132 `city <- (addr<=8, class<=1, name<=12, type<=9) [RHS<=11]` | #194 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #136 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #142, #144, #148, #149, #150, #199 | condizione ridondante × 6 |
| RHS=city, soglia 11 | #207 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #159 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #211 `city <- (addr<=6, class<=10, type<=9) [RHS<=11]` | #161 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #164 `city <- (name<=2, type<=5) [RHS<=11]` | #195, #267 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #168 `city <- (addr<=9, class<=12, name<=11, phone<=6, type<=9) [RHS<=11]` | #179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #171 `city <- (addr<=12, class<=4, name<=11, phone<=5, type<=9) [RHS<=11]` | #186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #172 `city <- (addr<=12, class<=7, name<=8, phone<=7, type<=9) [RHS<=11]` | #182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #173 `city <- (addr<=11, class<=2, name<=12, phone<=6, type<=9) [RHS<=11]` | #174, #188 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #180 `city <- (addr<=12, class<=12, name<=10, phone<=6, type<=6) [RHS<=11]` | #192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #196 `city <- (class<=12, name<=4, type<=9) [RHS<=11]` | #275 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #197 `city <- (class<=11, name<=6, type<=3) [RHS<=11]` | #198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #201 `city <- (class<=3, name<=6, type<=7) [RHS<=11]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #203 `city <- (addr<=12, class<=0, type<=9) [RHS<=11]` | #225, #226, #227, #234, #248, #249, #251 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 11 | #205 `city <- (addr<=12, class<=3, type<=2) [RHS<=11]` | #233 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #212 `city <- (addr<=8, phone<=5, type<=4) [RHS<=11]` | #238, #260, #262 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #217 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #223 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #224 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #229, #236 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #235 `city <- (addr<=4, name<=7, phone<=9, type<=8) [RHS<=11]` | #240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #241 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #247 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #254, #261 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #258 `city <- (addr<=9, name<=12, phone<=4, type<=3) [RHS<=11]` | #259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #268 `city <- (class<=11, name<=6, phone<=7, type<=6) [RHS<=11]` | #271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #325 `city <- (addr<=2, class<=12, type<=6) [RHS<=10]` | #278, #286, #289, #290, #291, #292, #295 | condizione ridondante × 7 |
| RHS=city, soglia 10 | #328 `city <- (addr<=12, class<=0, type<=6) [RHS<=10]` | #280, #333, #337, #343, #349, #360, #361, #363 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 10 | #281 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #283, #285, #293, #311, #314 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=city, soglia 10 | #282 `city <- (addr<=7, class<=12, name<=10, type<=5) [RHS<=10]` | #294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #284 `city <- (addr<=7, class<=12, name<=9, type<=6) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #287 `city <- (addr<=10, class<=12, name<=6, type<=6) [RHS<=10]` | #318 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #288 `city <- (addr<=9, class<=12, name<=7, type<=6) [RHS<=10]` | #319 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #309 `city <- (name<=1, type<=6) [RHS<=10]` | #296, #298, #300, #322, #323, #324 | condizione ridondante × 6 |
| RHS=city, soglia 10 | #297 `city <- (name<=6, phone<=5, type<=2) [RHS<=10]` | #346 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #303 `city <- (addr<=10, class<=2, phone<=6, type<=6) [RHS<=10]` | #307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #327 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #332 `city <- (addr<=12, phone<=3, type<=6) [RHS<=10]` | #355 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #340 `city <- (addr<=3, name<=10, type<=5) [RHS<=10]` | #354 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #341 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #345 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #365 `city <- (class<=1, name<=6, phone<=7, type<=6) [RHS<=10]` | #367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #371 `city <- (name<=12, phone<=3, type<=1) [RHS<=9]` | #374, #376 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 9 | #372 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #383 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #413 `city <- (name<=9, phone<=3, type<=1) [RHS<=5]` | #390, #393, #395, #401, #402, #403, #405, #432, #433, #434, #435, #436, #442, #448, #456, #457, #460, #463, #468, #474 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=city, soglia 5 | #392 `city <- (addr<=12, class<=1, name<=10, type<=4) [RHS<=5]` | #394, #397, #398, #399, #400, #407, #408, #425, #438 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=city, soglia 5 | #454 `city <- (addr<=7, class<=6, type<=4) [RHS<=5]` | #396, #404, #437, #440 | condizione ridondante × 4 |
| RHS=city, soglia 5 | #406 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | #443 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #409 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #410, #412, #414, #444, #445, #482 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=city, soglia 5 | #416 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #419 `city <- (addr<=12, class<=12, phone<=4, type<=5) [RHS<=5]` | #420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #422 `city <- (addr<=10, class<=2, phone<=6, type<=5) [RHS<=5]` | #426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #451 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #427 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #430 `city <- (addr<=10, class<=12, name<=10, phone<=6, type<=5) [RHS<=5]` | #431, #441 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #447 `city <- (addr<=6, class<=12, type<=4) [RHS<=5]` | #449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #450 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #452 `city <- (addr<=10, class<=2, type<=2) [RHS<=5]` | #453, #465, #472, #483 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #475 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #513 `phone <- (addr<=10, name<=8) [RHS<=11]` | #498 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #510 `phone <- (addr<=12, type<=1) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #538 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #534, #544, #600 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #543 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #541, #548 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #546 `phone <- (addr<=11, city<=7, name<=6) [RHS<=10]` | #542, #545 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #547 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #598 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #551 `phone <- (name<=1) [RHS<=10]` | #574 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #570 `phone <- (addr<=11, name<=3) [RHS<=10]` | #569, #587 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #577 `phone <- (addr<=10, class<=10) [RHS<=10]` | #573 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #580 `phone <- (addr<=7, name<=8, type<=5) [RHS<=10]` | #589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #596 `phone <- (addr<=11, city<=11, name<=8, type<=2) [RHS<=10]` | #617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #602 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #607 `phone <- (addr<=12, city<=5, name<=12, type<=3) [RHS<=10]` | #616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #620 `phone <- (addr<=8, city<=9, class<=8, type<=8) [RHS<=9]` | #623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #627 `phone <- (addr<=6, city<=9, class<=12) [RHS<=9]` | #628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #631 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #633 `phone <- (addr<=12, class<=3, name<=9, type<=8) [RHS<=9]` | #666 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #635 `phone <- (addr<=11, class<=3, name<=12, type<=8) [RHS<=9]` | #665, #667 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #637 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #644, #661, #664 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #638 `phone <- (addr<=8, class<=9, name<=12, type<=8) [RHS<=9]` | #639, #640, #662 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #642 `phone <- (addr<=9, class<=12, name<=11, type<=5) [RHS<=9]` | #641, #643, #668 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #676 `phone <- (name<=1, type<=9) [RHS<=9]` | #645, #696, #697 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #647 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #707 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #653, #656, #714, #719, #721, #725 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #654, #655, #680, #702, #709, #711, #712 | condizione ridondante × 7 |
| RHS=phone, soglia 9 | #658 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #657, #660, #720, #723 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #671 `phone <- (addr<=12, city<=7, class<=3, name<=8) [RHS<=9]` | #672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #705 `phone <- (addr<=12, class<=2, name<=9) [RHS<=9]` | #674, #706 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #679 `phone <- (addr<=6, name<=5) [RHS<=9]` | #716 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #687 `phone <- (addr<=8, class<=12, type<=4) [RHS<=9]` | #689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #691 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #692, #693 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #715 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #717 `phone <- (addr<=9, city<=11, name<=4, type<=5) [RHS<=9]` | #718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #729 `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]` | #731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #730 `phone <- (addr<=11, city<=12, class<=1, type<=5) [RHS<=8]` | #738, #870 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #734 `phone <- (addr<=12, city<=10, class<=1, type<=5) [RHS<=8]` | #756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #737 `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #844 `phone <- (addr<=12, class<=3, type<=2) [RHS<=8]` | #739 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #741 `phone <- (addr<=9, class<=12, name<=10, type<=4) [RHS<=8]` | #743, #744, #819 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #742 `phone <- (addr<=7, class<=12, name<=12, type<=5) [RHS<=8]` | #786, #816, #817, #818 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #806, #808 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #805, #810 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #747 `phone <- (addr<=7, class<=7, name<=12, type<=7) [RHS<=8]` | #751, #807 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #748 `phone <- (addr<=12, class<=1, name<=9, type<=7) [RHS<=8]` | #788, #793, #798, #799, #800 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #749 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #782 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #814 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #753 `phone <- (addr<=12, class<=2, name<=7, type<=10) [RHS<=8]` | #758, #790, #809 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #754 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #784, #795, #811, #813, #820, #821 | condizione ridondante × 6 |
| RHS=phone, soglia 8 | #833 `phone <- (addr<=1, name<=12) [RHS<=8]` | #755, #764, #769, #772, #773, #776, #777, #778, #779, #824, #834, #851, #852, #853, #859, #863, #868, #872, #877, #878, #882, #883 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #847 `phone <- (city<=7, name<=1) [RHS<=8]` | #763, #765, #766, #845 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #785 `phone <- (addr<=11, city<=10, class<=3, name<=11, type<=7) [RHS<=8]` | #783, #791, #797, #801, #802, #812 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #789 `phone <- (addr<=12, city<=8, class<=2, name<=12, type<=7) [RHS<=8]` | #792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #823 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #836 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #858 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #865, #875 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #860 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #862, #864, #866, #867, #869, #874 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #876 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #879, #880 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #885 `phone <- (city<=4, class<=2, name<=6, type<=7) [RHS<=7]` | #891, #961 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #986 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #886, #887, #893, #896, #898, #902, #905, #908, #919, #929, #939, #941, #989, #990 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #933 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #890, #935, #936, #938, #943, #960, #962, #970, #974, #979 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #982 `phone <- (addr<=1, type<=1) [RHS<=7]` | #894, #895, #897, #907, #928, #1000 | condizione ridondante × 6 |
| RHS=phone, soglia 7 | #903 `phone <- (addr<=6, class<=4, name<=12, type<=5) [RHS<=7]` | #968 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #904 `phone <- (addr<=10, class<=2, name<=12, type<=4) [RHS<=7]` | #910, #911 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #906 `phone <- (addr<=12, class<=2, name<=7, type<=5) [RHS<=7]` | #909, #942 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #912 `phone <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=7]` | #967 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #914 `phone <- (addr<=5, class<=12, name<=8, type<=4) [RHS<=7]` | #923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #916 `phone <- (addr<=6, class<=12, name<=12, type<=2) [RHS<=7]` | #917, #924, #926, #955, #964, #965 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=phone, soglia 7 | #918 `phone <- (addr<=8, class<=12, name<=6, type<=5) [RHS<=7]` | #927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #920 `phone <- (addr<=4, class<=12, name<=12, type<=4) [RHS<=7]` | #925, #966 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1006 `phone <- (class<=0) [RHS<=7]` | #921, #931, #932, #934, #973, #983, #984, #991, #993, #994, #996, #997, #998, #999, #1003 | condizione ridondante × 15 |
| RHS=phone, soglia 7 | #1004 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #944, #1005 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #947 `phone <- (addr<=9, city<=4, class<=9, name<=12, type<=2) [RHS<=7]` | #954, #956 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #952 `phone <- (addr<=9, city<=4, class<=12, name<=8, type<=3) [RHS<=7]` | #953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #975 `phone <- (addr<=3, city<=4, class<=12, name<=11) [RHS<=7]` | #976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #995 `phone <- (addr<=1, class<=12) [RHS<=7]` | #981, #985 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #987 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1045 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1009, #1027, #1028, #1046, #1049, #1050, #1051 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1010 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #1029, #1032, #1034, #1043, #1044 | condizione ridondante × 5 |
| RHS=phone, soglia 6 | #1047 `phone <- (addr<=2, class<=12, type<=2) [RHS<=6]` | #1011, #1013, #1014, #1015, #1016, #1017, #1018, #1020, #1022, #1023, #1024, #1052, #1053 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1012 `phone <- (addr<=5, class<=7, name<=9, type<=1) [RHS<=6]` | #1019, #1021, #1025 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 6 | #1031 `phone <- (addr<=5, city<=4, class<=7, name<=9, type<=1) [RHS<=6]` | #1033, #1036, #1042 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 5 | #1091 `phone <- (addr<=1, class<=12, type<=6) [RHS<=5]` | #1054 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1087 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1055, #1056, #1058, #1059, #1060, #1061, #1062, #1064, #1065, #1066, #1067, #1068, #1069, #1070, #1071, #1072, #1073, #1074, #1075, #1076, #1078, #1079, #1080, #1082, #1083, #1084, #1085, #1092, #1099, #1102, #1103 | condizione ridondante × 31 |
| RHS=phone, soglia 5 | #1088 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1057, #1077, #1086, #1089, #1090, #1093, #1094, #1095, #1096, #1097, #1098, #1100, #1101 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1104 `phone <- (city<=4, class<=0) [RHS<=4]` | #1110, #1117 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1111 `phone <- (class<=0, type<=10) [RHS<=4]` | #1105, #1106, #1108, #1109, #1112, #1113, #1114, #1115, #1116, #1118, #1119, #1120, #1121, #1122, #1123, #1124, #1125, #1126, #1127 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1147 `phone <- (addr<=1, class<=12, type<=2) [RHS<=2]` | #1130, #1134, #1136, #1137, #1140 | condizione ridondante × 5 |
| RHS=phone, soglia 2 | #1141 `phone <- (class<=0, type<=9) [RHS<=2]` | #1131, #1132, #1133, #1138, #1139, #1142, #1144, #1146, #1148, #1149, #1150, #1151, #1152, #1153 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1143 `phone <- (class<=12, name<=2, type<=5) [RHS<=2]` | #1135, #1145 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1158 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1154, #1155, #1156, #1159, #1160, #1161, #1162, #1163, #1167, #1169, #1170, #1171 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 6 | #1179 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1180 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1194 `class <- (name<=1, phone<=5) [RHS<=1]` | #1188, #1189, #1195 | condizione ridondante × 3 |
| RHS=class, soglia 0 | #1221 `class <- (name<=0, phone<=6) [RHS<=0]` | #1208, #1209, #1210, #1211, #1212, #1213, #1215, #1222, #1223, #1224, #1229, #1230, #1231, #1232, #1233, #1234, #1235 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 487 | `phone <- (city<=12) [RHS<=12]` | 10727 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 4181 |

Copertura: Cov(A→B) = 37.71%, Cov(B→A) = 98.32%; il minimo è 37.71%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 709 regole riduce il termine quadratico di circa **3.2 volte** ((1262/709)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 84 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_52_4/soglia_12/rfd_potate_restaurant_52_4_soglia_12.csv`
