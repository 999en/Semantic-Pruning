# Potatura semantica delle RFD — restaurant_104_4, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_restaurant.csv`
- Dataset: `restaurant_104_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1262 |
| RFD dopo il pruning | 764 |
| RFD rimosse | 498 |
| Riduzione | 39.5% |
| Gruppi (RHS, soglia RHS) | 31 |
| Cluster totali | 764 |
| Cluster con più di una RFD | 205 |
| Cluster da una sola RFD | 559 |
| RFD con donor set vuoto (non fuse) | 161 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.73x |

## Lettura del risultato

La riduzione è 39.5% (498 regole su 1262). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 205 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=city, soglia RHS=11. Cluster di 3 regole; rappresentante scelta: #157 `city <- (addr<=12, class<=2, phone<=6, type<=6) [RHS<=11]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 157 | `city <- (addr<=12, class<=2, phone<=6, type<=6) [RHS<=11]` | 4 | 9 | 0.1111 | 0.0000 | **rappresentante** |
| 188 | `city <- (addr<=12, class<=2, name<=12, phone<=6, type<=6) [RHS<=11]` | 5 | 9 | 0.1111 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #188 ha 5 attributi LHS contro 4 di #157, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=10. Cluster di 16 regole; rappresentante scelta: #325 `city <- (addr<=2, class<=12, type<=6) [RHS<=10]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 298 | `city <- (name<=4, phone<=5, type<=6) [RHS<=10]` | 3 | 6 | 2.5000 | 0.1667 | sbilanciata (somma distanze 2.5000 contro 1.3333) |
| 325 | `city <- (addr<=2, class<=12, type<=6) [RHS<=10]` | 3 | 5 | 1.3333 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #325 ha la somma di distanze minima (1.3333). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #298 (2.5000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 12 | #8 `city <- (addr<=6, name<=8, phone<=6) [RHS<=12]` | #64 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #9 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #77 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #36 `city <- (addr<=8, class<=1, name<=12) [RHS<=12]` | #13, #38 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #17 `city <- (addr<=12, class<=2, name<=12, phone<=6) [RHS<=12]` | #18 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #19 `city <- (addr<=8, class<=12, name<=8, phone<=8) [RHS<=12]` | #24 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #35 `city <- (addr<=9, class<=12, name<=7) [RHS<=12]` | #23 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #25 `city <- (phone<=2) [RHS<=12]` | #91 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #50 `city <- (class<=2, name<=6) [RHS<=12]` | #26 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #28 `city <- (addr<=9, name<=4) [RHS<=12]` | #85, #111 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #31 `city <- (addr<=6, name<=7) [RHS<=12]` | #63, #113, #118 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #41 `city <- (addr<=5, class<=12) [RHS<=12]` | #42 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #54 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #56 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #107 `city <- (addr<=9, name<=9, type<=4) [RHS<=12]` | #57, #74 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #115 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #60, #68, #78, #114 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 12 | #110 `city <- (addr<=9, name<=5, type<=11) [RHS<=12]` | #65 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #120 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #67 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #116 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #69, #75 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #92 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #82, #94 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 12 | #99 `city <- (addr<=8, class<=12, phone<=6) [RHS<=12]` | #83 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #100 `city <- (addr<=10, phone<=6, type<=3) [RHS<=12]` | #104 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #122 `city <- (addr<=12, class<=12, name<=10, type<=3) [RHS<=11]` | #123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #124 `city <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=11]` | #130, #182, #183 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #125 `city <- (addr<=12, class<=12, name<=7, type<=5) [RHS<=11]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #126 `city <- (addr<=11, class<=12, name<=5, type<=9) [RHS<=11]` | #128, #129, #167, #176, #177, #178 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #142 `city <- (name<=3, phone<=5, type<=9) [RHS<=11]` | #127, #148, #199, #203, #225, #226, #227, #248, #249 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=city, soglia 11 | #132 `city <- (addr<=8, class<=1, name<=12, type<=9) [RHS<=11]` | #137, #140, #174 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #136 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #134, #138 | sbilanciata × 2 |
| RHS=city, soglia 11 | #222 `city <- (addr<=6, name<=4, type<=9) [RHS<=11]` | #144, #234, #239, #251 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 11 | #165 `city <- (name<=1, type<=9) [RHS<=11]` | #149, #150 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #153 `city <- (addr<=12, class<=12, phone<=5, type<=6) [RHS<=11]` | #170 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #154 `city <- (addr<=12, class<=4, phone<=5, type<=9) [RHS<=11]` | #171, #186 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #157 `city <- (addr<=12, class<=2, phone<=6, type<=6) [RHS<=11]` | #188, #194 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #160 `city <- (addr<=9, class<=6, phone<=7, type<=5) [RHS<=11]` | #184, #185, #193 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #164 `city <- (name<=2, type<=5) [RHS<=11]` | #233 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #277 `city <- (class<=12, name<=9, phone<=4, type<=9) [RHS<=11]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #175 `city <- (addr<=10, class<=12, name<=8, phone<=7, type<=9) [RHS<=11]` | #191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #180 `city <- (addr<=12, class<=12, name<=10, phone<=6, type<=6) [RHS<=11]` | #192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #195 `city <- (class<=12, name<=5, type<=5) [RHS<=11]` | #197, #198, #267 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 11 | #196 `city <- (class<=12, name<=4, type<=9) [RHS<=11]` | #275 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #200 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #207 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #210 `city <- (addr<=5, class<=12, type<=9) [RHS<=11]` | #211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #213 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #217 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #223 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #235 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #224 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #228 `city <- (addr<=5, name<=6, type<=9) [RHS<=11]` | #229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #241 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #252 `city <- (addr<=6, name<=6, phone<=6, type<=9) [RHS<=11]` | #245, #257 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #247 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #258 `city <- (addr<=9, name<=12, phone<=4, type<=3) [RHS<=11]` | #259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #260 `city <- (addr<=8, name<=12, phone<=5, type<=4) [RHS<=11]` | #262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #268 `city <- (class<=11, name<=6, phone<=7, type<=6) [RHS<=11]` | #265, #271 | sbilanciata × 2 |
| RHS=city, soglia 11 | #266 `city <- (class<=12, name<=5, phone<=7, type<=9) [RHS<=11]` | #272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #269 `city <- (class<=11, name<=6, phone<=6, type<=9) [RHS<=11]` | #270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #325 `city <- (addr<=2, class<=12, type<=6) [RHS<=10]` | #278, #287, #288, #289, #298, #304, #315, #318, #319, #342, #349, #358, #359, #363, #364 | condizione ridondante × 13; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #279 `city <- (addr<=10, class<=8, name<=10, type<=4) [RHS<=10]` | #281, #283, #311, #314 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 10 | #309 `city <- (name<=1, type<=6) [RHS<=10]` | #280, #296, #299, #300, #301, #322, #323, #324, #328, #337, #343, #355, #360, #361 | condizione ridondante × 14 |
| RHS=city, soglia 10 | #282 `city <- (addr<=7, class<=12, name<=10, type<=5) [RHS<=10]` | #312, #320 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #284 `city <- (addr<=7, class<=12, name<=9, type<=6) [RHS<=10]` | #321 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #286 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #290, #291, #292, #303, #307, #308 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=city, soglia 10 | #293 `city <- (addr<=12, class<=1, name<=9, type<=4) [RHS<=10]` | #313 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #295 `city <- (addr<=8, class<=4, name<=8, type<=6) [RHS<=10]` | #316 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #305 `city <- (addr<=7, class<=6, phone<=7, type<=5) [RHS<=10]` | #306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #327 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #340 `city <- (addr<=3, name<=10, type<=5) [RHS<=10]` | #354 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #341 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #345 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #365 `city <- (class<=1, name<=6, phone<=7, type<=6) [RHS<=10]` | #367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #372 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #383 | condizione ridondante × 1 |
| RHS=city, soglia 8 | #384 `city <- (addr<=12, class<=1, name<=7, type<=5) [RHS<=8]` | #386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #412 `city <- (name<=4, phone<=5, type<=4) [RHS<=5]` | #390, #401, #405, #418, #435, #436, #452, #453, #463, #465, #470, #471, #476, #479, #482 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 5 | #451 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #391, #392, #399, #408, #422, #423, #426, #427, #430, #439 | condizione ridondante × 10 |
| RHS=city, soglia 5 | #393 `city <- (addr<=9, class<=12, name<=9, type<=1) [RHS<=5]` | #395, #403, #442 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #394 `city <- (addr<=9, class<=12, name<=8, type<=4) [RHS<=5]` | #437, #438 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #450 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #396, #397, #400, #404, #425, #440, #455 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=city, soglia 5 | #398 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #406, #407, #443 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #409 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #402, #410, #411, #413, #414, #417, #419, #432, #444, #445, #448, #456, #457, #460, #468, #472, #481, #484 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 7 |
| RHS=city, soglia 5 | #416 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #446, #461 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #420 `city <- (addr<=12, class<=12, phone<=5, type<=4) [RHS<=5]` | #433 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #421 `city <- (addr<=10, class<=4, phone<=5, type<=5) [RHS<=5]` | #434 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #424 `city <- (addr<=7, class<=12, phone<=6, type<=5) [RHS<=5]` | #431, #441 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #474 `city <- (addr<=12, name<=9, phone<=3, type<=5) [RHS<=5]` | #483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #475 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #486 `phone <- (type<=12) [RHS<=12]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #506 `phone <- (name<=12, type<=1) [RHS<=11]` | #495 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #513 `phone <- (addr<=10, name<=8) [RHS<=11]` | #498 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #511 `phone <- (addr<=10, type<=4) [RHS<=11]` | #502 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #510 `phone <- (addr<=12, type<=1) [RHS<=11]` | #503 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #508 `phone <- (addr<=12, city<=5) [RHS<=11]` | #509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #520 `phone <- (addr<=10, name<=12, type<=10) [RHS<=11]` | #523 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #535 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #538 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #543 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #541, #548 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #542 `phone <- (addr<=12, city<=5, name<=6) [RHS<=10]` | #546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #571 `phone <- (addr<=6, name<=6) [RHS<=10]` | #545 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #547 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #598 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #551 `phone <- (name<=1) [RHS<=10]` | #569 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #558 `phone <- (addr<=11, city<=5, type<=4) [RHS<=10]` | #559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #570 `phone <- (addr<=11, name<=3) [RHS<=10]` | #587 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #577 `phone <- (addr<=10, class<=10) [RHS<=10]` | #573 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #581 `phone <- (addr<=9, name<=8, type<=2) [RHS<=10]` | #596 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #582 `phone <- (addr<=11, name<=5, type<=8) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #599 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #601 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #602 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #607 `phone <- (addr<=12, city<=5, name<=12, type<=3) [RHS<=10]` | #616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #692 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #620, #691 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #621 `phone <- (addr<=9, city<=7, class<=12, type<=8) [RHS<=9]` | #623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #629 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #624 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #685 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #625 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #631 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #632 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #635 `phone <- (addr<=11, class<=3, name<=12, type<=8) [RHS<=9]` | #665 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #636 `phone <- (addr<=9, class<=12, name<=12, type<=4) [RHS<=9]` | #668 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #639 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #637, #640 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #641 `phone <- (addr<=9, class<=11, name<=12, type<=5) [RHS<=9]` | #642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #644 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #664 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #696 `phone <- (city<=5, name<=3) [RHS<=9]` | #645 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #648 `phone <- (city<=7, name<=3, type<=5) [RHS<=9]` | #649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #653 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #656, #714 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #655 `phone <- (addr<=11, city<=9, name<=3) [RHS<=9]` | #709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #679 `phone <- (addr<=6, name<=5) [RHS<=9]` | #657, #658, #660 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #678 `phone <- (addr<=2, name<=11) [RHS<=9]` | #659 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #661 `phone <- (addr<=9, city<=11, class<=9, name<=11, type<=9) [RHS<=9]` | #662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #666 `phone <- (addr<=12, city<=11, class<=3, name<=9, type<=8) [RHS<=9]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #669 `phone <- (name<=0) [RHS<=9]` | #676, #697 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #677 `phone <- (addr<=2, type<=9) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #672 `phone <- (addr<=11, city<=7, class<=3, name<=11) [RHS<=9]` | #673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #706 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #674 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #682 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #713 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #687 `phone <- (addr<=8, class<=12, type<=4) [RHS<=9]` | #689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #710 `phone <- (addr<=12, name<=3, type<=4) [RHS<=9]` | #715, #722 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #723 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #716, #720 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #721 `phone <- (addr<=11, city<=9, name<=4, type<=9) [RHS<=9]` | #719, #725 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #730 `phone <- (addr<=11, city<=12, class<=1, type<=5) [RHS<=8]` | #734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #837 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #735 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #737 `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | #740, #752 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #738 `phone <- (addr<=11, class<=1, name<=11, type<=5) [RHS<=8]` | #756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #742 `phone <- (addr<=7, class<=12, name<=12, type<=5) [RHS<=8]` | #743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #744 `phone <- (addr<=9, class<=9, name<=12, type<=4) [RHS<=8]` | #819 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #745 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #808 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #746 `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | #805 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #747 `phone <- (addr<=7, class<=7, name<=12, type<=7) [RHS<=8]` | #751, #810 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #854 `phone <- (addr<=7, class<=2, name<=12) [RHS<=8]` | #748, #754, #759, #784, #788, #793, #798, #799, #800, #813, #821, #822 | condizione ridondante × 12 |
| RHS=phone, soglia 8 | #750 `phone <- (addr<=9, class<=12, name<=7, type<=9) [RHS<=8]` | #814 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #753 `phone <- (addr<=12, class<=2, name<=7, type<=10) [RHS<=8]` | #790 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #845 `phone <- (city<=6, name<=2) [RHS<=8]` | #755, #764, #765, #766, #777, #847, #851, #878 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #757 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #804 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #758 `phone <- (addr<=12, class<=3, name<=7, type<=9) [RHS<=8]` | #795, #809, #828 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #760 `phone <- (addr<=12, class<=3, name<=8, type<=7) [RHS<=8]` | #815 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #761 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #770 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #832 `phone <- (addr<=2, name<=7) [RHS<=8]` | #775 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #776 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #872 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #834 `phone <- (addr<=6, name<=3) [RHS<=8]` | #778, #779, #859, #863, #868 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #781 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #791 `phone <- (addr<=10, city<=8, class<=3, name<=12, type<=8) [RHS<=8]` | #782, #796, #802, #812 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=phone, soglia 8 | #783 `phone <- (addr<=11, city<=11, class<=3, name<=10, type<=7) [RHS<=8]` | #785, #797, #801, #811 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=phone, soglia 8 | #786 `phone <- (addr<=9, city<=12, class<=11, name<=12, type<=5) [RHS<=8]` | #816, #817, #818 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #792 `phone <- (addr<=12, city<=7, class<=2, name<=12, type<=8) [RHS<=8]` | #789, #794, #820 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #806 `phone <- (addr<=8, city<=9, class<=8, name<=12, type<=8) [RHS<=8]` | #807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #852 `phone <- (addr<=10, class<=12, name<=4) [RHS<=8]` | #824, #853, #856 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #842 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #858 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #862, #865, #867, #869, #873, #874, #875 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #864 `phone <- (addr<=12, city<=7, name<=4, type<=2) [RHS<=8]` | #866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #876 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #877 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #882 `phone <- (city<=6, class<=12, name<=4, type<=10) [RHS<=8]` | #883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #991 `phone <- (city<=6, name<=1) [RHS<=7]` | #890, #921, #931, #949, #963, #969, #973, #978, #979, #992, #993, #996, #997, #1003 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #896 `phone <- (city<=7, class<=3, name<=5, type<=5) [RHS<=7]` | #898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #902 `phone <- (addr<=8, class<=2, name<=10, type<=5) [RHS<=7]` | #903, #904, #905, #907, #913, #916, #922, #925, #939, #940, #941, #954, #959, #960, #966, #968, #971 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=phone, soglia 7 | #909 `phone <- (addr<=11, class<=3, name<=7, type<=5) [RHS<=7]` | #910, #911, #942, #943, #945, #951, #953, #970 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #912 `phone <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=7]` | #948, #950, #967 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #915 `phone <- (addr<=4, class<=8, name<=12, type<=5) [RHS<=7]` | #919, #958 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #932 `phone <- (city<=7, class<=12, name<=3) [RHS<=7]` | #934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #944 `phone <- (addr<=7, city<=4, class<=4, name<=12, type<=6) [RHS<=7]` | #962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #947 `phone <- (addr<=9, city<=4, class<=9, name<=12, type<=2) [RHS<=7]` | #955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #956 `phone <- (addr<=9, city<=4, class<=12, name<=12, type<=1) [RHS<=7]` | #964, #965 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #972 `phone <- (addr<=12, city<=4, class<=1, name<=6) [RHS<=7]` | #961 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #974 `phone <- (addr<=12, city<=4, class<=12, name<=4) [RHS<=7]` | #977, #980 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #981 `phone <- (addr<=0, type<=7) [RHS<=7]` | #989, #990 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #983 `phone <- (addr<=5, name<=3) [RHS<=7]` | #999 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #995 `phone <- (addr<=1, class<=12) [RHS<=7]` | #985 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1048 `phone <- (city<=4, name<=1) [RHS<=6]` | #1027, #1028 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1049 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1046 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1087 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1054, #1090, #1091, #1094, #1101 | condizione ridondante × 5 |
| RHS=phone, soglia 5 | #1081 `phone <- (city<=4, class<=12, name<=2) [RHS<=5]` | #1086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1104 `phone <- (city<=4, class<=0) [RHS<=4]` | #1109, #1110, #1113, #1114, #1115, #1117, #1125 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 4 | #1111 `phone <- (class<=0, type<=10) [RHS<=4]` | #1119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1118 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1116 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1127 `phone <- (addr<=0, city<=5, class<=5) [RHS<=4]` | #1126 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #1128 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1139 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1138, #1142, #1150, #1151, #1152, #1153 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=phone, soglia 2 | #1145 `phone <- (addr<=1, class<=10, type<=5) [RHS<=2]` | #1146, #1148 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 1 | #1158 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1167, #1171 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 6 | #1179 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1180 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1188 `class <- (name<=12, phone<=1, type<=2) [RHS<=1]` | #1195 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1194 `class <- (name<=1, phone<=5) [RHS<=1]` | #1189 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1196 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1190, #1201, #1202, #1204 | condizione ridondante × 4 |
| RHS=class, soglia 1 | #1197 `class <- (addr<=12, phone<=1, type<=2) [RHS<=1]` | #1191, #1192, #1198, #1199, #1200 | condizione ridondante × 5 |
| RHS=class, soglia 0 | #1226 `class <- (addr<=12, name<=1) [RHS<=0]` | #1205, #1206, #1207, #1227, #1228, #1254 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1208 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1211, #1212, #1213, #1230, #1231 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1235 `class <- (city<=6, name<=0) [RHS<=0]` | #1209, #1221, #1222, #1223, #1224, #1229, #1232, #1233 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=class, soglia 0 | #1210 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #1215, #1234 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 0 | #1238 `class <- (addr<=6, name<=4, phone<=4, type<=4) [RHS<=0]` | #1216, #1217, #1219, #1239, #1240, #1241, #1242, #1243, #1246, #1247, #1248, #1249 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 3 |
| RHS=class, soglia 0 | #1236 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1218, #1220, #1237, #1244, #1245, #1250, #1251, #1252, #1253, #1255, #1256, #1257, #1258, #1259, #1260, #1261 | condizione ridondante × 16 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 486 | `phone <- (type<=12) [RHS<=12]` | 14722 |
| 489 | `phone <- (name<=12) [RHS<=12]` | 8268 |

Copertura: Cov(A→B) = 47.69%, Cov(B→A) = 94.42%; il minimo è 47.69%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1262 a 764 regole riduce il termine quadratico di circa **2.7 volte** ((1262/764)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 161 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_104_4/soglia_12/rfd_potate_restaurant_104_4_soglia_12.csv`
