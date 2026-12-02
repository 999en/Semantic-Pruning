# Potatura semantica delle RFD — restaurant_155_1, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_155_1.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 932 |
| RFD rimosse | 1029 |
| Riduzione | 52.5% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 932 |
| Cluster con più di una RFD | 413 |
| Cluster da una sola RFD | 519 |
| RFD con donor set vuoto (non fuse) | 49 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.43x |

## Lettura del risultato

La riduzione è 52.5% (1029 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 413 cluster fusi la copertura reciproca minima è 0.7013, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=9. Cluster di 3 regole; rappresentante scelta: #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1055 | `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | 4 | 58 | 0.1818 | 0.0000 | **rappresentante** |
| 1091 | `phone <- (addr<=9, city<=11, class<=9, name<=11, type<=9) [RHS<=9]` | 5 | 55 | 0.1818 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1091 ha 5 attributi LHS contro 4 di #1055, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=city, soglia RHS=5. Cluster di 10 regole; rappresentante scelta: #795 `city <- (addr<=15, name<=4, phone<=5, type<=5) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 700 | `city <- (addr<=10, class<=15, name<=7, type<=2) [RHS<=5]` | 4 | 4 | 2.0000 | 0.2500 | sbilanciata (somma distanze 2.0000 contro 1.0000) |
| 795 | `city <- (addr<=15, name<=4, phone<=5, type<=5) [RHS<=5]` | 4 | 3 | 1.0000 | 0.0000 | **rappresentante** |
| 799 | `city <- (addr<=13, name<=4, phone<=5, type<=5) [RHS<=5]` | 4 | 3 | 1.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (4 attributi), #795 ha la somma di distanze minima (1.0000). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #700 (2.0000). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 15 | #6 `city <- (class<=3, phone<=8, type<=10) [RHS<=15]` | #21, #28 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 15 | #25 `city <- (class<=2, phone<=8) [RHS<=15]` | #27 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 14 | #43 `city <- (addr<=15, class<=15, type<=1) [RHS<=14]` | #32 | condizione ridondante × 1 |
| RHS=city, soglia 14 | #61 `city <- (class<=2, name<=9) [RHS<=14]` | #37 | condizione ridondante × 1 |
| RHS=city, soglia 14 | #41 `city <- (addr<=10, type<=1) [RHS<=14]` | #48 | condizione ridondante × 1 |
| RHS=city, soglia 14 | #52 `city <- (class<=14, name<=7, phone<=7) [RHS<=14]` | #62 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #122 `city <- (addr<=13, phone<=5) [RHS<=13]` | #65 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #97 `city <- (addr<=9, name<=8) [RHS<=13]` | #66 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #71 `city <- (addr<=15, class<=15, name<=15, type<=1) [RHS<=13]` | #134 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #103 `city <- (addr<=13, class<=10, type<=3) [RHS<=13]` | #72, #75, #127, #128 | condizione ridondante × 4 |
| RHS=city, soglia 13 | #74 `city <- (addr<=15, class<=7, name<=13, type<=15) [RHS<=13]` | #79 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #102 `city <- (addr<=15, class<=9, type<=3) [RHS<=13]` | #76, #100, #132 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 13 | #139 `city <- (addr<=15, class<=14, phone<=6) [RHS<=13]` | #78 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #146 `city <- (addr<=15, phone<=6, type<=3) [RHS<=13]` | #80 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #149 `city <- (addr<=14, phone<=7, type<=1) [RHS<=13]` | #81 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #82 `city <- (addr<=14, name<=7, phone<=10, type<=5) [RHS<=13]` | #83 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #152 `city <- (addr<=10, name<=15, type<=1) [RHS<=13]` | #84 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #90 `city <- (class<=15, name<=9, type<=1) [RHS<=13]` | #89, #91, #160 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=city, soglia 13 | #124 `city <- (class<=2, name<=8) [RHS<=13]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #120 `city <- (addr<=8, phone<=8) [RHS<=13]` | #99, #136 | sbilanciata × 2 |
| RHS=city, soglia 13 | #104 `city <- (addr<=9, class<=15) [RHS<=13]` | #105, #107, #137 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #108 `city <- (addr<=14, class<=3, name<=15) [RHS<=13]` | #109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #112 `city <- (class<=14, name<=6, phone<=7) [RHS<=13]` | #156 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #113 `city <- (class<=14, name<=8, phone<=6) [RHS<=13]` | #157 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #117 `city <- (class<=7, name<=8, phone<=7) [RHS<=13]` | #162 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #118 `city <- (class<=6, name<=9, phone<=7) [RHS<=13]` | #163, #164 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #121 `city <- (addr<=9, phone<=6) [RHS<=13]` | #147 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #135 `city <- (addr<=9, type<=3) [RHS<=13]` | #150, #155 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #138 `city <- (addr<=12, class<=7, phone<=7) [RHS<=13]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #158 `city <- (class<=14, name<=7, phone<=8, type<=7) [RHS<=13]` | #159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #168 `city <- (addr<=14, name<=15, phone<=4) [RHS<=12]` | #252 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #212 `city <- (addr<=7, name<=5) [RHS<=12]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #171 `city <- (addr<=7, name<=7, phone<=6) [RHS<=12]` | #264 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #176 `city <- (addr<=13, class<=7, name<=6, type<=7) [RHS<=12]` | #175, #287 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #183 `city <- (addr<=15, class<=8, name<=10, type<=3) [RHS<=12]` | #178, #300 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #179 `city <- (addr<=15, class<=7, name<=9, type<=4) [RHS<=12]` | #293 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #182, #299 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #184 `city <- (phone<=3, type<=10) [RHS<=12]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #205 `city <- (addr<=13, class<=7, name<=8, phone<=7) [RHS<=12]` | #185, #288 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #222 `city <- (addr<=8, class<=2, name<=10) [RHS<=12]` | #186, #187 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #305 `city <- (addr<=15, class<=2, phone<=6) [RHS<=12]` | #188, #194, #197 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #220 `city <- (addr<=8, class<=1, name<=15) [RHS<=12]` | #189 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #218 `city <- (addr<=12, class<=15, name<=6) [RHS<=12]` | #190 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #219 `city <- (addr<=9, class<=15, name<=7) [RHS<=12]` | #191 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #193 `city <- (addr<=13, class<=12, name<=7, phone<=7) [RHS<=12]` | #289, #290, #291 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #314 `city <- (addr<=8, class<=15, phone<=6) [RHS<=12]` | #195, #203, #279 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #312 `city <- (addr<=14, class<=12, phone<=5) [RHS<=12]` | #196, #280 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #199 `city <- (addr<=8, class<=15, name<=8, phone<=8) [RHS<=12]` | #204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #310 `city <- (addr<=7, class<=6, phone<=7) [RHS<=12]` | #200 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #207 `city <- (class<=2, name<=6) [RHS<=12]` | #208 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #209 `city <- (class<=15, name<=5, type<=5) [RHS<=12]` | #338 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #214 `city <- (addr<=6, name<=7) [RHS<=12]` | #335 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #224 `city <- (addr<=7, class<=1) [RHS<=12]` | #306 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #225 `city <- (addr<=5, class<=15) [RHS<=12]` | #226, #307 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 12 | #230 `city <- (class<=13, name<=5, phone<=7) [RHS<=12]` | #337 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #233 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #323 `city <- (addr<=9, name<=9, type<=4) [RHS<=12]` | #236 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #331 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #239, #256 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #241 `city <- (addr<=14, name<=9, phone<=5, type<=12) [RHS<=12]` | #246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #251 `city <- (addr<=14, name<=14, phone<=5, type<=4) [RHS<=12]` | #243, #250 | sbilanciata × 2 |
| RHS=city, soglia 12 | #268 `city <- (addr<=10, name<=15, phone<=6, type<=3) [RHS<=12]` | #244, #255 | sbilanciata × 2 |
| RHS=city, soglia 12 | #329 `city <- (addr<=8, name<=7, type<=9) [RHS<=12]` | #245 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #253 `city <- (addr<=15, name<=14, phone<=5, type<=3) [RHS<=12]` | #269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #257, #262 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #325 `city <- (addr<=10, name<=8, type<=4) [RHS<=12]` | #260 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #330 `city <- (addr<=6, name<=8, type<=8) [RHS<=12]` | #265 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #336 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #270 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #271 `city <- (addr<=9, phone<=4) [RHS<=12]` | #318 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #274 `city <- (phone<=2) [RHS<=12]` | #275 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #304 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #277 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #278 `city <- (addr<=15, class<=13, phone<=6, type<=4) [RHS<=12]` | #281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #292 `city <- (addr<=15, class<=15, name<=7, phone<=7, type<=6) [RHS<=12]` | #297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #315 `city <- (addr<=10, phone<=6, type<=3) [RHS<=12]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #317 `city <- (addr<=14, phone<=5, type<=4) [RHS<=12]` | #320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #339 `city <- (addr<=11, class<=15, name<=10, type<=3) [RHS<=11]` | #340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #432, #441 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #343 `city <- (addr<=11, class<=15, name<=5, type<=9) [RHS<=11]` | #345, #346, #426, #431 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=city, soglia 11 | #344 `city <- (addr<=12, class<=15, name<=6, type<=6) [RHS<=11]` | #462 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #347 `city <- (addr<=10, class<=15, name<=6, type<=9) [RHS<=11]` | #423, #424, #440 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #349 `city <- (addr<=15, class<=3, name<=7, type<=7) [RHS<=11]` | #357, #358 | sbilanciata × 2 |
| RHS=city, soglia 11 | #473 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #350, #393, #474 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #351 `city <- (addr<=14, class<=7, name<=10, type<=4) [RHS<=11]` | #353, #375 | sbilanciata × 2 |
| RHS=city, soglia 11 | #373 `city <- (addr<=15, class<=9, name<=10, type<=1) [RHS<=11]` | #352, #404 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #355 `city <- (addr<=14, class<=14, name<=10, type<=1) [RHS<=11]` | #374, #421, #437, #461 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 11 | #359 `city <- (addr<=15, class<=6, name<=7, type<=5) [RHS<=11]` | #356, #451 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #360 `city <- (addr<=8, class<=1, name<=15, type<=9) [RHS<=11]` | #365, #367, #369 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #361 `city <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=11]` | #453 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #366 `city <- (addr<=6, class<=10, name<=12, type<=9) [RHS<=11]` | #362, #364 | sbilanciata × 2 |
| RHS=city, soglia 11 | #368 `city <- (addr<=15, class<=6, name<=12, type<=2) [RHS<=11]` | #370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #372 `city <- (addr<=15, class<=15, name<=8, type<=1) [RHS<=11]` | #460 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #402 `city <- (name<=1, type<=9) [RHS<=11]` | #382, #383, #468, #546 | condizione ridondante × 4 |
| RHS=city, soglia 11 | #401 `city <- (name<=2, type<=5) [RHS<=11]` | #385 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #387 `city <- (addr<=12, class<=15, phone<=4, type<=9) [RHS<=11]` | #410, #413 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #388 `city <- (addr<=12, class<=15, phone<=5, type<=6) [RHS<=11]` | #458 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #389 `city <- (addr<=12, class<=4, phone<=5, type<=9) [RHS<=11]` | #412, #448 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #391 `city <- (addr<=8, class<=15, phone<=6, type<=9) [RHS<=11]` | #457 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #392 `city <- (addr<=12, class<=2, phone<=6, type<=6) [RHS<=11]` | #450 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #394 `city <- (addr<=12, class<=14, phone<=6, type<=3) [RHS<=11]` | #398, #438, #456, #459 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 11 | #396 `city <- (addr<=9, class<=6, phone<=7, type<=5) [RHS<=11]` | #447 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #479 `city <- (addr<=5, class<=15, type<=9) [RHS<=11]` | #397, #480 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #436 `city <- (addr<=15, class<=6, name<=13, phone<=6, type<=4) [RHS<=11]` | #405, #407, #435, #449 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #420 `city <- (addr<=13, class<=15, name<=13, phone<=5, type<=6) [RHS<=11]` | #406, #411 | sbilanciata × 2 |
| RHS=city, soglia 11 | #408 `city <- (addr<=15, class<=15, name<=10, phone<=5, type<=9) [RHS<=11]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #409 `city <- (addr<=9, class<=15, name<=11, phone<=6, type<=9) [RHS<=11]` | #427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #415 `city <- (addr<=11, class<=2, name<=15, phone<=6, type<=9) [RHS<=11]` | #416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #430 `city <- (addr<=12, class<=11, name<=8, phone<=6, type<=9) [RHS<=11]` | #417, #418, #419 | sbilanciata × 3 |
| RHS=city, soglia 11 | #425 `city <- (addr<=15, class<=6, name<=6, phone<=9, type<=7) [RHS<=11]` | #442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #429 `city <- (addr<=12, class<=15, name<=10, phone<=6, type<=6) [RHS<=11]` | #445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #493 `city <- (addr<=6, name<=4, type<=9) [RHS<=11]` | #439, #472, #520, #529 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=city, soglia 11 | #463 `city <- (class<=15, name<=5, type<=4) [RHS<=11]` | #465, #466, #547 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #464 `city <- (class<=15, name<=4, type<=9) [RHS<=11]` | #559 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #467 `city <- (class<=7, name<=6, type<=5) [RHS<=11]` | #552 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #469 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #482 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #483 `city <- (addr<=5, phone<=6, type<=4) [RHS<=11]` | #534 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #486 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #487, #540 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #488 `city <- (addr<=3, phone<=5, type<=9) [RHS<=11]` | #489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #497 `city <- (addr<=7, name<=3, type<=9) [RHS<=11]` | #491, #492, #503, #509, #516 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=city, soglia 11 | #494 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #495 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #512 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #496 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #528 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #506 `city <- (addr<=12, name<=8, phone<=4, type<=9) [RHS<=11]` | #505, #508 | sbilanciata × 2 |
| RHS=city, soglia 11 | #514 `city <- (addr<=12, name<=6, phone<=5, type<=5) [RHS<=11]` | #524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #519 `city <- (addr<=15, name<=13, phone<=4, type<=2) [RHS<=11]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #522 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #527 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #539 `city <- (addr<=8, name<=12, phone<=5, type<=4) [RHS<=11]` | #541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #543 `city <- (class<=15, name<=9, phone<=5, type<=8) [RHS<=11]` | #555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #544 `city <- (class<=15, name<=6, phone<=6, type<=5) [RHS<=11]` | #545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #549 `city <- (class<=13, name<=5, phone<=7, type<=9) [RHS<=11]` | #551, #553 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #621 `city <- (addr<=13, name<=2, type<=6) [RHS<=10]` | #560, #563, #625, #627, #629, #634, #640, #643, #647, #648, #651 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 10 | #607 `city <- (addr<=2, class<=15, type<=6) [RHS<=10]` | #561, #573, #576 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #564 `city <- (addr<=10, class<=9, name<=9, type<=4) [RHS<=10]` | #562, #594 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 10 | #565 `city <- (addr<=7, class<=15, name<=10, type<=5) [RHS<=10]` | #577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #566 `city <- (addr<=9, class<=15, name<=9, type<=4) [RHS<=10]` | #597 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #567 `city <- (addr<=7, class<=15, name<=9, type<=6) [RHS<=10]` | #603 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #569 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #568, #575, #578 | sbilanciata × 3 |
| RHS=city, soglia 10 | #608 `city <- (addr<=6, class<=13, type<=5) [RHS<=10]` | #570 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #571 `city <- (addr<=10, class<=15, name<=6, type<=6) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #572 `city <- (addr<=9, class<=15, name<=7, type<=6) [RHS<=10]` | #596, #601 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #609 `city <- (addr<=6, class<=2, type<=6) [RHS<=10]` | #574 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #592 `city <- (name<=1, type<=6) [RHS<=10]` | #579, #582, #583, #604, #605, #606, #653, #657 | condizione ridondante × 8 |
| RHS=city, soglia 10 | #586 `city <- (addr<=10, class<=2, phone<=6, type<=6) [RHS<=10]` | #591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #593 `city <- (addr<=1, type<=6) [RHS<=10]` | #612 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #610 `city <- (addr<=4, class<=15, type<=5) [RHS<=10]` | #611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #615 `city <- (addr<=5, phone<=6, type<=2) [RHS<=10]` | #650 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #624 `city <- (addr<=3, name<=10, type<=5) [RHS<=10]` | #642 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #626 `city <- (addr<=6, name<=4, type<=6) [RHS<=10]` | #644 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #636 `city <- (addr<=15, name<=7, phone<=4, type<=6) [RHS<=10]` | #641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #659 `city <- (addr<=3, class<=15, name<=12, type<=5) [RHS<=9]` | #670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #660 `city <- (addr<=9, class<=3, name<=12, type<=4) [RHS<=9]` | #665 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #678 `city <- (addr<=14, name<=1, type<=6) [RHS<=9]` | #661 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #662 `city <- (addr<=15, class<=1, name<=10, type<=1) [RHS<=9]` | #666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #663 `city <- (addr<=15, class<=1, name<=8, type<=4) [RHS<=9]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #664 `city <- (addr<=7, class<=6, name<=12, type<=4) [RHS<=9]` | #668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #669 `city <- (name<=12, phone<=3, type<=1) [RHS<=9]` | #672, #688 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 9 | #673 `city <- (addr<=5, phone<=5, type<=4) [RHS<=9]` | #681 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #674 `city <- (addr<=12, phone<=3, type<=5) [RHS<=9]` | #683 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #675 `city <- (addr<=3, phone<=6, type<=3) [RHS<=9]` | #682, #684, #685 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #776 `city <- (addr<=12, class<=0, type<=5) [RHS<=5]` | #695, #710, #761, #785, #787, #789, #790, #794, #801, #805 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=city, soglia 5 | #696 `city <- (addr<=10, class<=12, name<=7, type<=5) [RHS<=5]` | #751, #754 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #778 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #697, #706, #707, #711, #719, #720, #770 | condizione ridondante × 7 |
| RHS=city, soglia 5 | #780 `city <- (addr<=12, class<=1, type<=2) [RHS<=5]` | #698, #718, #735, #767 | condizione ridondante × 4 |
| RHS=city, soglia 5 | #699 `city <- (addr<=9, class<=15, name<=8, type<=4) [RHS<=5]` | #705, #752 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #795 `city <- (addr<=15, name<=4, phone<=5, type<=5) [RHS<=5]` | #700, #749, #750, #763, #764, #765, #768, #799, #808 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=city, soglia 5 | #774 `city <- (addr<=3, class<=15, type<=5) [RHS<=5]` | #701 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #702 `city <- (addr<=9, class<=14, name<=9, type<=1) [RHS<=5]` | #766 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #779 `city <- (addr<=10, class<=2, type<=2) [RHS<=5]` | #703, #709, #712 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #704, #708, #714, #716, #717, #739, #755, #782 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=city, soglia 5 | #784 `city <- (addr<=6, class<=13, type<=4) [RHS<=5]` | #713, #775 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #781 `city <- (addr<=7, class<=6, type<=4) [RHS<=5]` | #715 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #721 `city <- (name<=2, phone<=6, type<=5) [RHS<=5]` | #725, #726, #728, #729, #771, #772, #773, #812, #814, #815 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=city, soglia 5 | #722 `city <- (name<=3, phone<=5, type<=5) [RHS<=5]` | #724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #727 `city <- (name<=7, phone<=4, type<=3) [RHS<=5]` | #810 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #731 `city <- (addr<=12, class<=15, phone<=4, type<=5) [RHS<=5]` | #746 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #736 `city <- (addr<=12, class<=15, phone<=5, type<=2) [RHS<=5]` | #732, #742, #747, #758, #760, #762 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=city, soglia 5 | #733 `city <- (addr<=10, class<=4, phone<=5, type<=5) [RHS<=5]` | #748 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #734 `city <- (addr<=10, class<=2, phone<=6, type<=5) [RHS<=5]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #738 `city <- (addr<=7, class<=14, phone<=6, type<=5) [RHS<=5]` | #757 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #744 `city <- (addr<=10, class<=14, name<=10, phone<=6, type<=5) [RHS<=5]` | #745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #786 `city <- (addr<=3, name<=9, type<=4) [RHS<=5]` | #804 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #792 `city <- (addr<=6, name<=4, type<=5) [RHS<=5]` | #798, #803, #806 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #800 `city <- (addr<=10, name<=7, phone<=5, type<=4) [RHS<=5]` | #809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #816 `city <- (class<=15, name<=6, phone<=5, type<=2) [RHS<=5]` | #811, #817 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #813 `city <- (class<=15, name<=8, phone<=4, type<=5) [RHS<=5]` | #818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #842 `phone <- (name<=14, type<=1) [RHS<=11]` | #829 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #845 `phone <- (addr<=11, city<=7) [RHS<=11]` | #834 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #849 `phone <- (addr<=10, name<=8) [RHS<=11]` | #835, #848 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 11 | #847 `phone <- (addr<=10, type<=4) [RHS<=11]` | #838 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #846 `phone <- (addr<=13, type<=1) [RHS<=11]` | #839 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #855 `phone <- (addr<=15, name<=7, type<=4) [RHS<=11]` | #857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #860 `phone <- (addr<=10, name<=13, type<=10) [RHS<=11]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #866 `phone <- (addr<=15, city<=8, name<=6, type<=6) [RHS<=11]` | #872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #868 `phone <- (addr<=12, city<=13, name<=13, type<=5) [RHS<=11]` | #870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #873 `phone <- (city<=7, class<=15, name<=14, type<=3) [RHS<=10]` | #874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #881 `phone <- (addr<=14, class<=11, name<=13, type<=6) [RHS<=10]` | #878, #879, #972, #973 | sbilanciata × 4 |
| RHS=phone, soglia 10 | #934 `phone <- (addr<=14, class<=15, type<=5) [RHS<=10]` | #880 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #882 `phone <- (addr<=15, class<=8, name<=14, type<=7) [RHS<=10]` | #974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #889 `phone <- (addr<=10, city<=11, name<=5) [RHS<=10]` | #983 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #891 `phone <- (addr<=8, city<=9, name<=8) [RHS<=10]` | #890, #906 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #893 `phone <- (addr<=11, city<=9, name<=5) [RHS<=10]` | #901, #1004 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #905 `phone <- (addr<=8, city<=7, name<=11) [RHS<=10]` | #896, #898, #996 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #897 `phone <- (addr<=13, city<=5, name<=6) [RHS<=10]` | #999 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #899 `phone <- (addr<=14, city<=4, name<=9) [RHS<=10]` | #998 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #930 `phone <- (addr<=12, name<=2) [RHS<=10]` | #900, #957 | condizione ridondante × 2 |
| RHS=phone, soglia 10 | #902 `phone <- (addr<=9, city<=9, name<=6) [RHS<=10]` | #903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #904 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #907 `phone <- (addr<=5, city<=7, name<=12) [RHS<=10]` | #1010 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #931 `phone <- (addr<=11, name<=3) [RHS<=10]` | #908 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #912 `phone <- (class<=3, type<=4) [RHS<=10]` | #924 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #916 `phone <- (addr<=11, city<=5, type<=4) [RHS<=10]` | #914, #918, #920 | sbilanciata × 3 |
| RHS=phone, soglia 10 | #915 `phone <- (addr<=8, city<=7, type<=6) [RHS<=10]` | #988 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #925 `phone <- (class<=9, name<=13, type<=4) [RHS<=10]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #939, #971 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #937 `phone <- (addr<=14, class<=11, type<=6) [RHS<=10]` | #936, #938 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #944 `phone <- (addr<=10, class<=10) [RHS<=10]` | #940 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #950 `phone <- (addr<=15, class<=9, name<=9) [RHS<=10]` | #949, #951 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #954 `phone <- (addr<=9, name<=8, type<=2) [RHS<=10]` | #964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #958 `phone <- (addr<=14, name<=3, type<=6) [RHS<=10]` | #981 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #960 `phone <- (addr<=13, name<=4, type<=5) [RHS<=10]` | #961, #991 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #976 `phone <- (addr<=9, city<=9, name<=9, type<=4) [RHS<=10]` | #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #1007 `phone <- (addr<=13, city<=6, name<=8, type<=2) [RHS<=10]` | #977, #1014 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #978 `phone <- (addr<=13, city<=11, name<=5, type<=5) [RHS<=10]` | #980, #1003 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #982 `phone <- (addr<=12, city<=9, name<=11, type<=1) [RHS<=10]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #986 `phone <- (addr<=10, city<=6, name<=11, type<=5) [RHS<=10]` | #985, #987 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #992 `phone <- (addr<=15, city<=5, name<=10, type<=3) [RHS<=10]` | #1006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #994 `phone <- (addr<=14, city<=5, name<=15, type<=3) [RHS<=10]` | #1015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #995 `phone <- (addr<=12, city<=5, name<=8, type<=9) [RHS<=10]` | #1016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #997 `phone <- (addr<=14, city<=5, name<=7, type<=7) [RHS<=10]` | #1008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #1011 `phone <- (addr<=9, city<=7, name<=15, type<=4) [RHS<=10]` | #1012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1017 `phone <- (addr<=15, city<=9, class<=2, type<=6) [RHS<=9]` | #1098 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1124 `phone <- (addr<=13, class<=1, type<=8) [RHS<=9]` | #1018 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1019 `phone <- (addr<=13, city<=9, class<=3, type<=6) [RHS<=9]` | #1101 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1020 `phone <- (addr<=15, city<=10, class<=2, type<=5) [RHS<=9]` | #1094 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1128 `phone <- (addr<=8, class<=13, type<=4) [RHS<=9]` | #1021, #1049, #1050, #1051, #1130 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1052 `phone <- (addr<=15, class<=3, name<=15, type<=4) [RHS<=9]` | #1022, #1047 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1132 `phone <- (addr<=13, class<=2, type<=4) [RHS<=9]` | #1023 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1024 `phone <- (addr<=15, city<=10, class<=1, type<=6) [RHS<=9]` | #1054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1025, #1060, #1095 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1026 `phone <- (addr<=9, city<=7, class<=12, type<=8) [RHS<=9]` | #1032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1135 `phone <- (addr<=9, class<=7, type<=7) [RHS<=9]` | #1028, #1134 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1131 `phone <- (addr<=15, class<=3, type<=2) [RHS<=9]` | #1029 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1037 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #1030, #1033 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1125 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #1031, #1099, #1100 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1035 `phone <- (addr<=6, city<=9, class<=15) [RHS<=9]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1039 `phone <- (addr<=9, city<=2, class<=15) [RHS<=9]` | #1038, #1115 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1040 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #1090 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1041 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #1046, #1103 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1097, #1102 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1043 `phone <- (addr<=14, class<=2, name<=9, type<=9) [RHS<=9]` | #1064, #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #1123 `phone <- (class<=2, name<=11, type<=6) [RHS<=9]` | #1048, #1093 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1127 `phone <- (addr<=12, class<=2, type<=8) [RHS<=9]` | #1053 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1055 `phone <- (addr<=9, class<=9, name<=11, type<=9) [RHS<=9]` | #1091, #1092 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1057 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #1056, #1058, #1059, #1061, #1070 | sbilanciata × 5 |
| RHS=phone, soglia 9 | #1137 `phone <- (addr<=9, class<=5, type<=8) [RHS<=9]` | #1062 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1063, #1069, #1105 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1067 `phone <- (addr<=7, class<=12, name<=12, type<=9) [RHS<=9]` | #1066, #1096 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1074 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #1076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1079 `phone <- (city<=7, class<=2, name<=6) [RHS<=9]` | #1150, #1154 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 9 | #1080 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #1182 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1081 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #1082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1119 `phone <- (addr<=6, name<=5) [RHS<=9]` | #1084, #1167, #1172, #1178 | condizione ridondante × 4 |
| RHS=phone, soglia 9 | #1085 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1117 `phone <- (addr<=2, type<=9) [RHS<=9]` | #1086, #1089 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1106 `phone <- (addr<=15, city<=4, class<=2, name<=15) [RHS<=9]` | #1109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1148 `phone <- (addr<=12, class<=2, name<=9) [RHS<=9]` | #1107, #1111, #1112, #1147 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1153 `phone <- (addr<=11, class<=2, name<=11) [RHS<=9]` | #1108, #1110 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1145 `phone <- (addr<=13, class<=1, name<=11) [RHS<=9]` | #1113 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1116 `phone <- (name<=1, type<=9) [RHS<=9]` | #1158 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1120 `phone <- (class<=15, name<=4, type<=10) [RHS<=9]` | #1146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1122 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1126 `phone <- (addr<=12, class<=3, type<=4) [RHS<=9]` | #1129, #1139 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1162 `phone <- (class<=5, name<=4) [RHS<=9]` | #1141, #1149, #1161 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1155 `phone <- (addr<=7, name<=4, type<=8) [RHS<=9]` | #1183 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1159 `phone <- (addr<=12, name<=3, type<=4) [RHS<=9]` | #1160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1164 `phone <- (addr<=14, city<=4, name<=4, type<=12) [RHS<=9]` | #1171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1165 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #1169, #1170, #1181 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1173 `phone <- (addr<=12, city<=9, name<=3, type<=6) [RHS<=9]` | #1174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1176 `phone <- (addr<=13, city<=7, name<=4, type<=9) [RHS<=9]` | #1175, #1179, #1180 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #1184 `phone <- (addr<=8, city<=4, class<=5, type<=9) [RHS<=8]` | #1193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1365 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #1185, #1196 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1186 `phone <- (addr<=11, city<=4, class<=3, type<=6) [RHS<=8]` | #1298, #1311 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1362 `phone <- (addr<=5, class<=3, type<=12) [RHS<=8]` | #1187, #1361, #1388 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1364 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #1188, #1190, #1191, #1227, #1328, #1368 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1366 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #1189, #1194, #1367 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1192 `phone <- (addr<=13, city<=4, class<=1, type<=8) [RHS<=8]` | #1290 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1371 `phone <- (addr<=7, class<=3, type<=5) [RHS<=8]` | #1195 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1198 `phone <- (addr<=7, city<=4, class<=12) [RHS<=8]` | #1197 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1204 `phone <- (addr<=10, class<=3, name<=12, type<=5) [RHS<=8]` | #1199, #1219 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1201 `phone <- (addr<=12, class<=3, name<=14, type<=4) [RHS<=8]` | #1229, #1239, #1244 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 8 | #1202 `phone <- (addr<=10, class<=1, name<=14, type<=5) [RHS<=8]` | #1205, #1241 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1206 `phone <- (addr<=11, class<=3, name<=10, type<=5) [RHS<=8]` | #1225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1207 `phone <- (addr<=9, class<=15, name<=10, type<=4) [RHS<=8]` | #1282, #1291, #1329, #1331, #1332 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #1223 `phone <- (addr<=8, class<=15, name<=14, type<=3) [RHS<=8]` | #1209, #1245 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1211 `phone <- (addr<=7, class<=8, name<=11, type<=7) [RHS<=8]` | #1213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1212 `phone <- (addr<=6, class<=8, name<=14, type<=6) [RHS<=8]` | #1279 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1214 `phone <- (addr<=8, class<=4, name<=12, type<=8) [RHS<=8]` | #1317, #1318, #1319 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1215 `phone <- (addr<=8, class<=1, name<=14, type<=8) [RHS<=8]` | #1307, #1308 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1222 `phone <- (addr<=13, class<=1, name<=9, type<=7) [RHS<=8]` | #1216, #1286, #1306 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1217 `phone <- (addr<=9, class<=13, name<=7, type<=9) [RHS<=8]` | #1234, #1313, #1325 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1218 `phone <- (addr<=7, class<=6, name<=14, type<=9) [RHS<=8]` | #1238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1220 `phone <- (addr<=13, class<=2, name<=7, type<=10) [RHS<=8]` | #1231, #1248, #1287, #1333, #1338 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=phone, soglia 8 | #1243 `phone <- (addr<=8, class<=2, name<=11, type<=10) [RHS<=8]` | #1221, #1276, #1324, #1335 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1224 `phone <- (addr<=14, class<=2, name<=8, type<=6) [RHS<=8]` | #1299, #1327 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1256 `phone <- (city<=7, name<=2, type<=5) [RHS<=8]` | #1226 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1254 `phone <- (city<=9, name<=1, type<=9) [RHS<=8]` | #1228, #1391, #1395, #1410, #1415 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1369 `phone <- (addr<=12, class<=3, type<=2) [RHS<=8]` | #1230 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1232 `phone <- (addr<=9, class<=15, name<=6, type<=9) [RHS<=8]` | #1312 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | #1240, #1315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1242 `phone <- (addr<=13, class<=3, name<=7, type<=9) [RHS<=8]` | #1246, #1320 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1247 `phone <- (addr<=14, class<=3, name<=8, type<=4) [RHS<=8]` | #1334 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1373 `phone <- (city<=4, name<=3) [RHS<=8]` | #1251 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1252, #1253, #1265, #1266, #1269, #1272, #1359, #1360 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=phone, soglia 8 | #1374 `phone <- (city<=7, name<=1) [RHS<=8]` | #1257, #1356, #1372, #1381 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=phone, soglia 8 | #1377 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #1259, #1339, #1342, #1348, #1354 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1376 `phone <- (addr<=14, class<=3, name<=5) [RHS<=8]` | #1260, #1261, #1351, #1424 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1264 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #1267, #1268, #1400, #1405, #1408 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1409 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1273 `phone <- (addr<=9, city<=4, class<=4, name<=15, type<=9) [RHS<=8]` | #1303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1309 `phone <- (addr<=12, city<=8, class<=3, name<=10, type<=7) [RHS<=8]` | #1275, #1304 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1288 `phone <- (addr<=10, city<=8, class<=3, name<=14, type<=8) [RHS<=8]` | #1277, #1310, #1323 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1294 `phone <- (addr<=9, city<=11, class<=15, name<=13, type<=4) [RHS<=8]` | #1278, #1292, #1293, #1295, #1301, #1326, #1330 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1280 `phone <- (addr<=10, city<=12, class<=2, name<=14, type<=8) [RHS<=8]` | #1296, #1297, #1337 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1281 `phone <- (addr<=11, city<=12, class<=1, name<=14, type<=7) [RHS<=8]` | #1283, #1284, #1285, #1289 | sbilanciata × 4 |
| RHS=phone, soglia 8 | #1340 `phone <- (addr<=13, city<=4, class<=3, name<=8) [RHS<=8]` | #1302 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1316 `phone <- (addr<=8, city<=9, class<=8, name<=14, type<=8) [RHS<=8]` | #1321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1347 `phone <- (addr<=11, city<=4, class<=3, name<=11) [RHS<=8]` | #1322 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1341 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #1336 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1343 `phone <- (addr<=15, city<=8, class<=15, name<=4) [RHS<=8]` | #1421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1389 `phone <- (addr<=6, class<=5, name<=14) [RHS<=8]` | #1350 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1352 `phone <- (addr<=7, city<=4, class<=15, name<=14) [RHS<=8]` | #1353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1370 `phone <- (addr<=2, class<=15, type<=13) [RHS<=8]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1380 `phone <- (addr<=10, class<=12, name<=4) [RHS<=8]` | #1379, #1382 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1392 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #1397, #1399, #1401, #1403, #1412, #1413, #1414 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1393 `phone <- (addr<=8, name<=3, type<=7) [RHS<=8]` | #1398, #1404 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1406 `phone <- (addr<=11, city<=11, name<=3, type<=2) [RHS<=8]` | #1402, #1407, #1411 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1416 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #1417, #1419 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1420 `phone <- (city<=7, class<=2, name<=6, type<=6) [RHS<=8]` | #1423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1426 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #1427, #1428, #1429, #1433, #1434, #1435, #1437 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=phone, soglia 7 | #1486 `phone <- (city<=4, class<=1, name<=5) [RHS<=7]` | #1431 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1432 `phone <- (city<=7, class<=1, name<=8, type<=5) [RHS<=7]` | #1436, #1438 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1439 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #1546, #1552 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1565 `phone <- (city<=4, name<=2) [RHS<=7]` | #1440, #1488, #1489, #1490, #1491, #1550 | condizione ridondante × 6 |
| RHS=phone, soglia 7 | #1443 `phone <- (addr<=6, class<=3, name<=14, type<=5) [RHS<=7]` | #1479, #1480 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1444 `phone <- (addr<=10, class<=2, name<=14, type<=4) [RHS<=7]` | #1493, #1537 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1445 `phone <- (addr<=8, class<=1, name<=14, type<=5) [RHS<=7]` | #1447, #1494, #1524 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1446 `phone <- (addr<=14, class<=2, name<=7, type<=5) [RHS<=7]` | #1499, #1536 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1483 `phone <- (city<=8, name<=1, type<=5) [RHS<=7]` | #1448, #1451, #1452, #1453, #1457, #1461, #1469, #1470, #1472, #1475, #1482, #1495, #1500, #1501, #1508, #1522, #1523, #1529, #1538, #1539, #1540, #1574, #1575, #1583 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1449 `phone <- (addr<=11, class<=3, name<=7, type<=5) [RHS<=7]` | #1450, #1454, #1463, #1478, #1496, #1497, #1498, #1502, #1504, #1510, #1515 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 7 | #1455 `phone <- (addr<=7, class<=3, name<=14, type<=4) [RHS<=7]` | #1460, #1503, #1512, #1513, #1533, #1534 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1456 `phone <- (addr<=10, class<=3, name<=14, type<=3) [RHS<=7]` | #1473, #1474, #1506, #1507, #1517, #1531, #1532 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1466 `phone <- (addr<=4, class<=15, name<=14, type<=4) [RHS<=7]` | #1458, #1468, #1516 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1467 `phone <- (addr<=7, class<=12, name<=13, type<=1) [RHS<=7]` | #1459, #1519, #1530 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1464 `phone <- (addr<=8, class<=14, name<=6, type<=5) [RHS<=7]` | #1476, #1520 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1465 `phone <- (addr<=8, class<=15, name<=9, type<=1) [RHS<=7]` | #1509, #1518 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1553 `phone <- (addr<=0, type<=7) [RHS<=7]` | #1471 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1559 `phone <- (addr<=4, class<=4, type<=4) [RHS<=7]` | #1477, #1563 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1578 `phone <- (class<=15, name<=2) [RHS<=7]` | #1481, #1484, #1555, #1564, #1566, #1569, #1570, #1571, #1573 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=phone, soglia 7 | #1485 `phone <- (city<=7, class<=15, name<=3) [RHS<=7]` | #1487, #1542, #1543 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1580 `phone <- (addr<=4, city<=4, class<=4, type<=6) [RHS<=7]` | #1526 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1547 `phone <- (addr<=7, city<=4, class<=5, name<=6) [RHS<=7]` | #1541, #1549 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1544 `phone <- (addr<=15, city<=4, class<=15, name<=4) [RHS<=7]` | #1548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1561 `phone <- (addr<=2, class<=14, type<=13) [RHS<=7]` | #1557, #1572 | sbilanciata × 2 |
| RHS=phone, soglia 7 | #1560 `phone <- (addr<=5, class<=3, type<=4) [RHS<=7]` | #1579 | condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1581 `phone <- (class<=0) [RHS<=7]` | #1567, #1568 | condizione ridondante × 2 |
| RHS=phone, soglia 6 | #1628 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1584, #1605, #1606, #1629, #1632, #1633, #1634, #1635 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=phone, soglia 6 | #1631 `phone <- (city<=4, name<=1) [RHS<=6]` | #1585, #1613, #1626, #1627 | condizione ridondante × 4 |
| RHS=phone, soglia 6 | #1637 `phone <- (addr<=13, name<=2, type<=7) [RHS<=6]` | #1586 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1604 `phone <- (city<=6, name<=1, type<=5) [RHS<=6]` | #1587, #1588, #1589, #1590, #1591, #1592, #1593, #1594, #1595, #1596, #1597, #1598, #1599, #1600, #1601, #1602, #1603, #1608, #1609, #1610, #1611, #1612, #1614, #1615, #1616, #1617, #1618, #1619, #1620, #1621, #1622, #1623, #1624, #1625, #1636, #1638 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1683 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1639, #1665, #1684, #1686, #1687, #1695 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1693 `phone <- (addr<=2, name<=5, type<=2) [RHS<=5]` | #1640, #1641, #1643, #1644, #1645, #1646, #1647, #1648, #1649, #1650, #1651, #1652, #1653, #1654, #1655, #1656, #1657, #1658, #1659, #1660, #1661, #1662, #1663, #1664, #1666, #1668, #1669, #1672, #1673, #1674, #1675, #1676, #1677, #1678, #1696, #1697 | condizione ridondante × 36 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1642, #1667, #1679, #1682, #1688, #1689, #1690, #1691, #1692, #1694 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=phone, soglia 5 | #1670 `phone <- (city<=4, class<=15, name<=2) [RHS<=5]` | #1671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 5 | #1680 `phone <- (addr<=0, type<=4) [RHS<=5]` | #1685 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1710 `phone <- (addr<=13, name<=1) [RHS<=4]` | #1699, #1700, #1702, #1703, #1704, #1705, #1706, #1709, #1711, #1712, #1713, #1715, #1717, #1718, #1719, #1720, #1721, #1722, #1723, #1724, #1726 | condizione ridondante × 18; sbilanciata × 3 |
| RHS=phone, soglia 4 | #1714 `phone <- (city<=4, name<=0) [RHS<=4]` | #1707 | condizione ridondante × 1 |
| RHS=phone, soglia 4 | #1708 `phone <- (class<=0, type<=10) [RHS<=4]` | #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 3 | #1727 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1748 `phone <- (class<=15, name<=2, type<=5) [RHS<=2]` | #1729, #1735, #1738, #1739, #1740, #1743, #1744, #1745 | condizione ridondante × 8 |
| RHS=phone, soglia 2 | #1749 `phone <- (addr<=0, name<=0) [RHS<=2]` | #1730, #1731, #1732, #1733, #1734, #1736, #1737, #1741, #1742, #1747, #1751, #1755, #1756, #1757, #1759, #1760, #1761, #1762 | condizione ridondante × 18 |
| RHS=phone, soglia 2 | #1746 `phone <- (class<=0, type<=9) [RHS<=2]` | #1754 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1750 `phone <- (addr<=1, class<=10, type<=5) [RHS<=2]` | #1752, #1753 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 1 | #1763 `phone <- (addr<=1, city<=4, class<=10, type<=5) [RHS<=1]` | #1766, #1767 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 1 | #1781 `phone <- (city<=4, class<=0, type<=9) [RHS<=1]` | #1764, #1765 | condizione ridondante × 2 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1769, #1770, #1771, #1773, #1774, #1775, #1776, #1784, #1785 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 1 | #1782 `phone <- (city<=4, class<=4, name<=3, type<=1) [RHS<=1]` | #1777, #1778, #1779, #1780, #1783 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1839 `type <- (city<=4, name<=2) [RHS<=14]` | #1791, #1792, #1793, #1803, #1804, #1806, #1807, #1808, #1809, #1810, #1811, #1814, #1823, #1824, #1825, #1826, #1827, #1834, #1840 | condizione ridondante × 19 |
| RHS=type, soglia 14 | #1842 `type <- (addr<=10, city<=4, name<=5, phone<=4) [RHS<=14]` | #1794, #1830, #1843, #1844, #1845 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=type, soglia 14 | #1817 `type <- (addr<=7, city<=4, class<=14, name<=6) [RHS<=14]` | #1795 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1819 `type <- (addr<=7, city<=4, class<=2, name<=10) [RHS<=14]` | #1796, #1818, #1820 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=type, soglia 14 | #1805 `type <- (city<=4, class<=0, name<=11) [RHS<=14]` | #1797, #1828, #1829, #1832, #1841 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=type, soglia 14 | #1837 `type <- (city<=4, class<=4, name<=10, phone<=3) [RHS<=14]` | #1798, #1799, #1831, #1833, #1838 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1800 `type <- (addr<=15, city<=4, class<=3, name<=10, phone<=4) [RHS<=14]` | #1802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1813 `type <- (addr<=4, city<=4, name<=6) [RHS<=14]` | #1815, #1816 | condizione ridondante × 2 |
| RHS=type, soglia 14 | #1835 `type <- (city<=4, class<=3, name<=7, phone<=4) [RHS<=14]` | #1836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 2 | #1861 `class <- (addr<=2, phone<=1, type<=8) [RHS<=2]` | #1862 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1863 `class <- (addr<=15, name<=2, phone<=5) [RHS<=1]` | #1884 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1866 | condizione ridondante × 1 |
| RHS=class, soglia 1 | #1874 `class <- (addr<=2, phone<=1, type<=6) [RHS<=1]` | #1867, #1878, #1880, #1881, #1882, #1883 | condizione ridondante × 6 |
| RHS=class, soglia 0 | #1917 `class <- (addr<=13, name<=1) [RHS<=0]` | #1885, #1886, #1887, #1888, #1889, #1915, #1918, #1919, #1953 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1911 `class <- (name<=0, phone<=6) [RHS<=0]` | #1891, #1912, #1913, #1914, #1920, #1923, #1924, #1926 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=class, soglia 0 | #1892 `class <- (name<=3, phone<=3, type<=6) [RHS<=0]` | #1901, #1904, #1905, #1906, #1909, #1910, #1927, #1928, #1929, #1930, #1931, #1932, #1933, #1940, #1941, #1946, #1947, #1948, #1949, #1950, #1951, #1952, #1954, #1955, #1956, #1957, #1959, #1960 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=class, soglia 0 | #1897 `class <- (name<=7, phone<=1, type<=8) [RHS<=0]` | #1925 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1958 `class <- (addr<=15, city<=4, name<=2, type<=9) [RHS<=0]` | #1900 | condizione ridondante × 1 |
| RHS=class, soglia 0 | #1916 `class <- (addr<=14, city<=4, name<=2) [RHS<=0]` | #1907 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 821 | `phone <- (city<=15) [RHS<=12]` | 30907 |
| 823 | `phone <- (name<=15) [RHS<=12]` | 21191 |

Copertura: Cov(A→B) = 65.37%, Cov(B→A) = 99.92%; il minimo è 65.37%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 932 regole riduce il termine quadratico di circa **4.4 volte** ((1961/932)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 49 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_155_1/soglia_15/rfd_potate_restaurant_155_1_soglia_15.csv`
