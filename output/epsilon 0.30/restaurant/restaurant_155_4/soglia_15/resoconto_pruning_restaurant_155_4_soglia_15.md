# Potatura semantica delle RFD — restaurant_155_4, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_155_4.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1204 |
| RFD rimosse | 757 |
| Riduzione | 38.6% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1204 |
| Cluster con più di una RFD | 397 |
| Cluster da una sola RFD | 807 |
| RFD con donor set vuoto (non fuse) | 154 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.65x |

## Lettura del risultato

La riduzione è 38.6% (757 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 397 cluster fusi la copertura reciproca minima è 0.7003, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=city, soglia RHS=12. Cluster di 3 regole; rappresentante scelta: #176 `city <- (addr<=13, class<=7, name<=6, type<=7) [RHS<=12]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 175 | `city <- (addr<=15, class<=6, name<=6, type<=7) [RHS<=12]` | 4 | 22 | 0.0909 | 0.0455 | sbilanciata (somma distanze 0.0909 contro 0.0455) |
| 176 | `city <- (addr<=13, class<=7, name<=6, type<=7) [RHS<=12]` | 4 | 22 | 0.0455 | 0.0000 | **rappresentante** |
| 287 | `city <- (addr<=13, class<=7, name<=6, phone<=8, type<=7) [RHS<=12]` | 5 | 22 | 0.0455 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #287 ha 5 attributi LHS contro 4 di #176, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=type, soglia RHS=14. Cluster di 15 regole; rappresentante scelta: #1805 `type <- (city<=4, class<=0, name<=11) [RHS<=14]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1805 | `type <- (city<=4, class<=0, name<=11) [RHS<=14]` | 3 | 4 | 1.2000 | 0.0000 | **rappresentante** |
| 1829 | `type <- (city<=4, name<=7, phone<=2) [RHS<=14]` | 3 | 5 | 2.8000 | 0.2000 | sbilanciata (somma distanze 2.8000 contro 1.2000) |

Tra le regole rimaste a parità di dimensionalità (3 attributi), #1805 ha la somma di distanze minima (1.2000). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #1829 (2.8000). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 15 | #6 `city <- (class<=3, phone<=8, type<=10) [RHS<=15]` | #21, #28 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 15 | #25 `city <- (class<=2, phone<=8) [RHS<=15]` | #27 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 14 | #43 `city <- (addr<=15, class<=15, type<=1) [RHS<=14]` | #32, #47 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 14 | #52 `city <- (class<=14, name<=7, phone<=7) [RHS<=14]` | #62 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #121 `city <- (addr<=9, phone<=6) [RHS<=13]` | #64, #147 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #122 `city <- (addr<=13, phone<=5) [RHS<=13]` | #65 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #97 `city <- (addr<=9, name<=8) [RHS<=13]` | #66 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #70 `city <- (addr<=15, class<=3, name<=15, type<=9) [RHS<=13]` | #130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #71 `city <- (addr<=15, class<=15, name<=15, type<=1) [RHS<=13]` | #72, #134 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 13 | #74 `city <- (addr<=15, class<=7, name<=13, type<=15) [RHS<=13]` | #77, #79 | sbilanciata × 2 |
| RHS=city, soglia 13 | #75 `city <- (addr<=13, class<=15, name<=13, type<=3) [RHS<=13]` | #76 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #149 `city <- (addr<=14, phone<=7, type<=1) [RHS<=13]` | #81 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #82 `city <- (addr<=14, name<=7, phone<=10, type<=5) [RHS<=13]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #152 `city <- (addr<=10, name<=15, type<=1) [RHS<=13]` | #84 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #91 `city <- (class<=11, name<=9, type<=3) [RHS<=13]` | #89, #90, #160 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=city, soglia 13 | #92 `city <- (class<=3, name<=9, type<=8) [RHS<=13]` | #95 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #120 `city <- (addr<=8, phone<=8) [RHS<=13]` | #99, #136 | sbilanciata × 2 |
| RHS=city, soglia 13 | #102 `city <- (addr<=15, class<=9, type<=3) [RHS<=13]` | #100, #103, #127, #128, #132 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=city, soglia 13 | #105 `city <- (addr<=10, class<=10) [RHS<=13]` | #104, #107, #137 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #112 `city <- (class<=14, name<=6, phone<=7) [RHS<=13]` | #156 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #113 `city <- (class<=14, name<=8, phone<=6) [RHS<=13]` | #157 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #114 `city <- (class<=12, name<=7, phone<=7) [RHS<=13]` | #158, #159, #161 | condizione ridondante × 3 |
| RHS=city, soglia 13 | #124 `city <- (class<=2, name<=8) [RHS<=13]` | #115 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #117 `city <- (class<=7, name<=8, phone<=7) [RHS<=13]` | #162 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #118 `city <- (class<=6, name<=9, phone<=7) [RHS<=13]` | #163, #164 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #139 `city <- (addr<=15, class<=14, phone<=6) [RHS<=13]` | #126 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #135 `city <- (addr<=9, type<=3) [RHS<=13]` | #150, #155 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #138 `city <- (addr<=12, class<=7, phone<=7) [RHS<=13]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #168 `city <- (addr<=14, name<=15, phone<=4) [RHS<=12]` | #252 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #212 `city <- (addr<=7, name<=5) [RHS<=12]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #171 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #170, #264 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #179 `city <- (addr<=15, class<=7, name<=9, type<=4) [RHS<=12]` | #173, #178, #293 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=city, soglia 12 | #174 `city <- (addr<=15, class<=7, name<=5, type<=10) [RHS<=12]` | #337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #176 `city <- (addr<=13, class<=7, name<=6, type<=7) [RHS<=12]` | #175, #287 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #299, #300 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #183 `city <- (addr<=15, class<=8, name<=10, type<=3) [RHS<=12]` | #298 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #186 `city <- (addr<=9, class<=2, name<=14, phone<=7) [RHS<=12]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #188 `city <- (addr<=15, class<=2, name<=15, phone<=6) [RHS<=12]` | #197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #220 `city <- (addr<=8, class<=1, name<=15) [RHS<=12]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #190 `city <- (addr<=15, class<=15, name<=6, phone<=7) [RHS<=12]` | #289, #290 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #191 `city <- (addr<=11, class<=15, name<=7, phone<=7) [RHS<=12]` | #193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #194 `city <- (addr<=15, class<=4, name<=10, phone<=6) [RHS<=12]` | #201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #198 `city <- (addr<=15, class<=2, name<=10, phone<=7) [RHS<=12]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #219 `city <- (addr<=9, class<=15, name<=7) [RHS<=12]` | #199, #204 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #310 `city <- (addr<=7, class<=6, phone<=7) [RHS<=12]` | #200 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #205 `city <- (addr<=13, class<=7, name<=8, phone<=7) [RHS<=12]` | #288 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #214 `city <- (addr<=6, name<=7) [RHS<=12]` | #329, #335 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #224 `city <- (addr<=7, class<=1) [RHS<=12]` | #306 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #225 `city <- (addr<=5, class<=15) [RHS<=12]` | #226, #307 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #230 `city <- (class<=13, name<=5, phone<=7) [RHS<=12]` | #338 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #233 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #323 `city <- (addr<=9, name<=9, type<=4) [RHS<=12]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #331 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #239, #256 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #241 `city <- (addr<=14, name<=9, phone<=5, type<=12) [RHS<=12]` | #246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #316 `city <- (addr<=9, phone<=6, type<=4) [RHS<=12]` | #242 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #251 `city <- (addr<=14, name<=14, phone<=5, type<=4) [RHS<=12]` | #243, #250, #253, #269 | sbilanciata × 4 |
| RHS=city, soglia 12 | #244 `city <- (addr<=11, name<=14, phone<=6, type<=3) [RHS<=12]` | #255, #268 | sbilanciata × 2 |
| RHS=city, soglia 12 | #257 `city <- (addr<=11, name<=9, phone<=10, type<=1) [RHS<=12]` | #261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #262 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #330 `city <- (addr<=6, name<=8, type<=8) [RHS<=12]` | #265 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #336 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #270 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #304 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #277 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #314 `city <- (addr<=8, class<=15, phone<=6) [RHS<=12]` | #279 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #312 `city <- (addr<=14, class<=12, phone<=5) [RHS<=12]` | #280 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #292 `city <- (addr<=15, class<=15, name<=7, phone<=7, type<=6) [RHS<=12]` | #297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #317 `city <- (addr<=14, phone<=5, type<=4) [RHS<=12]` | #320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #339 `city <- (addr<=11, class<=15, name<=10, type<=3) [RHS<=11]` | #340, #374, #461 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #347, #441 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #342 `city <- (addr<=15, class<=15, name<=6, type<=5) [RHS<=11]` | #462 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #343 `city <- (addr<=11, class<=15, name<=5, type<=9) [RHS<=11]` | #345, #426 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #346 `city <- (addr<=15, class<=7, name<=5, type<=9) [RHS<=11]` | #553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #348 `city <- (addr<=15, class<=7, name<=6, type<=6) [RHS<=11]` | #425, #442 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #349 `city <- (addr<=15, class<=3, name<=7, type<=7) [RHS<=11]` | #358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #473 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #350, #393, #478 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #353 `city <- (addr<=15, class<=6, name<=10, type<=4) [RHS<=11]` | #351, #443 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #373 `city <- (addr<=15, class<=9, name<=10, type<=1) [RHS<=11]` | #352, #354, #375 | sbilanciata × 3 |
| RHS=city, soglia 11 | #355 `city <- (addr<=14, class<=14, name<=10, type<=1) [RHS<=11]` | #404, #421, #437 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #359 `city <- (addr<=15, class<=6, name<=7, type<=5) [RHS<=11]` | #356, #451 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #477 `city <- (addr<=8, class<=1, type<=7) [RHS<=11]` | #360, #476 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #361 `city <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=11]` | #364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #362 `city <- (addr<=5, class<=15, name<=12, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #363 `city <- (addr<=6, class<=15, name<=11, type<=6) [RHS<=11]` | #452 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #365 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #368 `city <- (addr<=15, class<=6, name<=12, type<=2) [RHS<=11]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #372 `city <- (addr<=15, class<=15, name<=8, type<=1) [RHS<=11]` | #460 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #378 `city <- (name<=4, phone<=5, type<=7) [RHS<=11]` | #510, #529 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #401 `city <- (name<=2, type<=5) [RHS<=11]` | #385 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #390 `city <- (addr<=11, class<=15, phone<=6, type<=3) [RHS<=11]` | #394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #391 `city <- (addr<=8, class<=15, phone<=6, type<=9) [RHS<=11]` | #457 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #392 `city <- (addr<=12, class<=2, phone<=6, type<=6) [RHS<=11]` | #415 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #479 `city <- (addr<=5, class<=15, type<=9) [RHS<=11]` | #397, #480 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #406 `city <- (addr<=15, class<=10, name<=13, phone<=5, type<=6) [RHS<=11]` | #411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #410 `city <- (addr<=15, class<=15, name<=12, phone<=4, type<=9) [RHS<=11]` | #413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #557 `city <- (class<=5, name<=9, phone<=5, type<=9) [RHS<=11]` | #412, #448 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #432, #434 | sbilanciata × 2 |
| RHS=city, soglia 11 | #419 `city <- (addr<=14, class<=8, name<=8, phone<=6, type<=9) [RHS<=11]` | #417, #418 | sbilanciata × 2 |
| RHS=city, soglia 11 | #424 `city <- (addr<=12, class<=11, name<=6, phone<=9, type<=9) [RHS<=11]` | #423, #440 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #549 `city <- (class<=13, name<=5, phone<=7, type<=9) [RHS<=11]` | #431 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #435 `city <- (addr<=14, class<=7, name<=13, phone<=6, type<=4) [RHS<=11]` | #436, #449 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #445 `city <- (addr<=15, class<=6, name<=10, phone<=6, type<=6) [RHS<=11]` | #454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #446 `city <- (addr<=15, class<=3, name<=10, phone<=7, type<=5) [RHS<=11]` | #455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #456 `city <- (addr<=12, class<=15, name<=13, phone<=6, type<=4) [RHS<=11]` | #459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #465 `city <- (class<=13, name<=5, type<=5) [RHS<=11]` | #463, #547 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #464 `city <- (class<=15, name<=4, type<=9) [RHS<=11]` | #559 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #470 `city <- (class<=3, name<=6, type<=7) [RHS<=11]` | #471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #481 `city <- (addr<=8, phone<=5, type<=4) [RHS<=11]` | #539 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #485 `city <- (addr<=12, phone<=3, type<=9) [RHS<=11]` | #507 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #486 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #487, #540 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #494 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #495 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #512 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #505 `city <- (addr<=15, name<=7, phone<=4, type<=9) [RHS<=11]` | #508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #509 `city <- (addr<=13, name<=3, phone<=6, type<=9) [RHS<=11]` | #516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #511 `city <- (addr<=4, name<=7, phone<=9, type<=8) [RHS<=11]` | #521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #514 `city <- (addr<=12, name<=6, phone<=5, type<=5) [RHS<=11]` | #518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #519 `city <- (addr<=15, name<=13, phone<=4, type<=2) [RHS<=11]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #522 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #527 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #544 `city <- (class<=15, name<=6, phone<=6, type<=5) [RHS<=11]` | #545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #552 `city <- (class<=7, name<=6, phone<=8, type<=6) [RHS<=11]` | #548, #551, #554 | sbilanciata × 3 |
| RHS=city, soglia 10 | #564 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #562, #594 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 10 | #565 `city <- (addr<=7, class<=15, name<=10, type<=5) [RHS<=10]` | #577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #566 `city <- (addr<=9, class<=15, name<=9, type<=4) [RHS<=10]` | #597 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #567 `city <- (addr<=7, class<=15, name<=9, type<=6) [RHS<=10]` | #603 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #568 `city <- (addr<=8, class<=4, name<=10, type<=5) [RHS<=10]` | #602 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #569 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #608 `city <- (addr<=6, class<=13, type<=5) [RHS<=10]` | #570 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #571 `city <- (addr<=10, class<=15, name<=6, type<=6) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #572 `city <- (addr<=9, class<=15, name<=7, type<=6) [RHS<=10]` | #601 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #574 `city <- (addr<=6, class<=2, name<=12, type<=6) [RHS<=10]` | #575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #588 `city <- (addr<=7, class<=6, phone<=7, type<=5) [RHS<=10]` | #589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #596 `city <- (addr<=10, class<=15, name<=7, phone<=8, type<=5) [RHS<=10]` | #599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #623 `city <- (addr<=2, name<=12, type<=6) [RHS<=10]` | #638 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #632 `city <- (addr<=6, name<=12, phone<=6, type<=2) [RHS<=10]` | #650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #633 `city <- (addr<=13, name<=4, phone<=5, type<=6) [RHS<=10]` | #643, #651 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 9 | #662 `city <- (addr<=15, class<=1, name<=10, type<=1) [RHS<=9]` | #688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #672 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #663, #667 | condizione ridondante × 2 |
| RHS=city, soglia 9 | #675 `city <- (addr<=3, phone<=6, type<=3) [RHS<=9]` | #670 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #681 `city <- (addr<=6, name<=15, phone<=5, type<=4) [RHS<=9]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #682 `city <- (addr<=3, name<=13, phone<=6, type<=5) [RHS<=9]` | #684, #685 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #695 `city <- (addr<=14, class<=1, name<=6, type<=5) [RHS<=5]` | #711, #812 | sbilanciata × 2 |
| RHS=city, soglia 5 | #696 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #751, #754 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #698 `city <- (addr<=14, class<=1, name<=13, type<=1) [RHS<=5]` | #767, #814 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #699 `city <- (addr<=9, class<=15, name<=8, type<=4) [RHS<=5]` | #703, #752 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #792 `city <- (addr<=6, name<=4, type<=5) [RHS<=5]` | #701, #748, #750, #799, #801, #802, #808, #811 | condizione ridondante × 8 |
| RHS=city, soglia 5 | #702 `city <- (addr<=9, class<=14, name<=9, type<=1) [RHS<=5]` | #766 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #706 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #707, #719, #770 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #779 `city <- (addr<=10, class<=2, type<=2) [RHS<=5]` | #708, #717 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #709 `city <- (addr<=10, class<=2, name<=13, type<=2) [RHS<=5]` | #716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #775 `city <- (addr<=6, class<=14, type<=3) [RHS<=5]` | #713, #784 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #781 `city <- (addr<=7, class<=6, type<=4) [RHS<=5]` | #715 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #724 `city <- (name<=4, phone<=5, type<=4) [RHS<=5]` | #795 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #742 `city <- (addr<=10, class<=15, phone<=5, type<=4) [RHS<=5]` | #730, #732, #736 | sbilanciata × 3 |
| RHS=city, soglia 5 | #734 `city <- (addr<=10, class<=2, phone<=6, type<=5) [RHS<=5]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #738 `city <- (addr<=7, class<=14, phone<=6, type<=5) [RHS<=5]` | #757 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #739, #782 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #778 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #741 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #745 `city <- (addr<=9, class<=14, name<=11, phone<=6, type<=5) [RHS<=5]` | #756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #816 `city <- (class<=15, name<=6, phone<=5, type<=2) [RHS<=5]` | #749, #764, #765, #817 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 5 | #762 `city <- (addr<=15, class<=13, name<=12, phone<=5, type<=1) [RHS<=5]` | #759, #760 | sbilanciata × 2 |
| RHS=city, soglia 5 | #774 `city <- (addr<=3, class<=15, type<=5) [RHS<=5]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #776 `city <- (addr<=12, class<=0, type<=5) [RHS<=5]` | #785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #786 `city <- (addr<=3, name<=9, type<=4) [RHS<=5]` | #804 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #807 `city <- (addr<=7, name<=7, phone<=5, type<=5) [RHS<=5]` | #809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #842 `phone <- (name<=14, type<=1) [RHS<=11]` | #829 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #849 `phone <- (addr<=10, name<=8) [RHS<=11]` | #835 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #847 `phone <- (addr<=10, type<=4) [RHS<=11]` | #838 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #846 `phone <- (addr<=13, type<=1) [RHS<=11]` | #839 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #860 `phone <- (addr<=10, name<=13, type<=10) [RHS<=11]` | #867, #871 | condizione ridondante × 2 |
| RHS=phone, soglia 11 | #866 `phone <- (addr<=15, city<=8, name<=6, type<=6) [RHS<=11]` | #872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #873 `phone <- (city<=7, class<=15, name<=14, type<=3) [RHS<=10]` | #874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #881 `phone <- (addr<=14, class<=11, name<=13, type<=6) [RHS<=10]` | #878, #879 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #898 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #896, #905, #996 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #904 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #907 `phone <- (addr<=5, city<=7, name<=12) [RHS<=10]` | #1010 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #909 `phone <- (name<=1) [RHS<=10]` | #930 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #914 `phone <- (addr<=12, city<=4, type<=4) [RHS<=10]` | #916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #918 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #925 `phone <- (class<=9, name<=13, type<=4) [RHS<=10]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #939, #971 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #937, #972, #973 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 10 | #944 `phone <- (addr<=10, class<=10) [RHS<=10]` | #940 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #949 `phone <- (addr<=14, class<=12, name<=9) [RHS<=10]` | #950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #955 `phone <- (addr<=11, name<=5, type<=8) [RHS<=10]` | #983 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #958 `phone <- (addr<=14, name<=3, type<=6) [RHS<=10]` | #959, #965 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #985 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #988 `phone <- (addr<=9, city<=5, name<=15, type<=6) [RHS<=10]` | #990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #993 `phone <- (addr<=15, city<=5, name<=9, type<=4) [RHS<=10]` | #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #1007 `phone <- (addr<=13, city<=6, name<=8, type<=2) [RHS<=10]` | #1014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1124 `phone <- (addr<=13, class<=1, type<=8) [RHS<=9]` | #1018 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1022 `phone <- (addr<=15, city<=9, class<=3, type<=4) [RHS<=9]` | #1029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1132 `phone <- (addr<=13, class<=2, type<=4) [RHS<=9]` | #1023 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1025, #1135, #1137 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1026 `phone <- (addr<=9, city<=7, class<=12, type<=8) [RHS<=9]` | #1032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1036 `phone <- (addr<=7, city<=7, class<=15) [RHS<=9]` | #1027 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1134 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #1028 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1037 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #1030 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1125 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #1031 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1033 `phone <- (addr<=12, city<=4, class<=2) [RHS<=9]` | #1127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1040 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #1090 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1041 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #1046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1043, #1064, #1071, #1102 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1047 `phone <- (addr<=15, class<=3, name<=14, type<=4) [RHS<=9]` | #1052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1048 `phone <- (addr<=15, class<=2, name<=13, type<=6) [RHS<=9]` | #1093 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1049 `phone <- (addr<=9, class<=15, name<=14, type<=4) [RHS<=9]` | #1050, #1051 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1053 `phone <- (addr<=12, class<=2, name<=14, type<=8) [RHS<=9]` | #1098 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1057 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #1055, #1056, #1058, #1091 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1059 `phone <- (addr<=9, class<=7, name<=13, type<=8) [RHS<=9]` | #1060, #1061 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1063, #1069, #1105 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1066 `phone <- (addr<=7, class<=15, name<=12, type<=8) [RHS<=9]` | #1067, #1096 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1074 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #1076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1078 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1081 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1083 `phone <- (addr<=8, city<=9, name<=4) [RHS<=9]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1085 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1117 `phone <- (addr<=2, type<=9) [RHS<=9]` | #1086, #1089 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1141 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1092 `phone <- (addr<=9, city<=9, class<=9, name<=13, type<=8) [RHS<=9]` | #1095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1097 `phone <- (addr<=13, city<=8, class<=3, name<=10, type<=8) [RHS<=9]` | #1103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1099 `phone <- (addr<=12, city<=9, class<=3, name<=14, type<=8) [RHS<=9]` | #1100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1148 `phone <- (addr<=12, class<=2, name<=9) [RHS<=9]` | #1111, #1112 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1116 `phone <- (name<=1, type<=9) [RHS<=9]` | #1158 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1162 `phone <- (class<=5, name<=4) [RHS<=9]` | #1120 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1122 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1126 `phone <- (addr<=12, class<=3, type<=4) [RHS<=9]` | #1139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1130 `phone <- (addr<=9, class<=11, type<=4) [RHS<=9]` | #1128, #1129 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1146 `phone <- (addr<=15, class<=15, name<=4) [RHS<=9]` | #1149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1155 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #1183 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1156 `phone <- (addr<=8, name<=5, type<=5) [RHS<=9]` | #1169 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1159 `phone <- (addr<=12, name<=3, type<=4) [RHS<=9]` | #1160, #1165 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1166 `phone <- (addr<=13, city<=8, name<=4, type<=2) [RHS<=9]` | #1168, #1173, #1174 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 9 | #1167 `phone <- (addr<=9, city<=9, name<=5, type<=8) [RHS<=9]` | #1172, #1178 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #1170 `phone <- (addr<=12, city<=9, name<=4, type<=5) [RHS<=9]` | #1177, #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #1171 `phone <- (addr<=15, city<=4, name<=4, type<=10) [RHS<=9]` | #1179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1186 `phone <- (addr<=11, city<=4, class<=3, type<=6) [RHS<=8]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1362 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #1187, #1363 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1188 `phone <- (addr<=10, city<=12, class<=2, type<=5) [RHS<=8]` | #1190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1366 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #1189, #1194 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1368 `phone <- (addr<=12, class<=2, type<=3) [RHS<=8]` | #1191 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1371 `phone <- (addr<=7, class<=3, type<=5) [RHS<=8]` | #1195, #1364 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1198 `phone <- (addr<=7, city<=4, class<=12) [RHS<=8]` | #1197 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1202 `phone <- (addr<=10, class<=1, name<=14, type<=5) [RHS<=8]` | #1199, #1205, #1241 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1200 `phone <- (addr<=8, class<=2, name<=14, type<=7) [RHS<=8]` | #1280, #1296, #1297 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1201 `phone <- (addr<=12, class<=3, name<=14, type<=4) [RHS<=8]` | #1229, #1239 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1219 `phone <- (addr<=9, class<=4, name<=12, type<=5) [RHS<=8]` | #1204, #1244 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1209 `phone <- (addr<=9, class<=13, name<=14, type<=3) [RHS<=8]` | #1210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1211 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #1317 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | #1212, #1240, #1315 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1218 `phone <- (addr<=7, class<=6, name<=14, type<=9) [RHS<=8]` | #1213, #1238, #1319 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1214 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #1277, #1288, #1310, #1323 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1215 `phone <- (addr<=8, class<=1, name<=14, type<=8) [RHS<=8]` | #1307 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1234 `phone <- (addr<=9, class<=15, name<=7, type<=7) [RHS<=8]` | #1217, #1233, #1313, #1325 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1220 `phone <- (addr<=13, class<=2, name<=7, type<=10) [RHS<=8]` | #1231, #1248, #1286 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1222 `phone <- (addr<=13, class<=1, name<=9, type<=7) [RHS<=8]` | #1306 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1223 `phone <- (addr<=8, class<=15, name<=14, type<=3) [RHS<=8]` | #1245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1227 `phone <- (addr<=12, class<=2, name<=15, type<=4) [RHS<=8]` | #1328 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1232 `phone <- (addr<=9, class<=15, name<=6, type<=9) [RHS<=8]` | #1312 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1235 `phone <- (addr<=7, class<=8, name<=8, type<=9) [RHS<=8]` | #1314 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1387 `phone <- (addr<=7, class<=2, name<=14) [RHS<=8]` | #1243, #1276, #1324 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1252, #1253, #1254, #1265, #1266, #1272, #1374, #1410 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1256 `phone <- (city<=7, name<=2, type<=5) [RHS<=8]` | #1334, #1403 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1257 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #1421, #1424 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1258 `phone <- (city<=4, class<=2, name<=6) [RHS<=8]` | #1262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1259 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #1260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1373 `phone <- (city<=4, name<=3) [RHS<=8]` | #1261 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1356 `phone <- (addr<=2, name<=7) [RHS<=8]` | #1263 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1264 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #1268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1372 `phone <- (city<=6, name<=2) [RHS<=8]` | #1269 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1273 `phone <- (addr<=9, city<=4, class<=4, name<=15, type<=9) [RHS<=8]` | #1303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1275 `phone <- (addr<=11, city<=11, class<=3, name<=10, type<=7) [RHS<=8]` | #1309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1294 `phone <- (addr<=9, city<=11, class<=15, name<=13, type<=4) [RHS<=8]` | #1278, #1329, #1330 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #1279 `phone <- (addr<=7, city<=12, class<=8, name<=14, type<=6) [RHS<=8]` | #1318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1284 `phone <- (addr<=13, city<=9, class<=1, name<=14, type<=7) [RHS<=8]` | #1281, #1289 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1291 `phone <- (addr<=9, city<=9, class<=15, name<=12, type<=5) [RHS<=8]` | #1282, #1331, #1332 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #1283 `phone <- (addr<=13, city<=10, class<=1, name<=12, type<=7) [RHS<=8]` | #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1287 `phone <- (addr<=13, city<=8, class<=2, name<=7, type<=10) [RHS<=8]` | #1302, #1320 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1295 `phone <- (addr<=9, city<=9, class<=14, name<=13, type<=5) [RHS<=8]` | #1292, #1293, #1301, #1326 | sbilanciata × 4 |
| RHS=phone, soglia 8 | #1298 `phone <- (addr<=12, city<=8, class<=3, name<=13, type<=6) [RHS<=8]` | #1311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1299 `phone <- (addr<=15, city<=8, class<=2, name<=8, type<=6) [RHS<=8]` | #1327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1341 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #1304, #1305, #1337 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1316 `phone <- (addr<=8, city<=9, class<=8, name<=14, type<=8) [RHS<=8]` | #1321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1333 `phone <- (addr<=13, city<=6, class<=1, name<=11, type<=10) [RHS<=8]` | #1338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1335 `phone <- (addr<=12, city<=7, class<=2, name<=9, type<=10) [RHS<=8]` | #1336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1377 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #1339, #1348, #1354 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1382 `phone <- (addr<=14, class<=11, name<=4) [RHS<=8]` | #1343 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1346 `phone <- (addr<=9, city<=4, class<=4, name<=11) [RHS<=8]` | #1347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1385 `phone <- (addr<=5, class<=14, name<=12) [RHS<=8]` | #1349 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1376 `phone <- (addr<=14, class<=3, name<=5) [RHS<=8]` | #1351 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1352 `phone <- (addr<=7, city<=4, class<=15, name<=14) [RHS<=8]` | #1353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1355 `phone <- (addr<=1, type<=7) [RHS<=8]` | #1357 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1359 `phone <- (addr<=6, name<=3) [RHS<=8]` | #1404 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1375 `phone <- (addr<=4, class<=2) [RHS<=8]` | #1361 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1365 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #1369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1370 `phone <- (addr<=2, class<=15, type<=13) [RHS<=8]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1379 `phone <- (addr<=9, class<=15, name<=4) [RHS<=8]` | #1380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1386 `phone <- (addr<=5, class<=7, name<=14) [RHS<=8]` | #1388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1393 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #1398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1395 `phone <- (addr<=14, name<=1, type<=9) [RHS<=8]` | #1415 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1399 `phone <- (addr<=15, city<=7, name<=4, type<=2) [RHS<=8]` | #1402, #1407, #1411 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #1405 `phone <- (addr<=12, city<=7, name<=3, type<=10) [RHS<=8]` | #1408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1416 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #1417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1432 `phone <- (city<=7, class<=1, name<=8, type<=5) [RHS<=7]` | #1425, #1436, #1438 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1426 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #1427, #1433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1483 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #1428, #1434, #1453, #1454, #1469, #1470, #1495, #1496, #1497, #1498, #1499, #1500, #1502, #1522, #1523, #1529, #1536, #1538, #1539, #1540 | condizione ridondante × 20 |
| RHS=phone, soglia 7 | #1439 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #1440, #1526, #1546, #1552 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1443 `phone <- (addr<=6, class<=3, name<=14, type<=5) [RHS<=7]` | #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1444 `phone <- (addr<=10, class<=2, name<=14, type<=4) [RHS<=7]` | #1447, #1493, #1494, #1524, #1527, #1537 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1446 `phone <- (addr<=14, class<=2, name<=7, type<=5) [RHS<=7]` | #1448, #1449, #1450, #1472, #1482 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 7 | #1452 `phone <- (addr<=12, class<=1, name<=10, type<=4) [RHS<=7]` | #1492, #1501 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1460 `phone <- (addr<=7, class<=6, name<=13, type<=4) [RHS<=7]` | #1455, #1533, #1534 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1474 `phone <- (addr<=8, class<=4, name<=13, type<=3) [RHS<=7]` | #1456, #1532 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1467 `phone <- (addr<=7, class<=12, name<=13, type<=1) [RHS<=7]` | #1459, #1519, #1530 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1463 `phone <- (addr<=8, class<=15, name<=8, type<=2) [RHS<=7]` | #1464, #1510, #1520 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1465 `phone <- (addr<=8, class<=15, name<=9, type<=1) [RHS<=7]` | #1509 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1466 `phone <- (addr<=4, class<=15, name<=14, type<=4) [RHS<=7]` | #1468, #1516, #1521 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1473 `phone <- (addr<=8, class<=8, name<=13, type<=1) [RHS<=7]` | #1507 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1554 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1477, #1559, #1562, #1563, #1574, #1580, #1583 | condizione ridondante × 7 |
| RHS=phone, soglia 7 | #1571 `phone <- (addr<=2, class<=15, name<=8) [RHS<=7]` | #1481 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1564 `phone <- (city<=6, name<=1) [RHS<=7]` | #1484, #1566 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1487 `phone <- (city<=8, class<=5, name<=3) [RHS<=7]` | #1542 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1490 `phone <- (addr<=3, city<=4, name<=5) [RHS<=7]` | #1511, #1528, #1549, #1550 | condizione ridondante × 4 |
| RHS=phone, soglia 7 | #1503 `phone <- (addr<=7, city<=4, class<=3, name<=14, type<=6) [RHS<=7]` | #1512, #1513 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1517 `phone <- (addr<=9, city<=4, class<=12, name<=13, type<=1) [RHS<=7]` | #1506, #1531 | sbilanciata × 2 |
| RHS=phone, soglia 7 | #1541 `phone <- (addr<=15, city<=4, class<=1, name<=6) [RHS<=7]` | #1525 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1544 `phone <- (addr<=15, city<=4, class<=15, name<=4) [RHS<=7]` | #1548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1547 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #1551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1581 `phone <- (class<=0) [RHS<=7]` | #1556, #1567, #1568 | condizione ridondante × 3 |
| RHS=phone, soglia 7 | #1557 `phone <- (addr<=2, class<=15, type<=10) [RHS<=7]` | #1561, #1572 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1558 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #1560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1632 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1584, #1629, #1633, #1634 | condizione ridondante × 4 |
| RHS=phone, soglia 6 | #1587 `phone <- (addr<=14, class<=3, name<=5, type<=3) [RHS<=6]` | #1590, #1593, #1594 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 6 | #1630 `phone <- (addr<=2, class<=15, type<=2) [RHS<=6]` | #1589, #1597, #1598, #1599, #1619, #1623, #1624, #1625, #1636 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1595 `phone <- (addr<=6, class<=4, name<=10, type<=1) [RHS<=6]` | #1615 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1631 `phone <- (city<=4, name<=1) [RHS<=6]` | #1604, #1608, #1611, #1612, #1614, #1638 | condizione ridondante × 6 |
| RHS=phone, soglia 6 | #1605 `phone <- (addr<=13, city<=7, name<=2) [RHS<=6]` | #1606, #1637 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 6 | #1626 `phone <- (addr<=2, city<=4, class<=10, name<=7) [RHS<=6]` | #1607, #1613, #1627 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1684 `phone <- (addr<=1, class<=15, type<=6) [RHS<=5]` | #1639 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1695 `phone <- (addr<=0, city<=5, class<=11) [RHS<=5]` | #1642, #1665, #1683, #1686, #1687, #1691 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1647 `phone <- (addr<=10, class<=11, name<=3, type<=4) [RHS<=5]` | #1653, #1654, #1655, #1672, #1673, #1674, #1675, #1676, #1677, #1678, #1696, #1697 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=phone, soglia 5 | #1694 `phone <- (addr<=0, name<=9, type<=9) [RHS<=5]` | #1667 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1670 `phone <- (city<=4, class<=15, name<=2) [RHS<=5]` | #1671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1679 `phone <- (class<=15, name<=2, type<=10) [RHS<=5]` | #1690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1680 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1685 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1682 `phone <- (addr<=0, name<=6) [RHS<=5]` | #1688, #1689 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1724 `phone <- (addr<=0, city<=5, class<=5) [RHS<=4]` | #1699, #1702, #1703, #1704, #1713, #1717, #1719, #1726 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=phone, soglia 4 | #1723 `phone <- (addr<=1, class<=5, name<=11) [RHS<=4]` | #1700 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1701 `phone <- (addr<=1, class<=10, name<=15, type<=5) [RHS<=4]` | #1725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1710 `phone <- (addr<=13, name<=1) [RHS<=4]` | #1705, #1706, #1720, #1721 | condizione ridondante × 4 |
| RHS=phone, soglia 4 | #1714 `phone <- (city<=4, name<=0) [RHS<=4]` | #1707 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1716 `phone <- (addr<=15, class<=0) [RHS<=4]` | #1708, #1715 | sbilanciata × 2 |
| RHS=phone, soglia 4 | #1709 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1718 `phone <- (addr<=1, class<=11, name<=10) [RHS<=4]` | #1722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 3 | #1727 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1748 `phone <- (class<=15, name<=2, type<=5) [RHS<=2]` | #1729, #1735, #1740, #1743, #1744, #1745, #1758 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1746 `phone <- (class<=0, type<=9) [RHS<=2]` | #1730, #1731, #1732, #1733, #1751, #1754 | condizione ridondante × 6 |
| RHS=phone, soglia 2 | #1734 `phone <- (addr<=1, class<=12, name<=11, type<=9) [RHS<=2]` | #1737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1750 `phone <- (addr<=1, class<=10, type<=5) [RHS<=2]` | #1738, #1752, #1753 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1742 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1741, #1747, #1756, #1757, #1760, #1761, #1762 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 2 | #1755 `phone <- (addr<=3, name<=3, type<=9) [RHS<=2]` | #1759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1763 `phone <- (addr<=1, city<=4, class<=10, type<=5) [RHS<=1]` | #1766, #1767, #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1764 `phone <- (addr<=1, city<=4, class<=1, type<=8) [RHS<=1]` | #1765, #1770, #1771, #1772, #1773 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1778, #1780, #1782, #1783, #1785 | condizione ridondante × 5 |
| RHS=phone, soglia 1 | #1774 `phone <- (addr<=1, city<=4, class<=12, name<=11, type<=9) [RHS<=1]` | #1775, #1776 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=type, soglia 14 | #1791 `type <- (addr<=1, city<=4, class<=1) [RHS<=14]` | #1792, #1793, #1806, #1807, #1808, #1809, #1810, #1811 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=type, soglia 14 | #1805 `type <- (city<=4, class<=0, name<=11) [RHS<=14]` | #1794, #1797, #1798, #1799, #1802, #1821, #1829, #1831, #1832, #1833, #1835, #1836, #1837, #1838 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=type, soglia 14 | #1795 `type <- (addr<=7, city<=4, class<=15, name<=6, phone<=6) [RHS<=14]` | #1801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1819 `type <- (addr<=7, city<=4, class<=2, name<=10) [RHS<=14]` | #1796, #1822 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1818 `type <- (addr<=9, city<=4, class<=2, name<=9) [RHS<=14]` | #1800 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1803 `type <- (city<=4, class<=10, name<=3) [RHS<=14]` | #1834 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1804 `type <- (city<=4, class<=1, name<=4) [RHS<=14]` | #1823 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1815 `type <- (addr<=7, city<=4, class<=15, name<=5) [RHS<=14]` | #1817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1824 `type <- (addr<=2, city<=4, class<=3, name<=11) [RHS<=14]` | #1827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1825 `type <- (addr<=1, city<=4, class<=15, name<=9) [RHS<=14]` | #1826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1828 `type <- (city<=4, name<=6, phone<=3) [RHS<=14]` | #1841, #1842, #1843 | condizione ridondante × 3 |
| RHS=type, soglia 14 | #1839 `type <- (city<=4, name<=2) [RHS<=14]` | #1830 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1840 `type <- (addr<=11, city<=4, name<=4, phone<=5) [RHS<=14]` | #1844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 2 | #1861 `class <- (addr<=2, phone<=1, type<=8) [RHS<=2]` | #1860 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1863, #1866, #1884 | condizione ridondante × 3 |
| RHS=class, soglia 1 | #1880 `class <- (addr<=0, name<=12, phone<=4, type<=8) [RHS<=1]` | #1867, #1881, #1882, #1883 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=class, soglia 0 | #1911 `class <- (name<=0, phone<=6) [RHS<=0]` | #1885, #1886, #1887, #1889, #1912, #1913, #1914, #1915, #1917, #1926 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=class, soglia 0 | #1919 `class <- (addr<=3, name<=3) [RHS<=0]` | #1888 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1891 `class <- (name<=6, phone<=2, type<=8) [RHS<=0]` | #1897, #1906, #1909, #1924, #1925, #1927, #1930, #1931, #1946, #1960 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1892 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #1928, #1932, #1933, #1950 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1947 `class <- (addr<=2, name<=5, phone<=4, type<=8) [RHS<=0]` | #1900, #1951, #1954, #1957 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=class, soglia 0 | #1940 `class <- (addr<=2, name<=9, phone<=3, type<=8) [RHS<=0]` | #1901, #1910, #1948, #1949, #1955, #1956 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1920 `class <- (city<=10, name<=3, phone<=3, type<=10) [RHS<=0]` | #1904, #1905, #1923, #1929, #1952, #1953, #1959 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=class, soglia 0 | #1958 `class <- (addr<=15, city<=4, name<=2, type<=9) [RHS<=0]` | #1907 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1918 `class <- (addr<=9, name<=2) [RHS<=0]` | #1916 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 820 | `phone <- (type<=15) [RHS<=12]` | 29697 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 25447 |

Copertura: Cov(A→B) = 69.32%, Cov(B→A) = 89.90%; il minimo è 69.32%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1204 regole riduce il termine quadratico di circa **2.7 volte** ((1961/1204)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 154 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_155_4/soglia_15/rfd_potate_restaurant_155_4_soglia_15.csv`
