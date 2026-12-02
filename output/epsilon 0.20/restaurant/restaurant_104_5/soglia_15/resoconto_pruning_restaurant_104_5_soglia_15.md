# Potatura semantica delle RFD — restaurant_104_5, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_104_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1147 |
| RFD rimosse | 814 |
| Riduzione | 41.5% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1147 |
| Cluster con più di una RFD | 353 |
| Cluster da una sola RFD | 794 |
| RFD con donor set vuoto (non fuse) | 80 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.92x |

## Lettura del risultato

La riduzione è 41.5% (814 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 353 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 2 regole; rappresentante scelta: #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1065 | `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | 4 | 52 | 0.0000 | 0.0000 | **rappresentante** |
| 1104 | `phone <- (addr<=7, city<=11, class<=15, name<=10, type<=9) [RHS<=9]` | 5 | 49 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1104 ha 5 attributi LHS contro 4 di #1065, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=class, soglia RHS=0. Cluster di 19 regole; rappresentante scelta: #1927 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1891 | `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | 3 | 7 | 2.0000 | 0.1429 | sbilanciata (somma distanze 2.0000 contro 0.7143) |
| 1897 | `class <- (name<=7, phone<=1, type<=8) [RHS<=0]` | 3 | 7 | 2.0000 | 0.1429 | sbilanciata (somma distanze 2.0000 contro 0.7143) |
| 1927 | `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | 3 | 6 | 0.7143 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1927 ha la somma di distanze minima (0.7143). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1891 (2.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 15 | #21 `city <- (class<=3, name<=15, type<=10) [RHS<=15]` | #28 | condizione ridondante × 1 |
| RHS=city, soglia 14 | #47 `city <- (addr<=13, class<=15, type<=3) [RHS<=14]` | #32 | condizione ridondante × 1 |
| RHS=city, soglia 14 | #52 `city <- (class<=14, name<=7, phone<=7) [RHS<=14]` | #62 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #70, #109 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 13 | #72 `city <- (addr<=13, class<=15, name<=15, type<=3) [RHS<=13]` | #75, #134 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 13 | #74 `city <- (addr<=15, class<=7, name<=13, type<=15) [RHS<=13]` | #79 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #89 `city <- (class<=15, name<=8, type<=3) [RHS<=13]` | #90, #160 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 13 | #92 `city <- (class<=3, name<=9, type<=8) [RHS<=13]` | #95 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #99 `city <- (addr<=8, name<=15) [RHS<=13]` | #136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #102 `city <- (addr<=15, class<=9, type<=3) [RHS<=13]` | #132 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #112 `city <- (class<=14, name<=6, phone<=7) [RHS<=13]` | #156 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #113 `city <- (class<=14, name<=8, phone<=6) [RHS<=13]` | #157 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #114 `city <- (class<=12, name<=7, phone<=7) [RHS<=13]` | #159, #161 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #124 `city <- (class<=2, name<=8) [RHS<=13]` | #115 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #117 `city <- (class<=7, name<=8, phone<=7) [RHS<=13]` | #162 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #118 `city <- (class<=6, name<=9, phone<=7) [RHS<=13]` | #163, #164 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #125 `city <- (class<=3, name<=5) [RHS<=13]` | #119 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #139 `city <- (addr<=15, class<=14, phone<=6) [RHS<=13]` | #126 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #137 `city <- (addr<=10, class<=14, phone<=7) [RHS<=13]` | #131 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #150 `city <- (addr<=9, phone<=8, type<=4) [RHS<=13]` | #155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #168 `city <- (addr<=14, name<=15, phone<=4) [RHS<=12]` | #252 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #212 `city <- (addr<=7, name<=5) [RHS<=12]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #171 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #264 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #274 `city <- (phone<=2) [RHS<=12]` | #172, #275 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #211 `city <- (addr<=9, name<=4) [RHS<=12]` | #174, #327 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #175 `city <- (addr<=15, class<=6, name<=6, type<=7) [RHS<=12]` | #176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #179 `city <- (addr<=15, class<=7, name<=9, type<=4) [RHS<=12]` | #293 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #299 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #220 `city <- (addr<=8, class<=1, name<=15) [RHS<=12]` | #186, #187, #189, #222 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #188 `city <- (addr<=15, class<=2, name<=15, phone<=6) [RHS<=12]` | #197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #219 `city <- (addr<=9, class<=15, name<=7) [RHS<=12]` | #191 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #192 `city <- (addr<=13, class<=15, name<=10, phone<=6) [RHS<=12]` | #296 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #193 `city <- (addr<=13, class<=12, name<=7, phone<=7) [RHS<=12]` | #291 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #312 `city <- (addr<=14, class<=12, phone<=5) [RHS<=12]` | #196, #311 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 12 | #199 `city <- (addr<=8, class<=15, name<=8, phone<=8) [RHS<=12]` | #204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #205 `city <- (addr<=13, class<=7, name<=8, phone<=7) [RHS<=12]` | #288 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #206 `city <- (class<=15, name<=4) [RHS<=12]` | #208, #230, #337 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #214 `city <- (addr<=6, name<=7) [RHS<=12]` | #335 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #224 `city <- (addr<=7, class<=1) [RHS<=12]` | #304 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #225 `city <- (addr<=5, class<=15) [RHS<=12]` | #307 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #233 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #241 `city <- (addr<=14, name<=9, phone<=5, type<=12) [RHS<=12]` | #246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #317 `city <- (addr<=14, phone<=5, type<=4) [RHS<=12]` | #243, #250, #251 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #244 `city <- (addr<=11, name<=14, phone<=6, type<=3) [RHS<=12]` | #255, #268 | sbilanciata × 2 |
| RHS=city, soglia 12 | #320 `city <- (addr<=15, phone<=5, type<=3) [RHS<=12]` | #253, #269 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #331 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #256 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #257 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #258 `city <- (addr<=12, name<=8, phone<=10, type<=1) [RHS<=12]` | #260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #261 `city <- (addr<=11, name<=9, phone<=8, type<=3) [RHS<=12]` | #262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #330 `city <- (addr<=6, name<=8, type<=8) [RHS<=12]` | #265 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #306 `city <- (addr<=9, class<=1, phone<=7) [RHS<=12]` | #277 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #289 `city <- (addr<=15, class<=13, name<=7, phone<=7, type<=9) [RHS<=12]` | #290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #339 `city <- (addr<=11, class<=15, name<=10, type<=3) [RHS<=11]` | #340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #432, #441 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #493 `city <- (addr<=6, name<=4, type<=9) [RHS<=11]` | #343, #345, #346, #426, #431, #439, #497, #520 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #347 `city <- (addr<=10, class<=15, name<=6, type<=9) [RHS<=11]` | #423, #440 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #351 `city <- (addr<=14, class<=7, name<=10, type<=4) [RHS<=11]` | #353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #352 `city <- (addr<=15, class<=8, name<=10, type<=2) [RHS<=11]` | #373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #355 `city <- (addr<=14, class<=14, name<=10, type<=1) [RHS<=11]` | #437 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #356 `city <- (addr<=14, class<=8, name<=7, type<=5) [RHS<=11]` | #359, #451 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #360, #365, #367, #369, #395 | condizione ridondante × 5 |
| RHS=city, soglia 11 | #361 `city <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=11]` | #453 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #475 `city <- (addr<=6, class<=15, type<=6) [RHS<=11]` | #362, #363 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #364 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #368 `city <- (addr<=15, class<=6, name<=12, type<=2) [RHS<=11]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #372 `city <- (addr<=15, class<=15, name<=8, type<=1) [RHS<=11]` | #460 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #374 `city <- (addr<=12, class<=14, name<=10, type<=3) [RHS<=11]` | #461 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #376 `city <- (name<=3, phone<=5, type<=9) [RHS<=11]` | #382, #383, #410, #413, #468, #472, #491, #503, #509, #510, #516, #529 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=city, soglia 11 | #384 `city <- (name<=2, phone<=8, type<=8) [RHS<=11]` | #385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #388 `city <- (addr<=12, class<=15, phone<=5, type<=6) [RHS<=11]` | #458 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #389 `city <- (addr<=12, class<=4, phone<=5, type<=9) [RHS<=11]` | #448 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #390 `city <- (addr<=11, class<=15, phone<=6, type<=3) [RHS<=11]` | #394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #479 `city <- (addr<=5, class<=15, type<=9) [RHS<=11]` | #397 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #404 `city <- (addr<=15, class<=15, name<=10, phone<=8, type<=2) [RHS<=11]` | #421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #415 `city <- (addr<=11, class<=2, name<=15, phone<=6, type<=9) [RHS<=11]` | #416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #417 `city <- (addr<=13, class<=11, name<=8, phone<=6, type<=9) [RHS<=11]` | #418, #419, #430 | sbilanciata × 3 |
| RHS=city, soglia 11 | #425 `city <- (addr<=15, class<=6, name<=6, phone<=9, type<=7) [RHS<=11]` | #424, #442 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #435 `city <- (addr<=14, class<=7, name<=13, phone<=6, type<=4) [RHS<=11]` | #436, #456, #459 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 11 | #443 `city <- (addr<=15, class<=6, name<=9, phone<=7, type<=5) [RHS<=11]` | #444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #445 `city <- (addr<=15, class<=6, name<=10, phone<=6, type<=6) [RHS<=11]` | #454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #469 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #464, #549, #553, #559 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 11 | #465 `city <- (class<=13, name<=5, type<=5) [RHS<=11]` | #547 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #477 `city <- (addr<=8, class<=1, type<=7) [RHS<=11]` | #528 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #481 `city <- (addr<=8, phone<=5, type<=4) [RHS<=11]` | #539 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #482 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #484, #519, #538 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #483 `city <- (addr<=5, phone<=6, type<=4) [RHS<=11]` | #534 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #485 `city <- (addr<=12, phone<=3, type<=9) [RHS<=11]` | #507 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #486 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #540 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #489 `city <- (addr<=2, phone<=6, type<=8) [RHS<=11]` | #531 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #495 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #512 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #514 `city <- (addr<=12, name<=6, phone<=5, type<=5) [RHS<=11]` | #524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #515 `city <- (addr<=15, name<=10, phone<=4, type<=5) [RHS<=11]` | #527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #521 `city <- (addr<=4, name<=8, phone<=8, type<=8) [RHS<=11]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #522 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #543 `city <- (class<=15, name<=9, phone<=5, type<=8) [RHS<=11]` | #555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #548 `city <- (class<=11, name<=6, phone<=7, type<=6) [RHS<=11]` | #552, #554 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 10 | #604 `city <- (class<=1, name<=3, type<=6) [RHS<=10]` | #560, #561, #563, #569, #573, #574, #575, #576, #609, #626, #627, #647 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 10 | #562 `city <- (addr<=10, class<=8, name<=10, type<=4) [RHS<=10]` | #564, #594 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 10 | #566 `city <- (addr<=9, class<=15, name<=9, type<=4) [RHS<=10]` | #597 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #567 `city <- (addr<=7, class<=15, name<=9, type<=6) [RHS<=10]` | #599, #603 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #568 `city <- (addr<=8, class<=4, name<=10, type<=5) [RHS<=10]` | #602 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #570 `city <- (addr<=6, class<=15, name<=15, type<=5) [RHS<=10]` | #577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #571 `city <- (addr<=10, class<=15, name<=6, type<=6) [RHS<=10]` | #600, #644 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #572 `city <- (addr<=9, class<=15, name<=7, type<=6) [RHS<=10]` | #601 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #579 `city <- (name<=2, phone<=6, type<=6) [RHS<=10]` | #583, #587, #605, #606, #612, #621, #633, #634, #648, #651, #652 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=city, soglia 10 | #586 `city <- (addr<=10, class<=2, phone<=6, type<=6) [RHS<=10]` | #591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #616 `city <- (addr<=12, phone<=3, type<=6) [RHS<=10]` | #640 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #617 `city <- (addr<=2, phone<=5, type<=6) [RHS<=10]` | #638 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #624 `city <- (addr<=3, name<=10, type<=5) [RHS<=10]` | #642 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #661 `city <- (addr<=10, class<=15, name<=3, type<=5) [RHS<=9]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #669 `city <- (name<=12, phone<=3, type<=1) [RHS<=9]` | #683 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #673 `city <- (addr<=5, phone<=5, type<=4) [RHS<=9]` | #677, #686 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 9 | #681 `city <- (addr<=6, name<=15, phone<=5, type<=4) [RHS<=9]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #682 `city <- (addr<=3, name<=13, phone<=6, type<=5) [RHS<=9]` | #685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #789 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #695, #707, #710, #763, #792, #801 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #696 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #770 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #699 `city <- (addr<=9, class<=15, name<=8, type<=4) [RHS<=5]` | #752 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #702 `city <- (addr<=9, class<=14, name<=9, type<=1) [RHS<=5]` | #712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #705 `city <- (addr<=10, class<=4, name<=10, type<=4) [RHS<=5]` | #769 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #706 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #719, #720 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 5 | #708 `city <- (addr<=9, class<=3, name<=15, type<=4) [RHS<=5]` | #717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #781 `city <- (addr<=7, class<=6, type<=4) [RHS<=5]` | #714, #715, #784 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #724 `city <- (name<=4, phone<=5, type<=4) [RHS<=5]` | #811, #814, #816, #817, #818 | condizione ridondante × 5 |
| RHS=city, soglia 5 | #728 `city <- (name<=1, phone<=6, type<=6) [RHS<=5]` | #773, #790, #794 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #732 `city <- (addr<=12, class<=13, phone<=5, type<=4) [RHS<=5]` | #733, #736, #742, #758, #760, #762 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=city, soglia 5 | #738 `city <- (addr<=7, class<=14, phone<=6, type<=5) [RHS<=5]` | #757 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #739 `city <- (addr<=9, class<=4, phone<=7, type<=4) [RHS<=5]` | #755 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #740 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #744 `city <- (addr<=10, class<=14, name<=10, phone<=6, type<=5) [RHS<=5]` | #745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #751 `city <- (addr<=10, class<=15, name<=7, phone<=8, type<=5) [RHS<=5]` | #754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #778 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #798 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #800 `city <- (addr<=10, name<=7, phone<=5, type<=4) [RHS<=5]` | #807, #809 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #845 `phone <- (addr<=11, city<=7) [RHS<=11]` | #834 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #849 `phone <- (addr<=10, name<=8) [RHS<=11]` | #835 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #878 `phone <- (addr<=14, class<=12, name<=12, type<=6) [RHS<=10]` | #879, #881 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #889 `phone <- (addr<=10, city<=11, name<=5) [RHS<=10]` | #893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #890 `phone <- (addr<=7, city<=11, name<=8) [RHS<=10]` | #891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #896 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #898, #905 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #899 `phone <- (addr<=14, city<=4, name<=9) [RHS<=10]` | #998 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #930 `phone <- (addr<=12, name<=2) [RHS<=10]` | #900 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #902 `phone <- (addr<=9, city<=9, name<=6) [RHS<=10]` | #903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #915 `phone <- (addr<=8, city<=7, type<=6) [RHS<=10]` | #988, #990 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #916 `phone <- (addr<=11, city<=5, type<=4) [RHS<=10]` | #1012 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #917 `phone <- (addr<=14, city<=4, type<=3) [RHS<=10]` | #994 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #918 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #1011 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #925 `phone <- (class<=9, name<=13, type<=4) [RHS<=10]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #971 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #955 `phone <- (addr<=11, name<=5, type<=8) [RHS<=10]` | #983 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #958 `phone <- (addr<=14, name<=3, type<=6) [RHS<=10]` | #959, #981 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #972 `phone <- (addr<=13, city<=8, class<=12, type<=6) [RHS<=10]` | #973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #985 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #987 `phone <- (addr<=11, city<=7, name<=11, type<=4) [RHS<=10]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #997 `phone <- (addr<=14, city<=5, name<=7, type<=7) [RHS<=10]` | #1016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1017 `phone <- (addr<=15, city<=9, class<=2, type<=6) [RHS<=9]` | #1048, #1093 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1019 `phone <- (addr<=13, city<=9, class<=3, type<=6) [RHS<=9]` | #1101 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1132 `phone <- (addr<=13, class<=2, type<=4) [RHS<=9]` | #1020, #1023 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1047 `phone <- (addr<=15, class<=3, name<=14, type<=4) [RHS<=9]` | #1022, #1052 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1024 `phone <- (addr<=15, city<=10, class<=1, type<=6) [RHS<=9]` | #1054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1025, #1028, #1135 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1030 `phone <- (addr<=12, city<=4, class<=3, type<=15) [RHS<=9]` | #1109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1031 `phone <- (addr<=12, city<=7, class<=3, type<=8) [RHS<=9]` | #1099, #1100 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1133 `phone <- (addr<=7, class<=15, type<=6) [RHS<=9]` | #1032 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1035 `phone <- (addr<=6, city<=9, class<=15) [RHS<=9]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1039, #1115 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1041 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #1046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1090, #1097, #1102 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1043 `phone <- (addr<=14, class<=2, name<=9, type<=9) [RHS<=9]` | #1064, #1071 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1049, #1063, #1105 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1128 `phone <- (addr<=8, class<=13, type<=4) [RHS<=9]` | #1050 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1130 `phone <- (addr<=9, class<=11, type<=4) [RHS<=9]` | #1051, #1129 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1127 `phone <- (addr<=12, class<=2, type<=8) [RHS<=9]` | #1053 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1056 `phone <- (addr<=8, class<=9, name<=12, type<=8) [RHS<=9]` | #1055, #1057, #1091, #1092, #1095 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 9 | #1059 `phone <- (addr<=9, class<=7, name<=13, type<=8) [RHS<=9]` | #1058, #1060, #1061 | sbilanciata × 3 |
| RHS=phone, soglia 9 | #1137 `phone <- (addr<=9, class<=5, type<=8) [RHS<=9]` | #1062 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1066 `phone <- (addr<=7, class<=15, name<=12, type<=8) [RHS<=9]` | #1067, #1096 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1074 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #1076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1080 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #1182 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1141 `phone <- (city<=8, name<=1) [RHS<=9]` | #1081, #1082 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1119 `phone <- (addr<=6, name<=5) [RHS<=9]` | #1084, #1085, #1087 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1118 `phone <- (addr<=2, name<=11) [RHS<=9]` | #1086 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1117 `phone <- (addr<=2, type<=9) [RHS<=9]` | #1089 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1131 `phone <- (addr<=15, class<=3, type<=2) [RHS<=9]` | #1094 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1111 `phone <- (addr<=14, city<=9, class<=2, name<=9) [RHS<=9]` | #1107, #1112 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1145 `phone <- (addr<=13, class<=1, name<=11) [RHS<=9]` | #1113 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1152 `phone <- (addr<=6, class<=15, name<=12) [RHS<=9]` | #1114 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1147 `phone <- (addr<=14, class<=2, name<=8) [RHS<=9]` | #1148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1149 `phone <- (addr<=15, class<=3, name<=5) [RHS<=9]` | #1150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1155 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #1183 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1156 `phone <- (addr<=8, name<=5, type<=5) [RHS<=9]` | #1169 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1161 `phone <- (class<=15, name<=3) [RHS<=9]` | #1162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1164 `phone <- (addr<=14, city<=4, name<=4, type<=12) [RHS<=9]` | #1171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1165 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #1181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1178 `phone <- (addr<=9, city<=8, name<=5, type<=9) [RHS<=9]` | #1167, #1172 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1174 `phone <- (addr<=14, city<=8, name<=3, type<=6) [RHS<=9]` | #1177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1176 `phone <- (addr<=13, city<=7, name<=4, type<=9) [RHS<=9]` | #1179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1185 `phone <- (addr<=9, city<=4, class<=5, type<=5) [RHS<=8]` | #1301 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1362 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #1187 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1364 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #1188, #1190, #1195, #1196, #1199, #1204, #1328, #1371 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1256 `phone <- (city<=7, name<=2, type<=5) [RHS<=8]` | #1189, #1202, #1203, #1241 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1192 `phone <- (addr<=13, city<=4, class<=1, type<=8) [RHS<=8]` | #1290 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1193 `phone <- (addr<=10, city<=4, class<=3, type<=9) [RHS<=8]` | #1303 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1367 `phone <- (addr<=13, class<=1, type<=4) [RHS<=8]` | #1194, #1205, #1226 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1197 `phone <- (addr<=7, city<=4, class<=15, type<=10) [RHS<=8]` | #1300 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1198 `phone <- (addr<=7, city<=4, class<=12) [RHS<=8]` | #1352, #1353 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1200 `phone <- (addr<=8, class<=2, name<=14, type<=7) [RHS<=8]` | #1280, #1296, #1297 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1365 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #1201, #1227, #1229, #1239 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1206 `phone <- (addr<=11, class<=3, name<=10, type<=5) [RHS<=8]` | #1225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1208 `phone <- (addr<=7, class<=15, name<=14, type<=5) [RHS<=8]` | #1282, #1291, #1292, #1293, #1295, #1326, #1331, #1332 | condizione ridondante × 8 |
| RHS=phone, soglia 8 | #1210 `phone <- (addr<=9, class<=9, name<=14, type<=4) [RHS<=8]` | #1209, #1245, #1278, #1294, #1329 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 8 | #1211 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #1213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1212 `phone <- (addr<=6, class<=8, name<=14, type<=6) [RHS<=8]` | #1279, #1318 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1215 `phone <- (addr<=8, class<=1, name<=14, type<=8) [RHS<=8]` | #1281 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1216 `phone <- (addr<=14, class<=1, name<=9, type<=6) [RHS<=8]` | #1423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1217 `phone <- (addr<=9, class<=13, name<=7, type<=9) [RHS<=8]` | #1233, #1234, #1313, #1325 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | #1218, #1238, #1240, #1315, #1319 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1219 `phone <- (addr<=9, class<=4, name<=12, type<=5) [RHS<=8]` | #1244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1231 `phone <- (addr<=14, class<=2, name<=6, type<=10) [RHS<=8]` | #1220, #1248 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1221 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #1335 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1222 `phone <- (addr<=13, class<=1, name<=9, type<=7) [RHS<=8]` | #1306 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1223 `phone <- (addr<=8, class<=15, name<=14, type<=3) [RHS<=8]` | #1330 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1224 `phone <- (addr<=14, class<=2, name<=8, type<=6) [RHS<=8]` | #1299, #1327 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1369 `phone <- (addr<=12, class<=3, type<=2) [RHS<=8]` | #1230, #1368 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1232 `phone <- (addr<=9, class<=15, name<=6, type<=9) [RHS<=8]` | #1312 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1235 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #1314 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1242 `phone <- (addr<=13, class<=3, name<=7, type<=9) [RHS<=8]` | #1320 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1247 `phone <- (addr<=14, class<=3, name<=8, type<=4) [RHS<=8]` | #1334 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1373 `phone <- (city<=4, name<=3) [RHS<=8]` | #1251 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1252, #1265 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1374 `phone <- (city<=7, name<=1) [RHS<=8]` | #1253, #1264, #1266, #1268, #1269, #1272, #1405 | condizione ridondante × 7 |
| RHS=phone, soglia 8 | #1254 `phone <- (city<=9, name<=1, type<=9) [RHS<=8]` | #1395, #1410, #1415 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1261 `phone <- (city<=8, class<=15, name<=3) [RHS<=8]` | #1257, #1424 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1260 `phone <- (city<=7, class<=1, name<=5) [RHS<=8]` | #1259, #1342, #1351 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1359 `phone <- (addr<=6, name<=3) [RHS<=8]` | #1267 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1409 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1346 `phone <- (addr<=9, city<=4, class<=4, name<=11) [RHS<=8]` | #1273 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1309 `phone <- (addr<=12, city<=8, class<=3, name<=10, type<=7) [RHS<=8]` | #1275, #1277, #1304 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #1276 `phone <- (addr<=10, city<=11, class<=2, name<=11, type<=10) [RHS<=8]` | #1324, #1336 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1283 `phone <- (addr<=13, city<=10, class<=1, name<=12, type<=7) [RHS<=8]` | #1284, #1308 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1416 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #1286 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1339 `phone <- (addr<=15, city<=7, class<=2, name<=6) [RHS<=8]` | #1287, #1348, #1354 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1288 `phone <- (addr<=10, city<=8, class<=3, name<=14, type<=8) [RHS<=8]` | #1310, #1323 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1298 `phone <- (addr<=12, city<=8, class<=3, name<=13, type<=6) [RHS<=8]` | #1311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1316 `phone <- (addr<=8, city<=9, class<=8, name<=14, type<=8) [RHS<=8]` | #1321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1333 `phone <- (addr<=13, city<=6, class<=1, name<=11, type<=10) [RHS<=8]` | #1338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1343 `phone <- (addr<=15, city<=8, class<=15, name<=4) [RHS<=8]` | #1421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1385 `phone <- (addr<=5, class<=14, name<=12) [RHS<=8]` | #1349 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1389 `phone <- (addr<=6, class<=5, name<=14) [RHS<=8]` | #1350 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1357 `phone <- (addr<=1, name<=12) [RHS<=8]` | #1370 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1363 `phone <- (addr<=5, class<=2, type<=13) [RHS<=8]` | #1387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1376 `phone <- (addr<=14, class<=3, name<=5) [RHS<=8]` | #1377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1382 `phone <- (addr<=14, class<=11, name<=4) [RHS<=8]` | #1380, #1381 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1392 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #1394, #1397, #1401, #1412, #1413, #1414 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 8 | #1393 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #1398, #1404 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1403 `phone <- (addr<=10, city<=9, name<=4, type<=2) [RHS<=8]` | #1407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1417 `phone <- (city<=7, class<=1, name<=6, type<=8) [RHS<=8]` | #1419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1426 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #1427, #1433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1428 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #1429, #1435 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1488 `phone <- (city<=4, class<=4, name<=4) [RHS<=7]` | #1430 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1486 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #1431, #1525, #1541 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1437 `phone <- (city<=7, class<=3, name<=6, type<=4) [RHS<=7]` | #1432, #1436, #1438, #1495 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1439 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #1546, #1552 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1558 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #1442, #1445, #1457, #1461, #1462, #1475, #1476, #1576 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1560 `phone <- (addr<=5, class<=3, type<=4) [RHS<=7]` | #1443, #1455, #1480 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1444 `phone <- (addr<=10, class<=2, name<=14, type<=4) [RHS<=7]` | #1456, #1493 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1446 `phone <- (addr<=14, class<=2, name<=7, type<=5) [RHS<=7]` | #1450, #1497, #1498, #1499 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1483 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #1447, #1452, #1454, #1492, #1494, #1496, #1529 | condizione ridondante × 7 |
| RHS=phone, soglia 7 | #1448 `phone <- (addr<=12, class<=3, name<=6, type<=5) [RHS<=7]` | #1449, #1472 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1451 `phone <- (addr<=13, class<=1, name<=9, type<=4) [RHS<=7]` | #1469, #1539, #1540 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1453 `phone <- (addr<=13, class<=1, name<=10, type<=3) [RHS<=7]` | #1470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1458 `phone <- (addr<=4, class<=8, name<=14, type<=5) [RHS<=7]` | #1466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1459 `phone <- (addr<=6, class<=12, name<=13, type<=2) [RHS<=7]` | #1467, #1519, #1530, #1531 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1460 `phone <- (addr<=7, class<=6, name<=13, type<=4) [RHS<=7]` | #1473, #1533 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1474 `phone <- (addr<=8, class<=4, name<=13, type<=3) [RHS<=7]` | #1479, #1532, #1534 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1559 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #1477, #1562, #1563 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1567 `phone <- (addr<=2, class<=2) [RHS<=7]` | #1481, #1556, #1557, #1561, #1568 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1581 `phone <- (class<=0) [RHS<=7]` | #1484, #1485, #1487, #1542, #1543, #1564, #1566, #1578 | condizione ridondante × 8 |
| RHS=phone, soglia 7 | #1489 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #1549 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1500 `phone <- (addr<=13, city<=4, class<=1, name<=9, type<=5) [RHS<=7]` | #1522, #1523, #1538 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #1501 `phone <- (addr<=12, city<=4, class<=1, name<=10, type<=5) [RHS<=7]` | #1502, #1524 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1579 `phone <- (addr<=5, city<=4, class<=3, type<=6) [RHS<=7]` | #1503 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1504 `phone <- (addr<=9, city<=4, class<=8, name<=8, type<=5) [RHS<=7]` | #1510, #1515 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1506 `phone <- (addr<=9, city<=4, class<=9, name<=13, type<=2) [RHS<=7]` | #1517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1507 `phone <- (addr<=9, city<=4, class<=6, name<=13, type<=3) [RHS<=7]` | #1512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1514 `phone <- (addr<=9, city<=4, class<=14, name<=7, type<=4) [RHS<=7]` | #1520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1547 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #1528 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1544 `phone <- (addr<=15, city<=4, class<=15, name<=4) [RHS<=7]` | #1548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1554 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1574, #1575, #1577 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1555 `phone <- (addr<=5, name<=3) [RHS<=7]` | #1569, #1573 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1571 `phone <- (addr<=2, class<=15, name<=8) [RHS<=7]` | #1572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1628 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1584, #1629, #1632, #1633, #1634, #1635 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1585 `phone <- (addr<=2, city<=4, class<=1) [RHS<=6]` | #1607, #1626, #1627 | condizione ridondante × 3 |
| RHS=phone, soglia 6 | #1586 `phone <- (addr<=1, class<=15, name<=14, type<=6) [RHS<=6]` | #1591, #1592, #1596, #1600, #1602 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 6 | #1589 `phone <- (addr<=3, class<=4, name<=12, type<=2) [RHS<=6]` | #1599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1590 `phone <- (addr<=14, class<=3, name<=4, type<=4) [RHS<=6]` | #1594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1630 `phone <- (addr<=2, class<=15, type<=2) [RHS<=6]` | #1597, #1598, #1636 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1604 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #1614 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1605 `phone <- (addr<=13, city<=7, name<=2) [RHS<=6]` | #1606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1619 `phone <- (addr<=3, city<=4, class<=4, name<=12, type<=2) [RHS<=6]` | #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1680 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1639, #1648, #1649, #1650, #1658, #1659, #1660, #1666, #1684 | condizione ridondante × 9 |
| RHS=phone, soglia 5 | #1685 `phone <- (addr<=2, class<=10, type<=2) [RHS<=5]` | #1640, #1641, #1643, #1644, #1645, #1646, #1651, #1652, #1656, #1657, #1661, #1662, #1663, #1664, #1668, #1669, #1693 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1642, #1682, #1686, #1688, #1689, #1691, #1695 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1647 `phone <- (addr<=10, class<=11, name<=3, type<=4) [RHS<=5]` | #1653, #1672, #1674 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1654 `phone <- (addr<=12, class<=1, name<=5, type<=3) [RHS<=5]` | #1655, #1673, #1677, #1678, #1696, #1697 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=phone, soglia 5 | #1683 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1665, #1667, #1687, #1692, #1694 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1670 `phone <- (city<=4, class<=15, name<=2) [RHS<=5]` | #1671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1675 `phone <- (addr<=15, city<=4, class<=11, name<=3, type<=3) [RHS<=5]` | #1676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1679 `phone <- (class<=15, name<=2, type<=10) [RHS<=5]` | #1690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1698 `phone <- (city<=4, class<=0) [RHS<=4]` | #1707, #1714 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1715 `phone <- (addr<=0, class<=4) [RHS<=4]` | #1699, #1700, #1702, #1703, #1704, #1713, #1717, #1718, #1719, #1722, #1723, #1724, #1726 | condizione ridondante × 13 |
| RHS=phone, soglia 4 | #1708 `phone <- (class<=0, type<=10) [RHS<=4]` | #1705, #1706, #1710, #1712, #1716, #1720, #1721 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 4 | #1709 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 3 | #1727 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1729 `phone <- (city<=8, class<=4, name<=3, type<=1) [RHS<=2]` | #1740, #1743, #1745 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1751 `phone <- (addr<=1, class<=1, type<=8) [RHS<=2]` | #1730, #1731, #1732, #1733, #1734, #1736, #1737, #1754 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1748 `phone <- (class<=15, name<=2, type<=5) [RHS<=2]` | #1735, #1744 | condizione ridondante × 2 |
| RHS=phone, soglia 2 | #1750 `phone <- (addr<=1, class<=10, type<=5) [RHS<=2]` | #1738, #1739 | condizione ridondante × 2 |
| RHS=phone, soglia 2 | #1746 `phone <- (class<=0, type<=9) [RHS<=2]` | #1741, #1742, #1747, #1756, #1757, #1760, #1761, #1762 | condizione ridondante × 8 |
| RHS=phone, soglia 2 | #1752 `phone <- (addr<=0, class<=15, type<=2) [RHS<=2]` | #1753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1755 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #1759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1769 `phone <- (addr<=0, city<=4, name<=0) [RHS<=1]` | #1764, #1765, #1770, #1771, #1772, #1773, #1774, #1775, #1776 | condizione ridondante × 9 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1781, #1785 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1782 `phone <- (city<=4, class<=4, name<=3, type<=1) [RHS<=1]` | #1778, #1780, #1783 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1791 `type <- (addr<=1, city<=4, class<=1) [RHS<=14]` | #1792, #1793, #1806, #1807, #1808, #1809, #1810, #1811, #1824, #1827 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1812 `type <- (addr<=7, city<=4, name<=4) [RHS<=14]` | #1794, #1795, #1797, #1798, #1799, #1800, #1801, #1815, #1816, #1840 | condizione ridondante × 10 |
| RHS=type, soglia 14 | #1818 `type <- (addr<=9, city<=4, class<=2, name<=9) [RHS<=14]` | #1796, #1819 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1803 `type <- (city<=4, class<=10, name<=3) [RHS<=14]` | #1828, #1829, #1830, #1831, #1833, #1834, #1835, #1836, #1837 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1805 `type <- (city<=4, class<=0, name<=11) [RHS<=14]` | #1832, #1838 | condizione ridondante × 2 |
| RHS=type, soglia 14 | #1813 `type <- (addr<=4, city<=4, name<=6) [RHS<=14]` | #1841, #1842, #1843, #1844, #1845 | condizione ridondante × 5 |
| RHS=type, soglia 14 | #1814 `type <- (addr<=1, city<=4, name<=7) [RHS<=14]` | #1825, #1826 | condizione ridondante × 2 |
| RHS=class, soglia 11 | #1852 `class <- (addr<=3, name<=9, phone<=4, type<=4) [RHS<=11]` | #1851, #1853 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 6 | #1854 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1855 | condizione ridondante × 1 |
| RHS=class, soglia 4 | #1856 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #1857 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1858 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #1861, #1862 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1863, #1866, #1878, #1884 | condizione ridondante × 4 |
| RHS=class, soglia 1 | #1865 `class <- (name<=15, phone<=1, type<=2) [RHS<=1]` | #1875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 1 | #1874 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1867, #1880, #1881, #1882, #1883 | condizione ridondante × 5 |
| RHS=class, soglia 1 | #1873 `class <- (city<=6, name<=10, phone<=1, type<=5) [RHS<=1]` | #1868, #1869, #1876, #1877, #1879 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1911 `class <- (name<=0, phone<=6) [RHS<=0]` | #1885, #1886, #1887, #1888, #1889, #1912, #1913, #1914, #1915, #1917, #1918, #1919, #1926 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=class, soglia 0 | #1890 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1893, #1894, #1895, #1898, #1899, #1902, #1903, #1908, #1921, #1922, #1934, #1935, #1936, #1937, #1938, #1939, #1942, #1943, #1944, #1945 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=class, soglia 0 | #1927 `class <- (addr<=12, name<=2, type<=7) [RHS<=0]` | #1891, #1897, #1904, #1905, #1906, #1909, #1920, #1923, #1924, #1925, #1929, #1930, #1931, #1946, #1952, #1953, #1959, #1960 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=class, soglia 0 | #1892 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #1928, #1932, #1933, #1950 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1916 `class <- (addr<=14, city<=4, name<=2) [RHS<=0]` | #1900, #1907, #1958 | condizione ridondante × 3 |
| RHS=class, soglia 0 | #1940 `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]` | #1901, #1910, #1941, #1947, #1948, #1949, #1951, #1954, #1955, #1956, #1957 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 821 | `phone <- (city<=15) [RHS<=12]` | 20539 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 17696 |

Copertura: Cov(A→B) = 74.82%, Cov(B→A) = 99.93%; il minimo è 74.82%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1147 regole riduce il termine quadratico di circa **2.9 volte** ((1961/1147)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 80 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_104_5/soglia_15/rfd_potate_restaurant_104_5_soglia_15.csv`
