# Potatura semantica delle RFD — restaurant_155_5, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_restaurant.csv`
- Dataset: `restaurant_155_5.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1961 |
| RFD dopo il pruning | 1052 |
| RFD rimosse | 909 |
| Riduzione | 46.4% |
| Gruppi (RHS, soglia RHS) | 37 |
| Cluster totali | 1052 |
| Cluster con più di una RFD | 405 |
| Cluster da una sola RFD | 647 |
| RFD con donor set vuoto (non fuse) | 125 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.47x |

## Lettura del risultato

La riduzione è 46.4% (909 regole su 1961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 405 cluster fusi la copertura reciproca minima è 0.7008, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=phone, soglia RHS=8. Cluster di 3 regole; rappresentante scelta: #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1236 | `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | 4 | 15 | 0.2000 | 0.0000 | **rappresentante** |
| 1240 | `phone <- (addr<=6, class<=8, name<=12, type<=9) [RHS<=8]` | 4 | 14 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |
| 1315 | `phone <- (addr<=6, city<=11, class<=7, name<=14, type<=9) [RHS<=8]` | 5 | 15 | 0.2000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1315 ha 5 attributi LHS contro 4 di #1236, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=phone, soglia RHS=8. Cluster di 14 regole; rappresentante scelta: #1358 `phone <- (addr<=14, name<=0) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1356 | `phone <- (addr<=2, name<=7) [RHS<=8]` | 2 | 7 | 3.3929 | 0.2857 | sbilanciata (somma distanze 3.3929 contro 0.4524) |
| 1358 | `phone <- (addr<=14, name<=0) [RHS<=8]` | 2 | 5 | 0.4524 | 0.0000 | **rappresentante** |
| 1359 | `phone <- (addr<=6, name<=3) [RHS<=8]` | 2 | 5 | 0.4524 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1358 ha la somma di distanze minima (0.4524). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #1356 (3.3929). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=city, soglia 15 | #21 `city <- (class<=3, name<=15, type<=10) [RHS<=15]` | #6, #28 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 15 | #25 `city <- (class<=2, phone<=8) [RHS<=15]` | #27 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 14 | #43 `city <- (addr<=15, class<=15, type<=1) [RHS<=14]` | #32, #47 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 14 | #61 `city <- (class<=2, name<=9) [RHS<=14]` | #37 | condizione ridondante × 1 |
| RHS=city, soglia 14 | #41 `city <- (addr<=10, type<=1) [RHS<=14]` | #48 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #121 `city <- (addr<=9, phone<=6) [RHS<=13]` | #64, #147 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #122 `city <- (addr<=13, phone<=5) [RHS<=13]` | #65 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #97 `city <- (addr<=9, name<=8) [RHS<=13]` | #66 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #71 `city <- (addr<=15, class<=15, name<=15, type<=1) [RHS<=13]` | #72, #134 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 13 | #77 `city <- (addr<=15, class<=7, name<=15, phone<=7) [RHS<=13]` | #74, #79 | sbilanciata × 2 |
| RHS=city, soglia 13 | #78 `city <- (addr<=15, class<=15, name<=15, phone<=6) [RHS<=13]` | #126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #146 `city <- (addr<=15, phone<=6, type<=3) [RHS<=13]` | #80 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #149 `city <- (addr<=14, phone<=7, type<=1) [RHS<=13]` | #81 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #154 `city <- (addr<=15, name<=7, type<=1) [RHS<=13]` | #83 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #152 `city <- (addr<=10, name<=15, type<=1) [RHS<=13]` | #84 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #89 `city <- (class<=15, name<=8, type<=3) [RHS<=13]` | #93 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #91 `city <- (class<=11, name<=9, type<=3) [RHS<=13]` | #160 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #124 `city <- (class<=2, name<=8) [RHS<=13]` | #95 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #120 `city <- (addr<=8, phone<=8) [RHS<=13]` | #99, #136 | sbilanciata × 2 |
| RHS=city, soglia 13 | #100 `city <- (addr<=15, class<=10, type<=1) [RHS<=13]` | #102, #103, #132 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=city, soglia 13 | #105 `city <- (addr<=10, class<=10) [RHS<=13]` | #137 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #106 `city <- (addr<=13, class<=2) [RHS<=13]` | #141 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #109 `city <- (addr<=15, class<=3, name<=14) [RHS<=13]` | #108, #111 | sbilanciata × 2 |
| RHS=city, soglia 13 | #112 `city <- (class<=14, name<=6, phone<=7) [RHS<=13]` | #156 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #113 `city <- (class<=14, name<=8, phone<=6) [RHS<=13]` | #157 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #114 `city <- (class<=12, name<=7, phone<=7) [RHS<=13]` | #161 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #117 `city <- (class<=7, name<=8, phone<=7) [RHS<=13]` | #162 | condizione ridondante × 1 |
| RHS=city, soglia 13 | #118 `city <- (class<=6, name<=9, phone<=7) [RHS<=13]` | #163, #164 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #135 `city <- (addr<=9, type<=3) [RHS<=13]` | #150, #155 | condizione ridondante × 2 |
| RHS=city, soglia 13 | #138 `city <- (addr<=12, class<=7, phone<=7) [RHS<=13]` | #140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 13 | #158 `city <- (class<=14, name<=7, phone<=8, type<=7) [RHS<=13]` | #159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #168 `city <- (addr<=14, name<=15, phone<=4) [RHS<=12]` | #252 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #212 `city <- (addr<=7, name<=5) [RHS<=12]` | #169 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #175 `city <- (addr<=15, class<=6, name<=6, type<=7) [RHS<=12]` | #176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #178 `city <- (addr<=15, class<=7, name<=10, type<=4) [RHS<=12]` | #183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #179 `city <- (addr<=15, class<=7, name<=9, type<=4) [RHS<=12]` | #293 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #180 `city <- (addr<=12, class<=15, name<=7, type<=5) [RHS<=12]` | #182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #181 `city <- (addr<=14, class<=15, name<=10, type<=1) [RHS<=12]` | #298, #299 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #184 `city <- (phone<=3, type<=10) [RHS<=12]` | #284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #186 `city <- (addr<=9, class<=2, name<=14, phone<=7) [RHS<=12]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #305 `city <- (addr<=15, class<=2, phone<=6) [RHS<=12]` | #188, #197 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #218 `city <- (addr<=12, class<=15, name<=6) [RHS<=12]` | #190 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #191 `city <- (addr<=11, class<=15, name<=7, phone<=7) [RHS<=12]` | #204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #192 `city <- (addr<=13, class<=15, name<=10, phone<=6) [RHS<=12]` | #296 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #193 `city <- (addr<=13, class<=12, name<=7, phone<=7) [RHS<=12]` | #289, #290, #291 | condizione ridondante × 3 |
| RHS=city, soglia 12 | #194 `city <- (addr<=15, class<=4, name<=10, phone<=6) [RHS<=12]` | #201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #195 `city <- (addr<=9, class<=15, name<=14, phone<=6) [RHS<=12]` | #203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #198 `city <- (addr<=15, class<=2, name<=10, phone<=7) [RHS<=12]` | #202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #219 `city <- (addr<=9, class<=15, name<=7) [RHS<=12]` | #199 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #205 `city <- (addr<=13, class<=7, name<=8, phone<=7) [RHS<=12]` | #288 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #208 `city <- (class<=3, name<=5, type<=10) [RHS<=12]` | #337 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #209 `city <- (class<=15, name<=5, type<=5) [RHS<=12]` | #338 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #225 `city <- (addr<=5, class<=15) [RHS<=12]` | #307 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #227 `city <- (class<=11, name<=6, phone<=7) [RHS<=12]` | #229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #233 `city <- (addr<=8, name<=9, phone<=8, type<=5) [RHS<=12]` | #235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #336 `city <- (addr<=11, name<=7, type<=4) [RHS<=12]` | #234 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #323 `city <- (addr<=9, name<=9, type<=4) [RHS<=12]` | #236, #261 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #251 `city <- (addr<=14, name<=14, phone<=5, type<=4) [RHS<=12]` | #243, #250, #253, #269 | sbilanciata × 4 |
| RHS=city, soglia 12 | #244 `city <- (addr<=11, name<=14, phone<=6, type<=3) [RHS<=12]` | #255, #268 | sbilanciata × 2 |
| RHS=city, soglia 12 | #331 `city <- (addr<=7, name<=8, type<=7) [RHS<=12]` | #256 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #332 `city <- (addr<=10, name<=9, type<=1) [RHS<=12]` | #257, #262 | condizione ridondante × 2 |
| RHS=city, soglia 12 | #258 `city <- (addr<=12, name<=8, phone<=10, type<=1) [RHS<=12]` | #260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #330 `city <- (addr<=6, name<=8, type<=8) [RHS<=12]` | #265 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #334 `city <- (addr<=12, name<=7, type<=1) [RHS<=12]` | #270 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #304 `city <- (addr<=8, class<=2, phone<=7) [RHS<=12]` | #277 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #278 `city <- (addr<=15, class<=13, phone<=6, type<=4) [RHS<=12]` | #281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #314 `city <- (addr<=8, class<=15, phone<=6) [RHS<=12]` | #279 | condizione ridondante × 1 |
| RHS=city, soglia 12 | #311 `city <- (addr<=12, class<=15, phone<=5) [RHS<=12]` | #280, #312 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=city, soglia 12 | #297 `city <- (addr<=15, class<=15, name<=7, phone<=8, type<=5) [RHS<=12]` | #300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #315 `city <- (addr<=10, phone<=6, type<=3) [RHS<=12]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #317 `city <- (addr<=14, phone<=5, type<=4) [RHS<=12]` | #320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 12 | #329 `city <- (addr<=8, name<=7, type<=9) [RHS<=12]` | #335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #374 `city <- (addr<=12, class<=14, name<=10, type<=3) [RHS<=11]` | #339, #340, #421, #461 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=city, soglia 11 | #341 `city <- (addr<=9, class<=15, name<=7, type<=9) [RHS<=11]` | #441, #453 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #372 `city <- (addr<=15, class<=15, name<=8, type<=1) [RHS<=11]` | #342, #460 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #343 `city <- (addr<=11, class<=15, name<=5, type<=9) [RHS<=11]` | #347, #423, #424, #426, #440 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=city, soglia 11 | #344 `city <- (addr<=12, class<=15, name<=6, type<=6) [RHS<=11]` | #433, #462 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #345 `city <- (addr<=12, class<=11, name<=5, type<=9) [RHS<=11]` | #346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #356 `city <- (addr<=14, class<=8, name<=7, type<=5) [RHS<=11]` | #348, #359, #425, #442 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #473 `city <- (addr<=11, class<=6, type<=2) [RHS<=11]` | #350, #393, #478 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #351 `city <- (addr<=14, class<=7, name<=10, type<=4) [RHS<=11]` | #352, #353, #368, #373, #375 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 11 | #355 `city <- (addr<=14, class<=14, name<=10, type<=1) [RHS<=11]` | #354, #404, #437 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #360 `city <- (addr<=8, class<=1, name<=15, type<=9) [RHS<=11]` | #367, #416, #450 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #364 `city <- (addr<=6, class<=10, name<=11, type<=9) [RHS<=11]` | #366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #365 `city <- (addr<=8, class<=2, name<=10, type<=9) [RHS<=11]` | #369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #402 `city <- (name<=1, type<=9) [RHS<=11]` | #383, #384, #468 | condizione ridondante × 3 |
| RHS=city, soglia 11 | #401 `city <- (name<=2, type<=5) [RHS<=11]` | #385, #492 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #389 `city <- (addr<=12, class<=4, phone<=5, type<=9) [RHS<=11]` | #412, #448 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #394 `city <- (addr<=12, class<=14, phone<=6, type<=3) [RHS<=11]` | #390, #438, #456 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=city, soglia 11 | #392 `city <- (addr<=12, class<=2, phone<=6, type<=6) [RHS<=11]` | #415 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #479 `city <- (addr<=5, class<=15, type<=9) [RHS<=11]` | #397 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #398 `city <- (addr<=12, class<=13, phone<=6, type<=4) [RHS<=11]` | #459 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #408 `city <- (addr<=15, class<=15, name<=10, phone<=5, type<=9) [RHS<=11]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #409 `city <- (addr<=9, class<=15, name<=11, phone<=6, type<=9) [RHS<=11]` | #457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #410 `city <- (addr<=15, class<=15, name<=12, phone<=4, type<=9) [RHS<=11]` | #413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #420 `city <- (addr<=13, class<=15, name<=13, phone<=5, type<=6) [RHS<=11]` | #411, #458 | sbilanciata × 2 |
| RHS=city, soglia 11 | #414 `city <- (addr<=15, class<=6, name<=8, phone<=7, type<=9) [RHS<=11]` | #434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #417 `city <- (addr<=13, class<=11, name<=8, phone<=6, type<=9) [RHS<=11]` | #430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #435 `city <- (addr<=14, class<=7, name<=13, phone<=6, type<=4) [RHS<=11]` | #436, #447, #449 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #443 `city <- (addr<=15, class<=6, name<=9, phone<=7, type<=5) [RHS<=11]` | #444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #446 `city <- (addr<=15, class<=3, name<=10, phone<=7, type<=5) [RHS<=11]` | #451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #465 `city <- (class<=13, name<=5, type<=5) [RHS<=11]` | #463, #547 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #464 `city <- (class<=15, name<=4, type<=9) [RHS<=11]` | #559 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #469 `city <- (class<=3, name<=5, type<=9) [RHS<=11]` | #471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #476 `city <- (addr<=7, class<=1, type<=9) [RHS<=11]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #482 `city <- (addr<=12, phone<=4, type<=2) [RHS<=11]` | #484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #485 `city <- (addr<=12, phone<=3, type<=9) [RHS<=11]` | #507 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #486 `city <- (addr<=7, phone<=4, type<=9) [RHS<=11]` | #487, #540 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=city, soglia 11 | #494 `city <- (addr<=3, name<=7, type<=8) [RHS<=11]` | #502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #495 `city <- (addr<=2, name<=12, type<=7) [RHS<=11]` | #512 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #496 `city <- (addr<=8, name<=3, type<=8) [RHS<=11]` | #528 | condizione ridondante × 1 |
| RHS=city, soglia 11 | #497 `city <- (addr<=7, name<=3, type<=9) [RHS<=11]` | #509, #516 | condizione ridondante × 2 |
| RHS=city, soglia 11 | #506 `city <- (addr<=12, name<=8, phone<=4, type<=9) [RHS<=11]` | #508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #513 `city <- (addr<=15, name<=5, phone<=5, type<=5) [RHS<=11]` | #514, #524 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 11 | #517 `city <- (addr<=12, name<=8, phone<=5, type<=2) [RHS<=11]` | #518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #519 `city <- (addr<=15, name<=13, phone<=4, type<=2) [RHS<=11]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #522 `city <- (addr<=5, name<=7, phone<=7, type<=8) [RHS<=11]` | #523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #527 `city <- (addr<=11, name<=10, phone<=4, type<=8) [RHS<=11]` | #533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #544 `city <- (class<=15, name<=6, phone<=6, type<=5) [RHS<=11]` | #545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #552 `city <- (class<=7, name<=6, phone<=8, type<=6) [RHS<=11]` | #548, #554 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 11 | #549 `city <- (class<=13, name<=5, phone<=7, type<=9) [RHS<=11]` | #553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #621 `city <- (addr<=13, name<=2, type<=6) [RHS<=10]` | #560, #563, #648 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #562 `city <- (addr<=10, class<=8, name<=10, type<=4) [RHS<=10]` | #564, #568, #594, #602 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=city, soglia 10 | #565 `city <- (addr<=7, class<=15, name<=10, type<=5) [RHS<=10]` | #595 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #566 `city <- (addr<=9, class<=15, name<=9, type<=4) [RHS<=10]` | #567, #572, #596, #597, #601, #603 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 10 | #569 `city <- (addr<=8, class<=2, name<=10, type<=6) [RHS<=10]` | #573, #576, #578 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #608 `city <- (addr<=6, class<=13, type<=5) [RHS<=10]` | #570 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #571 `city <- (addr<=10, class<=15, name<=6, type<=6) [RHS<=10]` | #600 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #593 `city <- (addr<=1, type<=6) [RHS<=10]` | #574, #607, #612 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #613 `city <- (addr<=8, class<=1, type<=6) [RHS<=10]` | #575, #591 | condizione ridondante × 2 |
| RHS=city, soglia 10 | #592 `city <- (name<=1, type<=6) [RHS<=10]` | #579, #584, #604, #605, #606 | condizione ridondante × 5 |
| RHS=city, soglia 10 | #580 `city <- (name<=6, phone<=5, type<=2) [RHS<=10]` | #645 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #581 `city <- (name<=4, phone<=5, type<=6) [RHS<=10]` | #633, #646, #651 | condizione ridondante × 3 |
| RHS=city, soglia 10 | #588 `city <- (addr<=7, class<=6, phone<=7, type<=5) [RHS<=10]` | #589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #598 `city <- (addr<=10, class<=15, name<=9, phone<=6, type<=6) [RHS<=10]` | #599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #616 `city <- (addr<=12, phone<=3, type<=6) [RHS<=10]` | #640 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #617 `city <- (addr<=2, phone<=5, type<=6) [RHS<=10]` | #638 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #622 `city <- (addr<=3, name<=7, type<=6) [RHS<=10]` | #636 | condizione ridondante × 1 |
| RHS=city, soglia 10 | #625 `city <- (addr<=9, name<=3, type<=3) [RHS<=10]` | #627, #629, #647 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #630 `city <- (addr<=12, name<=7, phone<=5, type<=2) [RHS<=10]` | #635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #653 `city <- (class<=1, name<=6, phone<=7, type<=6) [RHS<=10]` | #657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 10 | #655 `city <- (class<=15, name<=8, phone<=4, type<=6) [RHS<=10]` | #656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #659 `city <- (addr<=3, class<=15, name<=12, type<=5) [RHS<=9]` | #670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #660 `city <- (addr<=9, class<=3, name<=12, type<=4) [RHS<=9]` | #664, #665 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=city, soglia 9 | #678 `city <- (addr<=14, name<=1, type<=6) [RHS<=9]` | #661, #663, #667 | condizione ridondante × 3 |
| RHS=city, soglia 9 | #662 `city <- (addr<=15, class<=1, name<=10, type<=1) [RHS<=9]` | #666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 9 | #669 `city <- (name<=12, phone<=3, type<=1) [RHS<=9]` | #683 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #672 `city <- (class<=1, name<=6, type<=5) [RHS<=9]` | #688 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #673 `city <- (addr<=5, phone<=5, type<=4) [RHS<=9]` | #681 | condizione ridondante × 1 |
| RHS=city, soglia 9 | #675 `city <- (addr<=3, phone<=6, type<=3) [RHS<=9]` | #682, #684, #685 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #743 `city <- (addr<=1, type<=5) [RHS<=5]` | #695, #710, #711, #749, #764, #765, #776, #785, #787, #790, #791, #794, #803 | condizione ridondante × 13 |
| RHS=city, soglia 5 | #699 `city <- (addr<=9, class<=15, name<=8, type<=4) [RHS<=5]` | #696, #700, #751, #752, #754, #763 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=city, soglia 5 | #778 `city <- (addr<=8, class<=1, type<=5) [RHS<=5]` | #697, #698, #707, #709, #718, #735, #767, #779, #780 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #701 `city <- (addr<=3, class<=15, name<=9, type<=5) [RHS<=5]` | #750, #804 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #702 `city <- (addr<=9, class<=14, name<=9, type<=1) [RHS<=5]` | #712, #753, #766 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #703 `city <- (addr<=9, class<=8, name<=10, type<=1) [RHS<=5]` | #720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #781 `city <- (addr<=7, class<=6, type<=4) [RHS<=5]` | #704, #715 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #706 `city <- (addr<=8, class<=4, name<=9, type<=5) [RHS<=5]` | #705, #714, #719, #770 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=city, soglia 5 | #777 `city <- (addr<=9, class<=3, type<=4) [RHS<=5]` | #708, #716, #717 | condizione ridondante × 3 |
| RHS=city, soglia 5 | #775 `city <- (addr<=6, class<=14, type<=3) [RHS<=5]` | #713, #784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #771 `city <- (class<=15, name<=2, type<=5) [RHS<=5]` | #721, #722, #723, #726, #728, #772, #773, #811, #816 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=city, soglia 5 | #725 `city <- (name<=9, phone<=3, type<=1) [RHS<=5]` | #729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #727 `city <- (name<=7, phone<=4, type<=3) [RHS<=5]` | #746, #761, #813, #815, #818 | condizione ridondante × 5 |
| RHS=city, soglia 5 | #736 `city <- (addr<=12, class<=15, phone<=5, type<=2) [RHS<=5]` | #732, #742, #760 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=city, soglia 5 | #733 `city <- (addr<=10, class<=4, phone<=5, type<=5) [RHS<=5]` | #741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #738 `city <- (addr<=7, class<=14, phone<=6, type<=5) [RHS<=5]` | #756, #757 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #782 `city <- (addr<=9, class<=4, type<=3) [RHS<=5]` | #739, #755 | condizione ridondante × 2 |
| RHS=city, soglia 5 | #744 `city <- (addr<=10, class<=14, name<=10, phone<=6, type<=5) [RHS<=5]` | #745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #747 `city <- (addr<=12, class<=13, name<=11, phone<=5, type<=4) [RHS<=5]` | #748, #758, #762 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=city, soglia 5 | #759 `city <- (addr<=15, class<=15, name<=10, phone<=5, type<=1) [RHS<=5]` | #768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #786 `city <- (addr<=3, name<=9, type<=4) [RHS<=5]` | #810 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #789 `city <- (addr<=7, name<=3, type<=5) [RHS<=5]` | #798 | condizione ridondante × 1 |
| RHS=city, soglia 5 | #795 `city <- (addr<=15, name<=4, phone<=5, type<=5) [RHS<=5]` | #799, #808 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=city, soglia 5 | #809 `city <- (addr<=9, name<=7, phone<=5, type<=5) [RHS<=5]` | #800, #807 | sbilanciata × 2 |
| RHS=city, soglia 5 | #805 `city <- (addr<=13, name<=8, phone<=3, type<=5) [RHS<=5]` | #806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=city, soglia 5 | #812 `city <- (class<=1, name<=6, phone<=8, type<=5) [RHS<=5]` | #814, #817 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 12 | #820 `phone <- (type<=15) [RHS<=12]` | #821, #823 | sbilanciata × 2 |
| RHS=phone, soglia 11 | #825 `phone <- (city<=7, class<=15) [RHS<=11]` | #837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 11 | #842 `phone <- (name<=14, type<=1) [RHS<=11]` | #829 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #845 `phone <- (addr<=11, city<=7) [RHS<=11]` | #834 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #849 `phone <- (addr<=10, name<=8) [RHS<=11]` | #835 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #847 `phone <- (addr<=10, type<=4) [RHS<=11]` | #838 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #860 `phone <- (addr<=10, name<=13, type<=10) [RHS<=11]` | #871 | condizione ridondante × 1 |
| RHS=phone, soglia 11 | #866 `phone <- (addr<=15, city<=8, name<=6, type<=6) [RHS<=11]` | #872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #925 `phone <- (class<=9, name<=13, type<=4) [RHS<=10]` | #874 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #888 `phone <- (city<=7, class<=15, name<=11) [RHS<=10]` | #875 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #878 `phone <- (addr<=14, class<=12, name<=12, type<=6) [RHS<=10]` | #879, #881 | sbilanciata × 2 |
| RHS=phone, soglia 10 | #882 `phone <- (addr<=15, class<=8, name<=14, type<=7) [RHS<=10]` | #974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #895 `phone <- (addr<=11, city<=5, name<=8) [RHS<=10]` | #995 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #896 `phone <- (addr<=9, city<=5, name<=11) [RHS<=10]` | #905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #897 `phone <- (addr<=13, city<=5, name<=6) [RHS<=10]` | #999 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #898 `phone <- (addr<=8, city<=5, name<=12) [RHS<=10]` | #996 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #899 `phone <- (addr<=14, city<=4, name<=9) [RHS<=10]` | #998 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #900 `phone <- (addr<=15, city<=8, name<=2) [RHS<=10]` | #908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #901 `phone <- (addr<=13, city<=7, name<=5) [RHS<=10]` | #1004 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #904 `phone <- (addr<=7, city<=9, name<=9) [RHS<=10]` | #979 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #909 `phone <- (name<=1) [RHS<=10]` | #941 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #910 `phone <- (name<=2, type<=5) [RHS<=10]` | #911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #915 `phone <- (addr<=8, city<=7, type<=6) [RHS<=10]` | #920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #916 `phone <- (addr<=11, city<=5, type<=4) [RHS<=10]` | #1012 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #918 `phone <- (addr<=9, city<=7, type<=4) [RHS<=10]` | #1011 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #930 `phone <- (addr<=12, name<=2) [RHS<=10]` | #957 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #935 `phone <- (addr<=11, class<=15, type<=7) [RHS<=10]` | #971 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #936 `phone <- (addr<=13, class<=12, type<=6) [RHS<=10]` | #939, #972 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #937 `phone <- (addr<=14, class<=11, type<=6) [RHS<=10]` | #938, #973 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #944 `phone <- (addr<=10, class<=10) [RHS<=10]` | #940 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #947 `phone <- (addr<=11, class<=15, name<=15) [RHS<=10]` | #948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #949 `phone <- (addr<=14, class<=12, name<=9) [RHS<=10]` | #950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #953 `phone <- (addr<=7, name<=8, type<=5) [RHS<=10]` | #966 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #958 `phone <- (addr<=14, name<=3, type<=6) [RHS<=10]` | #981 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #960 `phone <- (addr<=13, name<=4, type<=5) [RHS<=10]` | #961, #991 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 10 | #962 `phone <- (addr<=15, name<=5, type<=1) [RHS<=10]` | #980 | condizione ridondante × 1 |
| RHS=phone, soglia 10 | #968 `phone <- (class<=15, name<=5) [RHS<=10]` | #969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #984 `phone <- (addr<=11, city<=7, name<=9, type<=6) [RHS<=10]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #985 `phone <- (addr<=9, city<=7, name<=12, type<=5) [RHS<=10]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #988 `phone <- (addr<=9, city<=5, name<=15, type<=6) [RHS<=10]` | #990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #994 `phone <- (addr<=14, city<=5, name<=15, type<=3) [RHS<=10]` | #1015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 10 | #997 `phone <- (addr<=14, city<=5, name<=7, type<=7) [RHS<=10]` | #1016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1048 `phone <- (addr<=15, class<=2, name<=13, type<=6) [RHS<=9]` | #1017, #1093, #1098 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1034 `phone <- (addr<=15, city<=4, class<=1) [RHS<=9]` | #1018 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1019 `phone <- (addr<=13, city<=9, class<=3, type<=6) [RHS<=9]` | #1100, #1101 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1020 `phone <- (addr<=15, city<=10, class<=2, type<=5) [RHS<=9]` | #1094 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1047 `phone <- (addr<=15, class<=3, name<=14, type<=4) [RHS<=9]` | #1022, #1029, #1052 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1132 `phone <- (addr<=13, class<=2, type<=4) [RHS<=9]` | #1023 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1024 `phone <- (addr<=15, city<=10, class<=1, type<=6) [RHS<=9]` | #1054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1136 `phone <- (addr<=8, class<=7, type<=8) [RHS<=9]` | #1025, #1095 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1026 `phone <- (addr<=9, city<=7, class<=12, type<=8) [RHS<=9]` | #1032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1035 `phone <- (addr<=6, city<=9, class<=15) [RHS<=9]` | #1027, #1036 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1134 `phone <- (addr<=9, class<=9, type<=6) [RHS<=9]` | #1028, #1135 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1037 `phone <- (addr<=11, city<=4, class<=3) [RHS<=9]` | #1030, #1033 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1125 `phone <- (addr<=11, class<=3, type<=8) [RHS<=9]` | #1031, #1099 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1038 `phone <- (addr<=9, city<=4, class<=12) [RHS<=9]` | #1039, #1115 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1040 `phone <- (addr<=12, class<=3, name<=8, type<=9) [RHS<=9]` | #1090, #1107 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1041 `phone <- (addr<=11, class<=3, name<=11, type<=9) [RHS<=9]` | #1046, #1108 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1042 `phone <- (addr<=13, class<=3, name<=9, type<=8) [RHS<=9]` | #1097, #1102, #1103 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1148 `phone <- (addr<=12, class<=2, name<=9) [RHS<=9]` | #1043, #1064, #1071, #1111, #1112 | condizione ridondante × 5 |
| RHS=phone, soglia 9 | #1049 `phone <- (addr<=9, class<=15, name<=14, type<=4) [RHS<=9]` | #1050, #1051 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1127 `phone <- (addr<=12, class<=2, type<=8) [RHS<=9]` | #1053 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1058 `phone <- (addr<=9, class<=8, name<=12, type<=8) [RHS<=9]` | #1055, #1059, #1091, #1092 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1056 `phone <- (addr<=8, class<=9, name<=12, type<=8) [RHS<=9]` | #1060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1057 `phone <- (addr<=9, class<=9, name<=12, type<=7) [RHS<=9]` | #1061, #1070 | sbilanciata × 2 |
| RHS=phone, soglia 9 | #1137 `phone <- (addr<=9, class<=5, type<=8) [RHS<=9]` | #1062 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1063 `phone <- (addr<=9, class<=11, name<=12, type<=5) [RHS<=9]` | #1069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1065 `phone <- (addr<=7, class<=15, name<=10, type<=9) [RHS<=9]` | #1104 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1152 `phone <- (addr<=6, class<=15, name<=12) [RHS<=9]` | #1066, #1067, #1096 | condizione ridondante × 3 |
| RHS=phone, soglia 9 | #1068 `phone <- (addr<=9, class<=15, name<=11, type<=5) [RHS<=9]` | #1105 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1140 `phone <- (city<=5, name<=3) [RHS<=9]` | #1072, #1116, #1141 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1074 `phone <- (city<=7, name<=4, type<=2) [RHS<=9]` | #1076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1078 `phone <- (city<=7, class<=3, name<=5) [RHS<=9]` | #1121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1080 `phone <- (addr<=11, city<=5, name<=4) [RHS<=9]` | #1182 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1081 `phone <- (addr<=12, city<=7, name<=3) [RHS<=9]` | #1082, #1083, #1084 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 9 | #1085 `phone <- (addr<=8, city<=7, name<=5) [RHS<=9]` | #1087, #1167, #1172, #1178 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=phone, soglia 9 | #1117 `phone <- (addr<=2, type<=9) [RHS<=9]` | #1086, #1089 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1088 `phone <- (name<=0) [RHS<=9]` | #1161 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1106 `phone <- (addr<=15, city<=4, class<=2, name<=15) [RHS<=9]` | #1109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1145 `phone <- (addr<=13, class<=1, name<=11) [RHS<=9]` | #1113 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1119 `phone <- (addr<=6, name<=5) [RHS<=9]` | #1155, #1183 | condizione ridondante × 2 |
| RHS=phone, soglia 9 | #1162 `phone <- (class<=5, name<=4) [RHS<=9]` | #1120 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1122 `phone <- (class<=3, name<=11, type<=4) [RHS<=9]` | #1163 | condizione ridondante × 1 |
| RHS=phone, soglia 9 | #1128 `phone <- (addr<=8, class<=13, type<=4) [RHS<=9]` | #1130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1131 `phone <- (addr<=15, class<=3, type<=2) [RHS<=9]` | #1139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1149 `phone <- (addr<=15, class<=3, name<=5) [RHS<=9]` | #1146, #1157, #1158 | sbilanciata × 3 |
| RHS=phone, soglia 9 | #1150 `phone <- (addr<=13, class<=3, name<=6) [RHS<=9]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1164 `phone <- (addr<=14, city<=4, name<=4, type<=12) [RHS<=9]` | #1171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1165 `phone <- (addr<=12, city<=11, name<=4, type<=4) [RHS<=9]` | #1181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1166 `phone <- (addr<=13, city<=8, name<=4, type<=2) [RHS<=9]` | #1170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1169 `phone <- (addr<=9, city<=11, name<=4, type<=5) [RHS<=9]` | #1177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1173 `phone <- (addr<=12, city<=9, name<=3, type<=6) [RHS<=9]` | #1174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 9 | #1175 `phone <- (addr<=11, city<=9, name<=4, type<=9) [RHS<=9]` | #1176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1375 `phone <- (addr<=4, class<=2) [RHS<=8]` | #1187, #1361, #1362, #1363 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1364 `phone <- (addr<=8, class<=2, type<=5) [RHS<=8]` | #1188, #1190, #1199, #1227, #1328 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #1366 `phone <- (addr<=10, class<=1, type<=5) [RHS<=8]` | #1189, #1191, #1202, #1241 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1192 `phone <- (addr<=13, city<=4, class<=1, type<=8) [RHS<=8]` | #1283, #1284, #1289, #1290 | condizione ridondante × 4 |
| RHS=phone, soglia 8 | #1193 `phone <- (addr<=10, city<=4, class<=3, type<=9) [RHS<=8]` | #1273, #1303 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1367 `phone <- (addr<=13, class<=1, type<=4) [RHS<=8]` | #1194, #1205 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1371 `phone <- (addr<=7, class<=3, type<=5) [RHS<=8]` | #1195, #1204, #1219, #1239, #1244 | condizione ridondante × 5 |
| RHS=phone, soglia 8 | #1365 `phone <- (addr<=11, class<=3, type<=4) [RHS<=8]` | #1196, #1201, #1229 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1198 `phone <- (addr<=7, city<=4, class<=12) [RHS<=8]` | #1197, #1352, #1353 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1387 `phone <- (addr<=7, class<=2, name<=14) [RHS<=8]` | #1200, #1214, #1243 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1206 `phone <- (addr<=11, class<=3, name<=10, type<=5) [RHS<=8]` | #1225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1208 `phone <- (addr<=7, class<=15, name<=14, type<=5) [RHS<=8]` | #1210, #1292, #1330 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1209 `phone <- (addr<=9, class<=13, name<=14, type<=3) [RHS<=8]` | #1223, #1245 | sbilanciata × 2 |
| RHS=phone, soglia 8 | #1212 `phone <- (addr<=6, class<=8, name<=14, type<=6) [RHS<=8]` | #1237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1218 `phone <- (addr<=7, class<=6, name<=14, type<=9) [RHS<=8]` | #1213, #1238, #1350 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #1215 `phone <- (addr<=8, class<=1, name<=14, type<=8) [RHS<=8]` | #1281, #1285 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1217 `phone <- (addr<=9, class<=13, name<=7, type<=9) [RHS<=8]` | #1234, #1313, #1325 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1220 `phone <- (addr<=13, class<=2, name<=7, type<=10) [RHS<=8]` | #1242, #1287, #1320 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1221 `phone <- (addr<=10, class<=2, name<=9, type<=10) [RHS<=8]` | #1317, #1335 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1222 `phone <- (addr<=13, class<=1, name<=9, type<=7) [RHS<=8]` | #1306, #1307 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1224 `phone <- (addr<=14, class<=2, name<=8, type<=6) [RHS<=8]` | #1299, #1327 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1358 `phone <- (addr<=14, name<=0) [RHS<=8]` | #1228, #1356, #1359, #1360, #1376, #1379, #1380, #1381, #1382, #1393, #1395, #1398, #1404 | condizione ridondante × 10; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1369 `phone <- (addr<=12, class<=3, type<=2) [RHS<=8]` | #1230, #1368 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1377 `phone <- (addr<=12, class<=3, name<=6) [RHS<=8]` | #1231, #1248, #1286, #1339, #1348, #1354 | condizione ridondante × 6 |
| RHS=phone, soglia 8 | #1390 `phone <- (addr<=9, class<=5, name<=6) [RHS<=8]` | #1232, #1312 | condizione ridondante × 2 |
| RHS=phone, soglia 8 | #1233 `phone <- (addr<=7, class<=15, name<=7, type<=9) [RHS<=8]` | #1342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1383 `phone <- (addr<=5, class<=15, name<=8) [RHS<=8]` | #1235 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1236 `phone <- (addr<=6, class<=7, name<=14, type<=9) [RHS<=8]` | #1240, #1315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1247 `phone <- (addr<=14, class<=3, name<=8, type<=4) [RHS<=8]` | #1334 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1249 `phone <- (city<=7, name<=3, type<=4) [RHS<=8]` | #1256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1250 `phone <- (city<=6, name<=4, type<=2) [RHS<=8]` | #1255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1372 `phone <- (city<=6, name<=2) [RHS<=8]` | #1251, #1253, #1254, #1374 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1252 `phone <- (city<=9, name<=0, type<=11) [RHS<=8]` | #1261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1257 `phone <- (city<=8, class<=5, name<=4) [RHS<=8]` | #1418, #1421, #1424 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1259 `phone <- (city<=6, class<=1, name<=6) [RHS<=8]` | #1260, #1417 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1262 `phone <- (city<=4, class<=3, name<=5) [RHS<=8]` | #1419 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1263 `phone <- (addr<=2, city<=11, name<=9) [RHS<=8]` | #1391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1264 `phone <- (addr<=12, city<=6, name<=3) [RHS<=8]` | #1265, #1266, #1267, #1268, #1269, #1272, #1351, #1400, #1405, #1408, #1410, #1415 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=phone, soglia 8 | #1271 `phone <- (addr<=11, city<=4, name<=4) [RHS<=8]` | #1270, #1409 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1333 `phone <- (addr<=13, city<=6, class<=1, name<=11, type<=10) [RHS<=8]` | #1274, #1308, #1338 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1309 `phone <- (addr<=12, city<=8, class<=3, name<=10, type<=7) [RHS<=8]` | #1275, #1277, #1304 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #1276 `phone <- (addr<=10, city<=11, class<=2, name<=11, type<=10) [RHS<=8]` | #1324, #1336 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 8 | #1293 `phone <- (addr<=9, city<=8, class<=15, name<=13, type<=5) [RHS<=8]` | #1278, #1294, #1295, #1301, #1326 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1279 `phone <- (addr<=7, city<=12, class<=8, name<=14, type<=6) [RHS<=8]` | #1321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1280 `phone <- (addr<=10, city<=12, class<=2, name<=14, type<=8) [RHS<=8]` | #1296, #1297, #1337 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1291 `phone <- (addr<=9, city<=9, class<=15, name<=12, type<=5) [RHS<=8]` | #1282, #1329, #1332 | sbilanciata × 3 |
| RHS=phone, soglia 8 | #1311 `phone <- (addr<=12, city<=8, class<=3, name<=14, type<=6) [RHS<=8]` | #1288, #1298, #1310, #1323 | sbilanciata × 4 |
| RHS=phone, soglia 8 | #1340 `phone <- (addr<=13, city<=4, class<=3, name<=8) [RHS<=8]` | #1302 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1341 `phone <- (addr<=12, city<=4, class<=2, name<=11) [RHS<=8]` | #1305 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1318 `phone <- (addr<=8, city<=12, class<=8, name<=12, type<=6) [RHS<=8]` | #1319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1347 `phone <- (addr<=11, city<=4, class<=3, name<=11) [RHS<=8]` | #1322 | condizione ridondante × 1 |
| RHS=phone, soglia 8 | #1355 `phone <- (addr<=1, type<=7) [RHS<=8]` | #1357 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1370 `phone <- (addr<=2, class<=15, type<=13) [RHS<=8]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1385 `phone <- (addr<=5, class<=14, name<=12) [RHS<=8]` | #1386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1388 `phone <- (addr<=5, class<=4, name<=15) [RHS<=8]` | #1389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 8 | #1392 `phone <- (addr<=7, name<=5, type<=2) [RHS<=8]` | #1399, #1403, #1413 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1397 `phone <- (addr<=8, name<=4, type<=2) [RHS<=8]` | #1401, #1412, #1414 | condizione ridondante × 3 |
| RHS=phone, soglia 8 | #1416 `phone <- (city<=5, class<=2, name<=6, type<=8) [RHS<=8]` | #1420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1425 `phone <- (city<=4, class<=2, name<=6, type<=7) [RHS<=7]` | #1431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1426 `phone <- (city<=7, class<=8, name<=4, type<=5) [RHS<=7]` | #1427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1428 `phone <- (city<=8, class<=1, name<=8, type<=3) [RHS<=7]` | #1429, #1432 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1433 `phone <- (city<=6, class<=15, name<=4, type<=5) [RHS<=7]` | #1434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1436 `phone <- (city<=7, class<=3, name<=5, type<=5) [RHS<=7]` | #1435, #1437 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1439 `phone <- (addr<=3, city<=4, class<=4) [RHS<=7]` | #1505, #1521, #1526, #1546, #1552 | condizione ridondante × 5 |
| RHS=phone, soglia 7 | #1572 `phone <- (addr<=2, class<=14, name<=15) [RHS<=7]` | #1441, #1557, #1561 | sbilanciata × 3 |
| RHS=phone, soglia 7 | #1443 `phone <- (addr<=6, class<=3, name<=14, type<=5) [RHS<=7]` | #1474, #1479, #1532 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1444 `phone <- (addr<=10, class<=2, name<=14, type<=4) [RHS<=7]` | #1493, #1537 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1445 `phone <- (addr<=8, class<=1, name<=14, type<=5) [RHS<=7]` | #1447, #1467, #1473, #1494, #1519, #1524, #1530, #1531 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1446 `phone <- (addr<=14, class<=2, name<=7, type<=5) [RHS<=7]` | #1449, #1450, #1496, #1497, #1498, #1499 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 7 | #1451 `phone <- (addr<=13, class<=1, name<=9, type<=4) [RHS<=7]` | #1452, #1453, #1465, #1470, #1500, #1501, #1509, #1523, #1538 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=phone, soglia 7 | #1455 `phone <- (addr<=7, class<=3, name<=14, type<=4) [RHS<=7]` | #1456, #1534 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=phone, soglia 7 | #1457 `phone <- (addr<=5, class<=15, name<=8, type<=4) [RHS<=7]` | #1478, #1502, #1504, #1508, #1510, #1515 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1558 `phone <- (addr<=5, class<=1, type<=5) [RHS<=7]` | #1458, #1466, #1468, #1477, #1516, #1559, #1562, #1563 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=phone, soglia 7 | #1460 `phone <- (addr<=7, class<=6, name<=13, type<=4) [RHS<=7]` | #1512, #1533 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1555 `phone <- (addr<=5, name<=3) [RHS<=7]` | #1471, #1481, #1569, #1570, #1571, #1573 | condizione ridondante × 6 |
| RHS=phone, soglia 7 | #1560 `phone <- (addr<=5, class<=3, type<=4) [RHS<=7]` | #1480, #1579 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1566 `phone <- (city<=7, name<=0) [RHS<=7]` | #1484, #1578 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1485 `phone <- (city<=7, class<=15, name<=3) [RHS<=7]` | #1487, #1488 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 7 | #1489 `phone <- (addr<=6, city<=4, name<=3) [RHS<=7]` | #1535, #1541, #1542, #1543, #1547, #1548, #1549, #1551 | condizione ridondante × 8 |
| RHS=phone, soglia 7 | #1490 `phone <- (addr<=3, city<=4, name<=5) [RHS<=7]` | #1491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1503 `phone <- (addr<=7, city<=4, class<=3, name<=14, type<=6) [RHS<=7]` | #1513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1506 `phone <- (addr<=9, city<=4, class<=9, name<=13, type<=2) [RHS<=7]` | #1507, #1517 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1525 `phone <- (addr<=15, city<=4, class<=2, name<=6, type<=9) [RHS<=7]` | #1528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1544 `phone <- (addr<=15, city<=4, class<=15, name<=4) [RHS<=7]` | #1550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1553 `phone <- (addr<=0, type<=7) [RHS<=7]` | #1556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1554 `phone <- (addr<=1, type<=1) [RHS<=7]` | #1574, #1583 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1564 `phone <- (city<=6, name<=1) [RHS<=7]` | #1565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 7 | #1581 `phone <- (class<=0) [RHS<=7]` | #1567, #1568 | condizione ridondante × 2 |
| RHS=phone, soglia 7 | #1575 `phone <- (addr<=2, name<=7, type<=2) [RHS<=7]` | #1576, #1577, #1582 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1632 `phone <- (addr<=1, class<=4) [RHS<=6]` | #1584, #1585, #1629, #1633, #1634 | condizione ridondante × 5 |
| RHS=phone, soglia 6 | #1630 `phone <- (addr<=2, class<=15, type<=2) [RHS<=6]` | #1589, #1598, #1599, #1619, #1624, #1625 | condizione ridondante × 6 |
| RHS=phone, soglia 6 | #1595 `phone <- (addr<=6, class<=4, name<=10, type<=1) [RHS<=6]` | #1615 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1597 `phone <- (addr<=6, class<=1, name<=12, type<=1) [RHS<=6]` | #1623 | condizione ridondante × 1 |
| RHS=phone, soglia 6 | #1605 `phone <- (addr<=13, city<=7, name<=2) [RHS<=6]` | #1606, #1607, #1613, #1626, #1627 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 6 | #1628 `phone <- (addr<=2, name<=4) [RHS<=6]` | #1635, #1637 | condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1684 `phone <- (addr<=1, class<=15, type<=6) [RHS<=5]` | #1639 | condizione ridondante × 1 |
| RHS=phone, soglia 5 | #1683 `phone <- (addr<=1, class<=7, type<=7) [RHS<=5]` | #1642, #1665, #1686, #1687, #1691 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=phone, soglia 5 | #1681 `phone <- (addr<=1, name<=4) [RHS<=5]` | #1667, #1679, #1682, #1688, #1689, #1690, #1692, #1694 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=phone, soglia 5 | #1670 `phone <- (city<=4, class<=15, name<=2) [RHS<=5]` | #1671, #1695 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=phone, soglia 5 | #1696 `phone <- (city<=8, class<=5, name<=3, type<=1) [RHS<=5]` | #1697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1698 `phone <- (city<=4, class<=0) [RHS<=4]` | #1699, #1703, #1704, #1717 | condizione ridondante × 4 |
| RHS=phone, soglia 4 | #1709 `phone <- (addr<=3, name<=3) [RHS<=4]` | #1700, #1702, #1710, #1711, #1713, #1715, #1718, #1719, #1720, #1721, #1722, #1723 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=phone, soglia 4 | #1705 `phone <- (city<=6, name<=0, type<=10) [RHS<=4]` | #1712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1714 `phone <- (city<=4, name<=0) [RHS<=4]` | #1706, #1707 | condizione ridondante × 2 |
| RHS=phone, soglia 4 | #1708 `phone <- (class<=0, type<=10) [RHS<=4]` | #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 4 | #1724 `phone <- (addr<=0, city<=5, class<=5) [RHS<=4]` | #1726 | condizione ridondante × 1 |
| RHS=phone, soglia 3 | #1727 `phone <- (addr<=0, class<=10, type<=9) [RHS<=3]` | #1728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1748 `phone <- (class<=15, name<=2, type<=5) [RHS<=2]` | #1729 | condizione ridondante × 1 |
| RHS=phone, soglia 2 | #1754 `phone <- (addr<=0, class<=1, type<=9) [RHS<=2]` | #1730, #1731, #1732, #1733, #1751 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=phone, soglia 2 | #1749 `phone <- (addr<=0, name<=0) [RHS<=2]` | #1734, #1736, #1737, #1741, #1755, #1756, #1757, #1759 | condizione ridondante × 8 |
| RHS=phone, soglia 2 | #1750 `phone <- (addr<=1, class<=10, type<=5) [RHS<=2]` | #1738, #1753 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1742 `phone <- (city<=6, name<=0, type<=9) [RHS<=2]` | #1747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=phone, soglia 2 | #1760 `phone <- (addr<=13, city<=10, name<=2, type<=7) [RHS<=2]` | #1761, #1762 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=phone, soglia 1 | #1763 `phone <- (addr<=1, city<=4, class<=10, type<=5) [RHS<=1]` | #1767, #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=phone, soglia 1 | #1781 `phone <- (city<=4, class<=0, type<=9) [RHS<=1]` | #1764, #1765, #1770, #1771, #1772, #1773 | condizione ridondante × 6 |
| RHS=phone, soglia 1 | #1768 `phone <- (city<=4, name<=0, type<=9) [RHS<=1]` | #1769, #1774, #1775, #1776, #1784, #1785 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1791 `type <- (addr<=1, city<=4, class<=1) [RHS<=14]` | #1793, #1806, #1807, #1808, #1809, #1810, #1811, #1824, #1827 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1792 `type <- (addr<=2, city<=4, class<=0) [RHS<=14]` | #1825, #1826 | condizione ridondante × 2 |
| RHS=type, soglia 14 | #1805 `type <- (city<=4, class<=0, name<=11) [RHS<=14]` | #1794, #1795, #1796, #1797, #1798, #1799, #1800, #1836, #1841 | condizione ridondante × 9 |
| RHS=type, soglia 14 | #1838 `type <- (city<=4, class<=1, name<=11, phone<=3) [RHS<=14]` | #1802 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1803 `type <- (city<=4, class<=10, name<=3) [RHS<=14]` | #1804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1814 `type <- (addr<=1, city<=4, name<=7) [RHS<=14]` | #1840 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1815 `type <- (addr<=7, city<=4, class<=15, name<=5) [RHS<=14]` | #1817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1819 `type <- (addr<=7, city<=4, class<=2, name<=10) [RHS<=14]` | #1818, #1822 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1829 `type <- (city<=4, name<=7, phone<=2) [RHS<=14]` | #1831, #1835, #1837 | condizione ridondante × 3 |
| RHS=type, soglia 14 | #1832 `type <- (city<=4, class<=15, name<=11, phone<=2) [RHS<=14]` | #1833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1839 `type <- (city<=4, name<=2) [RHS<=14]` | #1834 | condizione ridondante × 1 |
| RHS=type, soglia 14 | #1842 `type <- (addr<=10, city<=4, name<=5, phone<=4) [RHS<=14]` | #1843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=type, soglia 14 | #1844 `type <- (addr<=7, city<=4, name<=5, phone<=5) [RHS<=14]` | #1845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 6 | #1854 `class <- (name<=9, phone<=2, type<=4) [RHS<=6]` | #1855 | condizione ridondante × 1 |
| RHS=class, soglia 4 | #1856 `class <- (addr<=6, name<=3, phone<=5) [RHS<=4]` | #1857 | condizione ridondante × 1 |
| RHS=class, soglia 2 | #1858 `class <- (addr<=5, name<=3, phone<=5) [RHS<=2]` | #1860, #1862 | condizione ridondante × 2 |
| RHS=class, soglia 1 | #1871 `class <- (name<=1, phone<=5) [RHS<=1]` | #1863, #1866, #1867, #1874, #1878, #1880, #1881, #1882, #1883, #1884 | condizione ridondante × 10 |
| RHS=class, soglia 1 | #1873 `class <- (city<=6, name<=10, phone<=1, type<=5) [RHS<=1]` | #1879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=class, soglia 0 | #1911 `class <- (name<=0, phone<=6) [RHS<=0]` | #1885, #1886, #1887, #1888, #1889, #1891, #1892, #1897, #1900, #1901, #1904, #1905, #1906, #1907, #1909, #1910, #1912, #1913, #1914, #1915, #1916, #1917, #1918, #1919, #1920, #1923, #1924, #1925, #1926, #1927, #1928, #1929, #1930, #1931, #1932, #1933, #1940, #1941, #1946, #1947, #1948, #1949, #1950, #1951, #1952, #1953, #1954, #1955, #1956, #1957, #1958, #1959, #1960 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=class, soglia 0 | #1890 `class <- (name<=1, phone<=5, type<=5) [RHS<=0]` | #1893, #1894, #1898, #1902, #1903, #1921, #1934, #1936, #1937, #1938, #1942, #1943 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=phone, soglia RHS=12) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 821 | `phone <- (city<=15) [RHS<=12]` | 23759 |
| 822 | `phone <- (addr<=15) [RHS<=12]` | 12389 |

Copertura: Cov(A→B) = 47.34%, Cov(B→A) = 100.00%; il minimo è 47.34%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1961 a 1052 regole riduce il termine quadratico di circa **3.5 volte** ((1961/1052)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 125 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/restaurant/restaurant_155_5/soglia_15/rfd_potate_restaurant_155_5_soglia_15.csv`
