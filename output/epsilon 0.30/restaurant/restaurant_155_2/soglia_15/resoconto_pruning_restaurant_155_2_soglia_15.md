# Potatura semantica delle RFD — restaurant_155_2, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_155_2.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 882 |
| RFD rimosse | 1079 |
| Riduzione | 55.0% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 882 |
| Cluster con più di una RFD | 400 |
| Cluster da una sola RFD | 482 |
| RFD con donor set vuoto (non fuse) | 17 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.94x |

## Lettura del risultato

La riduzione è 55.0% (1079 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 400 cluster fusi la copertura reciproca minima è 0.7027, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 5 regole; rappresentante scelta: #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1065 | `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | 4 | 48 | 0.3450 | 0.0000 | **rappresentante** |
| 1066 | `phone <- (addr<=7, class<=15, name<=12, type<=8) [RHS<=9]` | 4 | 46 | 0.5754 | 0.1250 | sbilanciata (somma distanze 0.5754 contro 0.3450) |
| 1104 | `phone <- (addr<=7, city<=11, class<=15, name<=10, type<=9) [RHS<=9]` | 5 | 46 | 0.3554 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1104 ha 5 attributi LHS contro 4 di #1065, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=5. Cluster di 38 regole; rappresentante scelta: #1693 `phone <- (addr<=2, name<=5, type<=2) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1685 | `phone <- (addr<=2, class<=10, type<=2) [RHS<=5]` | 3 | 4 | 9.0000 | 0.2500 | sbilanciata (somma distanze 9.0000 contro 1.0000) |
| 1693 | `phone <- (addr<=2, name<=5, type<=2) [RHS<=5]` | 3 | 3 | 1.0000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (3 attributi), #1693 ha la somma di distanze minima (1.0000). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #1685 (9.0000). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 15 | #20 `city <- (class<=8, type<=5) [RHS<=15]` | #5 | condizione ridondante × 1 |
| RHS=city, soglia 15 | #21 `city <- (class<=3, name<=15, type<=10) [RHS<=15]` | #6, #28 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 15 | #25 `city <- (class<=2, phone<=8) [RHS<=15]` | #27 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 14 | #47 `city <- (addr<=13, class<=15, type<=3) [RHS<=14]` | #32 | condizione ridondante × 1 |
| RHS=city, soglia 14 | #61 `city <- (class<=2, name<=9) [RHS<=14]` | #37 | condizione ridondante × 1 |
| RHS=city, soglia 14 | #41 `city <- (addr<=10, type<=1) [RHS<=14]` | #48 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #122 `city <- (addr<=13, phone<=5) [RHS<=13]` | #65 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #97 `city <- (addr<=9, name<=8) [RHS<=13]` | #66 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #72 `city <- (addr<=13, class<=15, name<=15, type<=3) [RHS<=13]` | #75, #127 | sbilanciata × 2 |
| RHS=city, soglia 13 | #79 `city <- (addr<=14, class<=7, name<=15, phone<=9) [RHS<=13]` | #74, #77 | sbilanciata × 2 |
| RHS=city, soglia 13 | #139 `city <- (addr<=15, class<=14, phone<=6) [RHS<=13]` | #78, #126 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #146 `city <- (addr<=15, phone<=6, type<=3) [RHS<=13]` | #80 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #149 `city <- (addr<=14, phone<=7, type<=1) [RHS<=13]` | #81 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #82 `city <- (addr<=14, name<=7, phone<=10, type<=5) [RHS<=13]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #152 `city <- (addr<=10, name<=15, type<=1) [RHS<=13]` | #84 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #91 `city <- (class<=11, name<=9, type<=3) [RHS<=13]` | #89, #160 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 13 | #92 `city <- (class<=3, name<=9, type<=8) [RHS<=13]` | #95 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #120 `city <- (addr<=8, phone<=8) [RHS<=13]` | #99, #136 | sbilanciata × 2 |
| RHS=city, soglia 13 | #102 `city <- (addr<=15, class<=9, type<=3) [RHS<=13]` | #132 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #103 `city <- (addr<=13, class<=10, type<=3) [RHS<=13]` | #128 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #104 `city <- (addr<=9, class<=15) [RHS<=13]` | #105, #107, #137 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #109, #142 | sbilanciata × 2 |
| RHS=city, soglia 13 | #112 `city <- (class<=14, name<=6, phone<=7) [RHS<=13]` | #119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #113 `city <- (class<=14, name<=8, phone<=6) [RHS<=13]` | #157 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #124 `city <- (class<=2, name<=8) [RHS<=13]` | #115 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #117 `city <- (class<=7, name<=8, phone<=7) [RHS<=13]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #121 `city <- (addr<=9, phone<=6) [RHS<=13]` | #147 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #138 `city <- (addr<=12, class<=7, phone<=7) [RHS<=13]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #150 `city <- (addr<=9, phone<=8, type<=4) [RHS<=13]` | #155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #159 `city <- (class<=12, name<=7, phone<=8, type<=8) [RHS<=13]` | #158, #161 | sbilanciata × 2 |
| RHS=city, soglia 13 | #164 `city <- (class<=6, name<=9, phone<=8, type<=10) [RHS<=13]` | #162, #163 | sbilanciata × 2 |
| RHS=city, soglia 12 | #168 `city <- (addr<=14, name<=15, phone<=4) [RHS<=12]` | #252 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #212 `city <- (addr<=7, name<=5) [RHS<=12]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #171 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #264 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #173 `city <- (addr<=15, class<=8, name<=7, type<=5) [RHS<=12]` | #297 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #176 `city <- (addr<=13, class<=7, name<=6, type<=7) [RHS<=12]` | #174, #175, #287, #337 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=city, soglia 12 | #178 `city <- (addr<=15, class<=7, name<=10, type<=4) [RHS<=12]` | #179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #299 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #182 `city <- (addr<=12, class<=15, name<=10, type<=3) [RHS<=12]` | #300 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #184 `city <- (phone<=3, type<=10) [RHS<=12]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #205 `city <- (addr<=13, class<=7, name<=8, phone<=7) [RHS<=12]` | #185, #288 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #186 `city <- (addr<=9, class<=2, name<=14, phone<=7) [RHS<=12]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #305 `city <- (addr<=15, class<=2, phone<=6) [RHS<=12]` | #188, #197 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #220 `city <- (addr<=8, class<=1, name<=15) [RHS<=12]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #227 `city <- (class<=11, name<=6, phone<=7) [RHS<=12]` | #190, #230 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 12 | #219 `city <- (addr<=9, class<=15, name<=7) [RHS<=12]` | #191, #199, #204 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #194 `city <- (addr<=15, class<=4, name<=10, phone<=6) [RHS<=12]` | #201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #314 `city <- (addr<=8, class<=15, phone<=6) [RHS<=12]` | #195, #203, #279 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #311 `city <- (addr<=12, class<=15, phone<=5) [RHS<=12]` | #196, #280, #312 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 12 | #310 `city <- (addr<=7, class<=6, phone<=7) [RHS<=12]` | #200 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #217 `city <- (addr<=15, class<=2, name<=7) [RHS<=12]` | #202 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #214 `city <- (addr<=6, name<=7) [RHS<=12]` | #335 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #216 `city <- (addr<=12, class<=3, name<=7) [RHS<=12]` | #222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #224 `city <- (addr<=7, class<=1) [RHS<=12]` | #306 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #225 `city <- (addr<=5, class<=15) [RHS<=12]` | #226, #307 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #233 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #323 `city <- (addr<=9, name<=9, type<=4) [RHS<=12]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #238 `city <- (addr<=15, name<=13, phone<=6, type<=1) [RHS<=12]` | #255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #331 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #239, #256 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #241 `city <- (addr<=14, name<=9, phone<=5, type<=12) [RHS<=12]` | #246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #316 `city <- (addr<=9, phone<=6, type<=4) [RHS<=12]` | #242 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #317 `city <- (addr<=14, phone<=5, type<=4) [RHS<=12]` | #243, #250, #251 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #315 `city <- (addr<=10, phone<=6, type<=3) [RHS<=12]` | #244, #268 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #320 `city <- (addr<=15, phone<=5, type<=3) [RHS<=12]` | #253, #269 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #257, #262 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #334 `city <- (addr<=12, name<=7, type<=1) [RHS<=12]` | #258 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #260 `city <- (addr<=12, name<=8, phone<=9, type<=3) [RHS<=12]` | #261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #330 `city <- (addr<=6, name<=8, type<=8) [RHS<=12]` | #265 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #336 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #270 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #304 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #277 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #289 `city <- (addr<=15, class<=13, name<=7, phone<=7, type<=9) [RHS<=12]` | #290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #291 `city <- (addr<=12, class<=15, name<=7, phone<=7, type<=9) [RHS<=12]` | #292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #294 `city <- (addr<=15, class<=15, name<=9, phone<=6, type<=11) [RHS<=12]` | #296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #318 `city <- (addr<=10, phone<=4, type<=8) [RHS<=12]` | #319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #339 `city <- (addr<=11, class<=15, name<=10, type<=3) [RHS<=11]` | #374, #421, #461 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #432, #433, #441 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #465 `city <- (class<=13, name<=5, type<=5) [RHS<=11]` | #342 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #343 `city <- (addr<=11, class<=15, name<=5, type<=9) [RHS<=11]` | #344, #345, #424, #426, #440 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=city, soglia 11 | #348 `city <- (addr<=15, class<=7, name<=6, type<=6) [RHS<=11]` | #346, #425, #442, #462, #548, #552, #553, #554 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=city, soglia 11 | #347 `city <- (addr<=10, class<=15, name<=6, type<=9) [RHS<=11]` | #423 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #349 `city <- (addr<=15, class<=3, name<=7, type<=7) [RHS<=11]` | #455 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #474 `city <- (addr<=12, class<=3, type<=2) [RHS<=11]` | #350 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #351 `city <- (addr<=14, class<=7, name<=10, type<=4) [RHS<=11]` | #353, #443 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #352 `city <- (addr<=15, class<=8, name<=10, type<=2) [RHS<=11]` | #373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #354 `city <- (addr<=14, class<=15, name<=9, type<=1) [RHS<=11]` | #355, #404, #437 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #359 `city <- (addr<=15, class<=6, name<=7, type<=5) [RHS<=11]` | #356, #451 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #365 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #357, #369 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #360, #367, #477 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #361 `city <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=11]` | #453 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #364 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #368 `city <- (addr<=15, class<=6, name<=12, type<=2) [RHS<=11]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #372 `city <- (addr<=15, class<=15, name<=8, type<=1) [RHS<=11]` | #460 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #380 `city <- (name<=12, phone<=3, type<=9) [RHS<=11]` | #507 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #385 `city <- (name<=2, phone<=9, type<=6) [RHS<=11]` | #384, #492, #503 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=city, soglia 11 | #387 `city <- (addr<=12, class<=15, phone<=4, type<=9) [RHS<=11]` | #410, #413 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #388 `city <- (addr<=12, class<=15, phone<=5, type<=6) [RHS<=11]` | #420, #458 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #394 `city <- (addr<=12, class<=14, phone<=6, type<=3) [RHS<=11]` | #390, #438 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #391 `city <- (addr<=8, class<=15, phone<=6, type<=9) [RHS<=11]` | #457 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #392 `city <- (addr<=12, class<=2, phone<=6, type<=6) [RHS<=11]` | #450 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #473 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #393 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #479 `city <- (addr<=5, class<=15, type<=9) [RHS<=11]` | #397 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #398 `city <- (addr<=12, class<=13, phone<=6, type<=4) [RHS<=11]` | #456, #459 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #403 `city <- (addr<=1, type<=9) [RHS<=11]` | #468, #472 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #406 `city <- (addr<=15, class<=10, name<=13, phone<=5, type<=6) [RHS<=11]` | #411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #408 `city <- (addr<=15, class<=15, name<=10, phone<=5, type<=9) [RHS<=11]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #409 `city <- (addr<=9, class<=15, name<=11, phone<=6, type<=9) [RHS<=11]` | #427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #557 `city <- (class<=5, name<=9, phone<=5, type<=9) [RHS<=11]` | #412, #448 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #415 `city <- (addr<=11, class<=2, name<=15, phone<=6, type<=9) [RHS<=11]` | #416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #430 `city <- (addr<=12, class<=11, name<=8, phone<=6, type<=9) [RHS<=11]` | #417, #418, #419 | sbilanciata × 3 |
| RHS=city, soglia 11 | #549 `city <- (class<=13, name<=5, phone<=7, type<=9) [RHS<=11]` | #431 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #435 `city <- (addr<=14, class<=7, name<=13, phone<=6, type<=4) [RHS<=11]` | #436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #444 `city <- (addr<=12, class<=7, name<=10, phone<=7, type<=5) [RHS<=11]` | #447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #445 `city <- (addr<=15, class<=6, name<=10, phone<=6, type<=6) [RHS<=11]` | #454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #464 `city <- (class<=15, name<=4, type<=9) [RHS<=11]` | #559 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #469 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #470, #471 | sbilanciata × 2 |
| RHS=city, soglia 11 | #481 `city <- (addr<=8, phone<=5, type<=4) [RHS<=11]` | #539 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #482 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #519, #538 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #483 `city <- (addr<=5, phone<=6, type<=4) [RHS<=11]` | #534 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #484 `city <- (addr<=9, phone<=4, type<=3) [RHS<=11]` | #537 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #486 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #487, #540 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #489 `city <- (addr<=2, phone<=6, type<=8) [RHS<=11]` | #531 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #493 `city <- (addr<=6, name<=4, type<=9) [RHS<=11]` | #520 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #494 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #495 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #512 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #496 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #497, #528 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #498 `city <- (addr<=5, name<=6, type<=9) [RHS<=11]` | #522, #523 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #505 `city <- (addr<=15, name<=7, phone<=4, type<=9) [RHS<=11]` | #506, #508 | sbilanciata × 2 |
| RHS=city, soglia 11 | #509 `city <- (addr<=13, name<=3, phone<=6, type<=9) [RHS<=11]` | #516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #514 `city <- (addr<=12, name<=6, phone<=5, type<=5) [RHS<=11]` | #518, #524 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #527 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #545 `city <- (class<=14, name<=6, phone<=6, type<=6) [RHS<=11]` | #558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #613 `city <- (addr<=8, class<=1, type<=6) [RHS<=10]` | #561, #575 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #564 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #562, #594 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 10 | #566 `city <- (addr<=9, class<=15, name<=9, type<=4) [RHS<=10]` | #565, #595, #597 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 10 | #567 `city <- (addr<=7, class<=15, name<=9, type<=6) [RHS<=10]` | #603 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #569 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #573, #576, #578 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #570 `city <- (addr<=6, class<=15, name<=15, type<=5) [RHS<=10]` | #577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #571 `city <- (addr<=10, class<=15, name<=6, type<=6) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #572 `city <- (addr<=9, class<=15, name<=7, type<=6) [RHS<=10]` | #601 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #609 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #574 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #579 `city <- (name<=2, phone<=6, type<=6) [RHS<=10]` | #606, #621 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 10 | #580 `city <- (name<=6, phone<=5, type<=2) [RHS<=10]` | #630, #645 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #582 `city <- (name<=8, phone<=3, type<=6) [RHS<=10]` | #634 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #584 `city <- (name<=6, phone<=4, type<=6) [RHS<=10]` | #636 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #586 `city <- (addr<=10, class<=2, phone<=6, type<=6) [RHS<=10]` | #591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #593 `city <- (addr<=1, type<=6) [RHS<=10]` | #605, #612 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #616 `city <- (addr<=12, phone<=3, type<=6) [RHS<=10]` | #640 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #623 `city <- (addr<=2, name<=12, type<=6) [RHS<=10]` | #638 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #625 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #629 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #626 `city <- (addr<=6, name<=4, type<=6) [RHS<=10]` | #644 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #627 `city <- (addr<=8, name<=3, type<=6) [RHS<=10]` | #647 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #628 `city <- (addr<=5, name<=6, type<=6) [RHS<=10]` | #649 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #632 `city <- (addr<=6, name<=12, phone<=6, type<=2) [RHS<=10]` | #650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #635 `city <- (addr<=8, name<=7, phone<=5, type<=6) [RHS<=10]` | #646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #653 `city <- (class<=1, name<=6, phone<=7, type<=6) [RHS<=10]` | #657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #659 `city <- (addr<=3, class<=15, name<=12, type<=5) [RHS<=9]` | #665, #670 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 9 | #660 `city <- (addr<=9, class<=3, name<=12, type<=4) [RHS<=9]` | #664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #663 `city <- (addr<=15, class<=1, name<=8, type<=4) [RHS<=9]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #674 `city <- (addr<=12, phone<=3, type<=5) [RHS<=9]` | #669, #683 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 9 | #672 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #688 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #675 `city <- (addr<=3, phone<=6, type<=3) [RHS<=9]` | #684 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #681 `city <- (addr<=6, name<=15, phone<=5, type<=4) [RHS<=9]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #682 `city <- (addr<=3, name<=13, phone<=6, type<=5) [RHS<=9]` | #685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #695 `city <- (addr<=14, class<=1, name<=6, type<=5) [RHS<=5]` | #812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #699 `city <- (addr<=9, class<=15, name<=8, type<=4) [RHS<=5]` | #696, #751, #752, #753, #754 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=city, soglia 5 | #778 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #697, #706, #707, #711, #720, #741 | condizione ridondante × 6 |
| RHS=city, soglia 5 | #698 `city <- (addr<=14, class<=1, name<=13, type<=1) [RHS<=5]` | #767 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #702 `city <- (addr<=9, class<=14, name<=9, type<=1) [RHS<=5]` | #712, #766 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #782 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #704, #716, #774 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 5 | #705 `city <- (addr<=10, class<=4, name<=10, type<=4) [RHS<=5]` | #714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #708 `city <- (addr<=9, class<=3, name<=15, type<=4) [RHS<=5]` | #715, #717, #755 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #779 `city <- (addr<=10, class<=2, type<=2) [RHS<=5]` | #709, #718, #780 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #721 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #710, #722, #771, #787, #803 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=city, soglia 5 | #784 `city <- (addr<=6, class<=13, type<=4) [RHS<=5]` | #713 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #719 `city <- (addr<=7, class<=6, name<=9, type<=5) [RHS<=5]` | #770 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #723 `city <- (name<=6, phone<=4, type<=5) [RHS<=5]` | #810 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #725 `city <- (name<=9, phone<=3, type<=1) [RHS<=5]` | #806 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #743 `city <- (addr<=1, type<=5) [RHS<=5]` | #726, #733, #772, #776, #785 | condizione ridondante × 5 |
| RHS=city, soglia 5 | #729 `city <- (name<=8, phone<=3, type<=5) [RHS<=5]` | #727, #805 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #728 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #773, #790, #794 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #730 `city <- (addr<=9, class<=15, phone<=5, type<=5) [RHS<=5]` | #742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #731 `city <- (addr<=12, class<=15, phone<=4, type<=5) [RHS<=5]` | #746, #761 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #734 `city <- (addr<=10, class<=2, phone<=6, type<=5) [RHS<=5]` | #735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #736 `city <- (addr<=12, class<=15, phone<=5, type<=2) [RHS<=5]` | #760 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #738 `city <- (addr<=7, class<=14, phone<=6, type<=5) [RHS<=5]` | #737, #756, #757 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #739, #781 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #744 `city <- (addr<=10, class<=14, name<=10, phone<=6, type<=5) [RHS<=5]` | #769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #747 `city <- (addr<=12, class<=13, name<=11, phone<=5, type<=4) [RHS<=5]` | #762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #814 `city <- (class<=2, name<=8, phone<=5, type<=4) [RHS<=5]` | #748, #749, #750, #765 | condizione ridondante × 4 |
| RHS=city, soglia 5 | #816 `city <- (class<=15, name<=6, phone<=5, type<=2) [RHS<=5]` | #764 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #789 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #798 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #792 `city <- (addr<=6, name<=4, type<=5) [RHS<=5]` | #801 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #795 `city <- (addr<=15, name<=4, phone<=5, type<=5) [RHS<=5]` | #799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #800 `city <- (addr<=10, name<=7, phone<=5, type<=4) [RHS<=5]` | #809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #807 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #842 `phone <- (name<=14, type<=1) [RHS<=11]` | #829 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #845 `phone <- (addr<=11, city<=7) [RHS<=11]` | #834 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #849 `phone <- (addr<=10, name<=8) [RHS<=11]` | #835 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #837 `phone <- (class<=15, type<=9) [RHS<=11]` | #861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #847 `phone <- (addr<=10, type<=4) [RHS<=11]` | #838 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #846 `phone <- (addr<=13, type<=1) [RHS<=11]` | #839 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #855 `phone <- (addr<=15, name<=7, type<=4) [RHS<=11]` | #857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #860 `phone <- (addr<=10, name<=13, type<=10) [RHS<=11]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #866 `phone <- (addr<=15, city<=8, name<=6, type<=6) [RHS<=11]` | #872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #868 `phone <- (addr<=12, city<=13, name<=13, type<=5) [RHS<=11]` | #870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #873 `phone <- (city<=7, class<=15, name<=14, type<=3) [RHS<=10]` | #874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #879 `phone <- (addr<=13, class<=12, name<=14, type<=6) [RHS<=10]` | #878, #881, #972, #973 | sbilanciata × 4 |
| RHS=phone, soglia 10 | #934 `phone <- (addr<=14, class<=15, type<=5) [RHS<=10]` | #880 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #889 `phone <- (addr<=10, city<=11, name<=5) [RHS<=10]` | #983 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #890 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #893 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #895 `phone <- (addr<=11, city<=5, name<=8) [RHS<=10]` | #995 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #898 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #896, #905, #996 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #899 `phone <- (addr<=14, city<=4, name<=9) [RHS<=10]` | #998 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #909 `phone <- (name<=1) [RHS<=10]` | #900, #930, #957, #981 | condizione ridondante × 4 |
| RHS=phone, soglia 10 | #902 `phone <- (addr<=9, city<=9, name<=6) [RHS<=10]` | #903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #904 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #907 `phone <- (addr<=5, city<=7, name<=12) [RHS<=10]` | #1010 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #931 `phone <- (addr<=11, name<=3) [RHS<=10]` | #908 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #910 `phone <- (name<=2, type<=5) [RHS<=10]` | #991 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #914 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #916, #917, #1000 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #915 `phone <- (addr<=8, city<=7, type<=6) [RHS<=10]` | #920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #918 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #1011 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #925 `phone <- (class<=9, name<=13, type<=4) [RHS<=10]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #939, #971 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #937 `phone <- (addr<=14, class<=11, type<=6) [RHS<=10]` | #936, #938 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #944 `phone <- (addr<=10, class<=10) [RHS<=10]` | #940 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #950 `phone <- (addr<=15, class<=9, name<=9) [RHS<=10]` | #951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #953 `phone <- (addr<=7, name<=8, type<=5) [RHS<=10]` | #966 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #958 `phone <- (addr<=14, name<=3, type<=6) [RHS<=10]` | #965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #959 `phone <- (addr<=15, name<=3, type<=5) [RHS<=10]` | #960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #962 `phone <- (addr<=15, name<=5, type<=1) [RHS<=10]` | #980 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #963 `phone <- (addr<=11, name<=6, type<=2) [RHS<=10]` | #964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #977 `phone <- (addr<=11, city<=11, name<=8, type<=2) [RHS<=10]` | #1014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #985 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #987 `phone <- (addr<=11, city<=7, name<=11, type<=4) [RHS<=10]` | #1012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #988 `phone <- (addr<=9, city<=5, name<=15, type<=6) [RHS<=10]` | #990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #992 `phone <- (addr<=15, city<=5, name<=10, type<=3) [RHS<=10]` | #1006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #993 `phone <- (addr<=15, city<=5, name<=9, type<=4) [RHS<=10]` | #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #994 `phone <- (addr<=14, city<=5, name<=15, type<=3) [RHS<=10]` | #1015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #997 `phone <- (addr<=14, city<=5, name<=7, type<=7) [RHS<=10]` | #1008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1123 `phone <- (class<=2, name<=11, type<=6) [RHS<=9]` | #1017, #1048, #1093 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1124 `phone <- (addr<=13, class<=1, type<=8) [RHS<=9]` | #1018 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1045 `phone <- (addr<=13, class<=3, name<=11, type<=6) [RHS<=9]` | #1019, #1101 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1131 `phone <- (addr<=15, class<=3, type<=2) [RHS<=9]` | #1020, #1029, #1047, #1052, #1094 | condizione ridondante × 5 |
| RHS=phone, soglia 9 | #1126 `phone <- (addr<=12, class<=3, type<=4) [RHS<=9]` | #1022, #1139 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1132 `phone <- (addr<=13, class<=2, type<=4) [RHS<=9]` | #1023 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1024 `phone <- (addr<=15, city<=10, class<=1, type<=6) [RHS<=9]` | #1054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1025, #1056, #1060, #1095 | condizione ridondante × 4 |
| RHS=phone, soglia 9 | #1026 `phone <- (addr<=9, city<=7, class<=12, type<=8) [RHS<=9]` | #1032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1035 `phone <- (addr<=6, city<=9, class<=15) [RHS<=9]` | #1027, #1036 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1135 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #1028, #1055, #1057, #1091, #1092 | condizione ridondante × 5 |
| RHS=phone, soglia 9 | #1030 `phone <- (addr<=12, city<=4, class<=3, type<=15) [RHS<=9]` | #1109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1125 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #1031, #1127 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1033 `phone <- (addr<=12, city<=4, class<=2) [RHS<=9]` | #1037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1039 `phone <- (addr<=9, city<=2, class<=15) [RHS<=9]` | #1038, #1114, #1115 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1040, #1090, #1097, #1102, #1107 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 9 | #1046 `phone <- (addr<=11, class<=3, name<=12, type<=8) [RHS<=9]` | #1041, #1099, #1100, #1103, #1108 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 9 | #1148 `phone <- (addr<=12, class<=2, name<=9) [RHS<=9]` | #1043, #1053, #1064, #1071, #1153 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1130 `phone <- (addr<=9, class<=11, type<=4) [RHS<=9]` | #1049, #1050, #1051, #1128, #1129 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 9 | #1137 `phone <- (addr<=9, class<=5, type<=8) [RHS<=9]` | #1058, #1059, #1061, #1062 | condizione ridondante × 4 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1063, #1069, #1105 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1066, #1067, #1096, #1104 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1134 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #1070 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1074 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #1076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1078 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1080 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #1182 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1081 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1085 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #1084, #1087, #1172 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1118 `phone <- (addr<=2, name<=11) [RHS<=9]` | #1086 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1116, #1141, #1157, #1158, #1173, #1174, #1180 | condizione ridondante × 7 |
| RHS=phone, soglia 9 | #1117 `phone <- (addr<=2, type<=9) [RHS<=9]` | #1089 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1106 `phone <- (addr<=15, city<=4, class<=2, name<=15) [RHS<=9]` | #1098, #1110 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1147 `phone <- (addr<=14, class<=2, name<=8) [RHS<=9]` | #1111, #1112 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1145 `phone <- (addr<=13, class<=1, name<=11) [RHS<=9]` | #1113 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1121 `phone <- (class<=3, name<=5, type<=6) [RHS<=9]` | #1149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1122 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1144 `phone <- (addr<=6, class<=7) [RHS<=9]` | #1138 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1155 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #1183 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1159 `phone <- (addr<=12, name<=3, type<=4) [RHS<=9]` | #1160, #1165, #1169, #1181 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1179 `phone <- (addr<=14, city<=5, name<=4, type<=9) [RHS<=9]` | #1164, #1171, #1175, #1176 | sbilanciata × 4 |
| RHS=phone, soglia 9 | #1166 `phone <- (addr<=13, city<=8, name<=4, type<=2) [RHS<=9]` | #1168, #1170, #1177 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 9 | #1167 `phone <- (addr<=9, city<=9, name<=5, type<=8) [RHS<=9]` | #1178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1346 `phone <- (addr<=9, city<=4, class<=4, name<=11) [RHS<=8]` | #1184, #1273 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1347 `phone <- (addr<=11, city<=4, class<=3, name<=11) [RHS<=8]` | #1186, #1193, #1277, #1288, #1298, #1303, #1310, #1311, #1322, #1323 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=phone, soglia 8 | #1362 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #1187 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1368 `phone <- (addr<=12, class<=2, type<=3) [RHS<=8]` | #1188, #1191, #1199, #1219, #1227, #1230, #1244, #1328, #1369 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1366 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #1189, #1194, #1195, #1364, #1367, #1371 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1365 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #1190, #1196 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1192 `phone <- (addr<=13, city<=4, class<=1, type<=8) [RHS<=8]` | #1222, #1274, #1281, #1283, #1284, #1289, #1290, #1306, #1307, #1308, #1333, #1338 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1198 `phone <- (addr<=7, city<=4, class<=12) [RHS<=8]` | #1197, #1352, #1353 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1200 `phone <- (addr<=8, class<=2, name<=14, type<=7) [RHS<=8]` | #1221, #1243, #1335 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1201 `phone <- (addr<=12, class<=3, name<=14, type<=4) [RHS<=8]` | #1204, #1206, #1225, #1229, #1239, #1247, #1334 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1256 `phone <- (city<=7, name<=2, type<=5) [RHS<=8]` | #1202, #1203, #1205, #1226, #1241, #1399, #1402, #1403, #1407, #1411, #1422 | condizione ridondante × 11 |
| RHS=phone, soglia 8 | #1245 `phone <- (addr<=9, class<=15, name<=12, type<=3) [RHS<=8]` | #1209, #1223, #1278, #1294, #1329, #1330 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=phone, soglia 8 | #1211 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #1213, #1235, #1314 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1212 `phone <- (addr<=6, class<=8, name<=14, type<=6) [RHS<=8]` | #1279, #1318 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1376 `phone <- (addr<=14, class<=3, name<=5) [RHS<=8]` | #1215, #1231, #1286, #1351 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1216 `phone <- (addr<=14, class<=1, name<=9, type<=6) [RHS<=8]` | #1285, #1423 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1344 `phone <- (addr<=9, city<=4, class<=15, name<=7) [RHS<=8]` | #1217, #1233, #1234, #1313, #1325 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | #1218, #1238, #1240, #1315, #1321 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1224 `phone <- (addr<=14, class<=2, name<=8, type<=6) [RHS<=8]` | #1220, #1287, #1299, #1327 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1359 `phone <- (addr<=6, name<=3) [RHS<=8]` | #1228, #1261, #1379, #1380, #1381 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #1232 `phone <- (addr<=9, class<=15, name<=6, type<=9) [RHS<=8]` | #1312 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1242 `phone <- (addr<=13, class<=3, name<=7, type<=9) [RHS<=8]` | #1320 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1246 `phone <- (addr<=13, class<=3, name<=8, type<=7) [RHS<=8]` | #1275, #1302, #1304, #1309, #1340 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1377 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #1248, #1354, #1390 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1252, #1253, #1254, #1265, #1266, #1269, #1272, #1360, #1372, #1374, #1391, #1393, #1395, #1404, #1410, #1415, #1420 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1257 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #1421, #1424 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1258 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1260 `phone <- (city<=7, class<=1, name<=5) [RHS<=8]` | #1416, #1417, #1419 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1356 `phone <- (addr<=2, name<=7) [RHS<=8]` | #1263 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1264 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #1268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1398 `phone <- (addr<=7, name<=3, type<=9) [RHS<=8]` | #1267, #1400, #1405, #1408 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1409 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1341 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #1276, #1280, #1296, #1297, #1305, #1324, #1336, #1337 | condizione ridondante × 8 |
| RHS=phone, soglia 8 | #1291 `phone <- (addr<=9, city<=9, class<=15, name<=12, type<=5) [RHS<=8]` | #1282, #1292, #1293, #1295, #1301, #1326, #1331, #1332 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1345 `phone <- (addr<=8, city<=4, class<=15, name<=11) [RHS<=8]` | #1300 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1319 `phone <- (addr<=8, city<=12, class<=6, name<=12, type<=8) [RHS<=8]` | #1316, #1317 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1339 `phone <- (addr<=15, city<=7, class<=2, name<=6) [RHS<=8]` | #1342, #1348 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1382 `phone <- (addr<=14, class<=11, name<=4) [RHS<=8]` | #1343 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1385 `phone <- (addr<=5, class<=14, name<=12) [RHS<=8]` | #1349 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1389 `phone <- (addr<=6, class<=5, name<=14) [RHS<=8]` | #1350, #1386 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1361 `phone <- (addr<=4, class<=4, type<=13) [RHS<=8]` | #1388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1375 `phone <- (addr<=4, class<=2) [RHS<=8]` | #1363 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1392 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #1401, #1412, #1414 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1394 `phone <- (addr<=9, name<=3, type<=3) [RHS<=8]` | #1397, #1406, #1413 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1486 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #1425 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1426 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #1427, #1433, #1434, #1435, #1436, #1437 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3 |
| RHS=phone, soglia 7 | #1554 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1428, #1429, #1432, #1438, #1445, #1447, #1448, #1451, #1452, #1453, #1458, #1461, #1469, #1470, #1472, #1477, #1482, #1483, #1492, #1494, #1495, #1500, #1501, #1522, #1523, #1524, #1529, #1538, #1539, #1540, #1558, #1559, #1562, #1563, #1574, #1575, #1576, #1582, #1583 | condizione ridondante × 39 |
| RHS=phone, soglia 7 | #1488 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #1430 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1439 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #1505, #1526, #1546, #1552, #1580 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #1440 `phone <- (addr<=4, city<=4, class<=1) [RHS<=7]` | #1527, #1550 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1557 `phone <- (addr<=2, class<=15, type<=10) [RHS<=7]` | #1441, #1561 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1442 `phone <- (addr<=8, class<=2, name<=10, type<=5) [RHS<=7]` | #1444, #1446, #1493, #1499, #1536, #1537 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1560 `phone <- (addr<=5, class<=3, type<=4) [RHS<=7]` | #1443, #1455, #1479, #1480, #1534 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #1449 `phone <- (addr<=11, class<=3, name<=7, type<=5) [RHS<=7]` | #1450, #1454, #1456, #1474, #1478, #1496, #1497, #1498, #1502, #1504, #1532 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=phone, soglia 7 | #1577 `phone <- (addr<=4, name<=5, type<=2) [RHS<=7]` | #1457, #1462, #1464, #1476, #1508, #1520 | condizione ridondante × 6 |
| RHS=phone, soglia 7 | #1459 `phone <- (addr<=6, class<=12, name<=13, type<=2) [RHS<=7]` | #1467, #1518, #1519, #1530 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1460 `phone <- (addr<=7, class<=6, name<=13, type<=4) [RHS<=7]` | #1512, #1533 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1463 `phone <- (addr<=8, class<=15, name<=8, type<=2) [RHS<=7]` | #1465, #1509, #1510, #1514, #1515 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1466 `phone <- (addr<=4, class<=15, name<=14, type<=4) [RHS<=7]` | #1516 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1581 `phone <- (class<=0) [RHS<=7]` | #1471, #1481, #1484, #1490, #1542, #1543, #1555, #1564, #1565, #1566, #1567, #1569, #1570, #1571, #1578 | condizione ridondante × 15 |
| RHS=phone, soglia 7 | #1473 `phone <- (addr<=8, class<=8, name<=13, type<=1) [RHS<=7]` | #1506, #1507 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1489 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #1485, #1487, #1544, #1548, #1573 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1556 `phone <- (addr<=0, name<=12) [RHS<=7]` | #1491 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1579 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #1503, #1511, #1513 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1517 `phone <- (addr<=9, city<=4, class<=12, name<=13, type<=1) [RHS<=7]` | #1531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1545 `phone <- (addr<=3, city<=4, class<=15, name<=11) [RHS<=7]` | #1521 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1549 `phone <- (addr<=7, city<=4, class<=1, name<=8) [RHS<=7]` | #1525, #1535, #1541 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1547 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #1528, #1551 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1553 `phone <- (addr<=0, type<=7) [RHS<=7]` | #1568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1632 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1584, #1629 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1628 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1585, #1586, #1605, #1606, #1607, #1613, #1626, #1627, #1631, #1633, #1635, #1637 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1604 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #1587, #1588, #1589, #1590, #1591, #1592, #1593, #1594, #1595, #1596, #1597, #1599, #1600, #1601, #1602, #1603, #1608, #1609, #1610, #1611, #1612, #1614, #1615, #1616, #1617, #1618, #1619, #1620, #1621, #1622, #1623, #1624, #1625, #1636, #1638 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1630 `phone <- (addr<=2, class<=15, type<=2) [RHS<=6]` | #1598 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1684 `phone <- (addr<=1, class<=15, type<=6) [RHS<=5]` | #1639, #1683, #1686, #1687, #1695 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1693 `phone <- (addr<=2, name<=5, type<=2) [RHS<=5]` | #1640, #1641, #1643, #1644, #1645, #1646, #1647, #1648, #1649, #1650, #1651, #1652, #1653, #1654, #1655, #1656, #1657, #1658, #1659, #1660, #1661, #1662, #1663, #1664, #1666, #1668, #1669, #1672, #1673, #1674, #1675, #1676, #1677, #1678, #1685, #1696, #1697 | condizione ridondante × 36; sbilanciata × 1 |
| RHS=phone, soglia 5 | #1691 `phone <- (addr<=0, class<=11, name<=15) [RHS<=5]` | #1642 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1665, #1667, #1670, #1671, #1679, #1682, #1688, #1689, #1690, #1692, #1694 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1698 `phone <- (city<=4, class<=0) [RHS<=4]` | #1699, #1700, #1702, #1703, #1704, #1705, #1706, #1707, #1708, #1709, #1710, #1711, #1712, #1714, #1716, #1717, #1718, #1719, #1720, #1721, #1722, #1723 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=phone, soglia 4 | #1701 `phone <- (addr<=1, class<=10, name<=15, type<=5) [RHS<=4]` | #1725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1715 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1713, #1724, #1726 | condizione ridondante × 3 |
| RHS=phone, soglia 3 | #1727 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1748 `phone <- (class<=15, name<=2, type<=5) [RHS<=2]` | #1729, #1735, #1738, #1739, #1740, #1743, #1744, #1745, #1750, #1752, #1753 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 2 | #1749 `phone <- (addr<=0, name<=0) [RHS<=2]` | #1730, #1731, #1732, #1733, #1734, #1736, #1737, #1741, #1742, #1746, #1747, #1751, #1754, #1755, #1756, #1757, #1758, #1759, #1760, #1761, #1762 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=phone, soglia 1 | #1763 `phone <- (addr<=1, city<=4, class<=10, type<=5) [RHS<=1]` | #1766, #1767, #1777, #1778, #1779, #1780, #1782, #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1764, #1765, #1769, #1770, #1771, #1772, #1773, #1774, #1775, #1776, #1781, #1784, #1785 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1791 `type <- (addr<=1, city<=4, class<=1) [RHS<=14]` | #1792, #1793, #1806, #1807, #1808, #1809, #1810, #1811, #1824, #1825, #1826, #1827 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1812 `type <- (addr<=7, city<=4, name<=4) [RHS<=14]` | #1794, #1797, #1798, #1799, #1815, #1816, #1823, #1841, #1842 | condizione ridondante × 9 |
| RHS=type, soglia 14 | #1817 `type <- (addr<=7, city<=4, class<=14, name<=6) [RHS<=14]` | #1795 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1800 `type <- (addr<=15, city<=4, class<=3, name<=10, phone<=4) [RHS<=14]` | #1802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1803 `type <- (city<=4, class<=10, name<=3) [RHS<=14]` | #1804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1839 `type <- (city<=4, name<=2) [RHS<=14]` | #1805, #1829, #1831, #1832, #1833, #1837, #1838 | condizione ridondante × 7 |
| RHS=type, soglia 14 | #1819 `type <- (addr<=7, city<=4, class<=2, name<=10) [RHS<=14]` | #1820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1830 `type <- (city<=4, class<=15, name<=5, phone<=4) [RHS<=14]` | #1834, #1835, #1836 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=class, soglia 11 | #1853 `class <- (addr<=13, name<=12, phone<=2, type<=2) [RHS<=11]` | #1851 | condizione ridondante × 1 |
| RHS=class, soglia 6 | #1854 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1855 | condizione ridondante × 1 |
| RHS=class, soglia 4 | #1856 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #1857 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1858 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #1862 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1863, #1866, #1884 | condizione ridondante × 3 |
| RHS=class, soglia 1 | #1865 `class <- (name<=15, phone<=1, type<=2) [RHS<=1]` | #1875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1873 `class <- (city<=6, name<=10, phone<=1, type<=5) [RHS<=1]` | #1867, #1882 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1874 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1869, #1881, #1883 | condizione ridondante × 3 |
| RHS=class, soglia 1 | #1877 `class <- (addr<=11, name<=12, phone<=2, type<=2) [RHS<=1]` | #1879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1911 `class <- (name<=0, phone<=6) [RHS<=0]` | #1885, #1886, #1887, #1912, #1913, #1914, #1915, #1917, #1920, #1923, #1926, #1953 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1918 `class <- (addr<=9, name<=2) [RHS<=0]` | #1888, #1889, #1919 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=class, soglia 0 | #1890 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1893, #1894, #1895, #1899, #1902, #1921, #1934, #1935, #1936, #1937, #1938, #1939, #1942, #1943, #1944, #1945 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1891 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1897, #1910, #1924, #1925, #1931, #1954, #1955, #1956, #1957 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1892 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #1898, #1901, #1903, #1922, #1928, #1932, #1933, #1940, #1947, #1949, #1950 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1958 `class <- (addr<=15, city<=4, name<=2, type<=9) [RHS<=0]` | #1900 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1927 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1904, #1905, #1906, #1909, #1929, #1930, #1946, #1951, #1952, #1959, #1960 | condizione ridondante × 11 |
| RHS=class, soglia 0 | #1916 `class <- (addr<=14, city<=4, name<=2) [RHS<=0]` | #1907 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 820 | `phone <- (type<=15) [RHS<=12]` | 24570 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 19235 |

Copertura: Cov(A→B) = 67.35%, Cov(B→A) = 94.14%; il minimo è 67.35%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 882 regole riduce il termine quadratico di circa **4.9 volte** ((1961/882)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 17 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_155_2/soglia_15/rfd_potate_restaurant_155_2_soglia_15.csv`
