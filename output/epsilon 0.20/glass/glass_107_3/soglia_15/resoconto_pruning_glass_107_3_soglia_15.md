# Potatura semantica delle RFD — glass_107_3, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_107_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 14009 |
| RFD rimosse | 13436 |
| Riduzione | 49.0% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 14009 |
| Cluster con più di una RFD | 3863 |
| Cluster da una sola RFD | 10146 |
| RFD con donor set vuoto (non fuse) | 8000 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.84x |

## Lettura del risultato

La riduzione è 49.0% (13436 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 3863 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 5 regole; rappresentante scelta: #24766 `Ba <- (K<=1.3, Na<=0.9, Si<=1.5, Type<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 24588 | `Ba <- (Al<=1.3, K<=1.3, Na<=0.9, Si<=1.5, Type<=3) [RHS<=2]` | 5 | 759 | 0.4264 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 24766 | `Ba <- (K<=1.3, Na<=0.9, Si<=1.5, Type<=3) [RHS<=2]` | 4 | 818 | 0.4220 | 0.0000 | **rappresentante** |
| 24776 | `Ba <- (K<=1.1, Na<=0.8, Si<=1.5, Type<=4) [RHS<=2]` | 4 | 866 | 0.4659 | 0.0958 | sbilanciata (somma distanze 0.4659 contro 0.4220) |

La regola #24588 ha 5 attributi LHS contro 4 di #24766, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=1. Cluster di 22 regole; rappresentante scelta: #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 12462 | `K <- (Ba<=0, ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1]` | 4 | 194 | 1.5529 | 0.0300 | sbilanciata (somma distanze 1.5529 contro 1.3352) |
| 12463 | `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | 4 | 200 | 1.3352 | 0.0000 | **rappresentante** |
| 12519 | `K <- (Ba<=0, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | 4 | 174 | 3.1107 | 0.1588 | sbilanciata (somma distanze 3.1107 contro 1.3352) |
| 12706 | `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=13) [RHS<=1]` | 4 | 180 | 3.5537 | 0.1914 | sbilanciata (somma distanze 3.5537 contro 1.3352) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #12463 ha la somma di distanze minima (1.3352). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #12706 (3.5537). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #349 `Na <- (Al<=1, ID<=1, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #12, #14, #53, #105, #352 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #145 `Na <- (Ca<=0, ID<=7, Si<=0.1) [RHS<=1.5]` | #13, #18, #19, #20, #21, #27, #29, #30, #31, #35, #37, #45, #47, #48, #49, #50, #56, #57, #58, #59, #60, #62, #63, #64, #65, #66, #67, #69, #70, #72, #74, #75, #76, #77, #78, #79, #80, #81, #82, #87, #91, #92, #93, #95, #107, #118, #121, #125, #128, #142, #150, #156, #180, #184, #186, #189, #192, #193, #198, #202, #207, #210, #225, #232, #235, #246, #251, #255, #260, #262, #263, #271, #275, #279, #280, #281, #282, #283, #287, #288, #289, #296, #301, #304, #307, #309, #313, #314, #315, #317, #324, #325, #326, #333, #365, #368 | condizione ridondante × 95; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #310 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #17 `Na <- (ID<=3, Si<=0.2) [RHS<=1.5]` | #371 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #297 `Na <- (Al<=0, Ca<=3, K<=0.4, Si<=0.1) [RHS<=1.5]` | #22, #369, #374 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #237 `Na <- (Al<=0, Ca<=4, Mg<=0.3, Type<=0) [RHS<=1.5]` | #23, #32, #33, #34, #38, #321, #379, #380, #381 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #24 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #108, #110, #377 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #25, #96, #98 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #26 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #375, #376 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #28, #196, #197, #382 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #36, #88, #89, #94, #147, #308, #364 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #167 `Na <- (Al<=0.9, Ca<=1, ID<=15, Mg<=0.3, Si<=0.7) [RHS<=1.5]` | #39, #43, #270 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #44 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8, Type<=0) [RHS<=1.5]` | #40, #42, #136, #138, #140, #269, #278 | sbilanciata × 7 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #137, #199, #266 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #256 `Na <- (Ca<=1, ID<=6, K<=0.4, Mg<=0.3, Si<=1) [RHS<=1.5]` | #46, #173, #273, #285 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #141 `Na <- (Al<=0.9, Ca<=1, ID<=9, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.5]` | #51 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #104, #338, #373 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #219 `Na <- (ID<=15, K<=0, Si<=0.1) [RHS<=1.5]` | #54 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #222 `Na <- (ID<=1, K<=0, Si<=1.1) [RHS<=1.5]` | #55, #83, #300 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #320 `Na <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #61 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #68, #115 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #71 `Na <- (Al<=0.4, Ca<=2, Mg<=0.7, Si<=0.4, Type<=0) [RHS<=1.5]` | #111, #112, #113, #114 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #205 `Na <- (Al<=0.9, Ca<=0, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #84, #86, #90, #97, #116, #119, #122, #126, #129, #143, #154, #171, #181, #187, #190, #194, #208, #212, #229, #233, #299, #303, #305, #311, #316, #360 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1.5 | #206 `Na <- (Al<=0.4, Ca<=0, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #85, #106, #117, #120, #123, #127, #130, #144, #155, #179, #182, #188, #191, #195, #209, #215, #238, #306, #312, #361, #366 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #99, #337 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #100 `Na <- (Al<=0.9, ID<=15, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1.5]` | #102, #157, #265, #267 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #101, #166, #214, #242, #243, #291 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #348 `Na <- (Al<=0.7, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #103, #131, #329, #358, #370 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #302 `Na <- (Al<=0.9, Ca<=0, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #109, #124 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #132 `Na <- (Al<=0.7, Fe<=0, ID<=7, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #152 `Na <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0.3, Si<=0.9) [RHS<=1.5]` | #133, #135, #153, #277 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #169 `Na <- (Al<=0.2, Ca<=2, ID<=15, Mg<=0.2, Si<=0.9) [RHS<=1.5]` | #134 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #139, #172, #176, #203, #257, #272 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #148 `Na <- (Ca<=1, Fe<=0, ID<=4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #228 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #151, #274, #284 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #159, #162, #276 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #160 `Na <- (Al<=0.3, Ca<=2, ID<=13, Mg<=0.7, Si<=0.4) [RHS<=1.5]` | #161, #264 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #177, #204, #245, #247, #249, #250 | condizione ridondante × 7 |
| RHS=Na, soglia 1.5 | #165 `Na <- (Al<=0.7, Ca<=2, ID<=13, Mg<=0.3, Si<=0.6) [RHS<=1.5]` | #164, #170 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #175, #253 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #178, #258, #259, #286 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #248 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.5]` | #183, #200, #254, #268 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #218 `Na <- (ID<=7, K<=0.5, Si<=0.1) [RHS<=1.5]` | #185, #290, #292, #357 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #216 `Na <- (Ca<=0, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #240, #367 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #359 `Na <- (Al<=0, Ca<=0, Type<=0) [RHS<=1.5]` | #231, #234, #355, #362 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #340 `Na <- (Al<=0.9, ID<=11, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #241, #356 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #372 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #336 `Na <- (Al<=0.4, ID<=11, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #343 `Na <- (Al<=0.3, ID<=15, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #571 `Na <- (Ca<=0, ID<=2, K<=0.1) [RHS<=1.4]` | #384, #386, #387, #388, #389, #390, #391, #392, #394, #395, #398, #399, #400, #401, #402, #403, #404, #405, #406, #412, #413, #416, #417, #419, #420, #423, #424, #426, #428, #430, #431, #438, #452, #457, #458, #459, #462, #464, #465, #466, #467, #469, #478, #482, #484, #489, #491, #497, #498, #499, #500, #501, #502, #503, #504, #505, #506, #508, #509, #522, #574, #576, #578, #580, #582, #583, #590, #591, #593, #594, #595, #602, #605, #611, #615, #616, #620, #623, #637, #638, #639, #640, #646, #647, #648, #649, #650, #651, #652, #655, #658, #659, #660, #668, #670, #677, #679 | condizione ridondante × 96; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #385 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.5, Type<=1) [RHS<=1.4]` | #397, #483, #541, #610 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #471 `Na <- (Al<=0, ID<=15, Si<=0.4) [RHS<=1.4]` | #393, #396, #418, #422, #526, #548, #556, #621, #626, #642, #654, #681 | condizione ridondante × 12 |
| RHS=Na, soglia 1.4 | #496 `Na <- (Al<=0.9, Ca<=1, ID<=14, K<=0.3, Mg<=0.3, Si<=1) [RHS<=1.4]` | #407, #440, #442, #474 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #447 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0, Si<=1) [RHS<=1.4]` | #408 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #488 `Na <- (Al<=0.9, Ca<=1, ID<=15, K<=0.3, Mg<=1.5, Si<=0.7) [RHS<=1.4]` | #409, #410, #414, #476, #477, #487, #495 | sbilanciata × 7 |
| RHS=Na, soglia 1.4 | #411 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1.4]` | #486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #614 `Na <- (Al<=0.5, Ca<=2, ID<=10, Mg<=0, Si<=1) [RHS<=1.4]` | #415, #561 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #421 `Na <- (Al<=0, Si<=0.5, Type<=0) [RHS<=1.4]` | #468, #570, #598, #599, #600, #601, #665, #666, #686, #694, #702 | condizione ridondante × 11 |
| RHS=Na, soglia 1.4 | #472 `Na <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1.4]` | #425, #473, #549, #625, #627, #628, #629, #630, #636, #653, #656, #657, #682, #683, #684 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #565 `Na <- (Al<=0.6, Ca<=0, K<=0.3, Si<=0.1) [RHS<=1.4]` | #427, #435, #450, #520, #536, #692 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #429, #445, #463, #510 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #432, #553, #661 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #544 `Na <- (Al<=0.8, ID<=15, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=1.4]` | #433, #434, #437, #470, #490 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #644 `Na <- (Al<=0.8, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.4]` | #436 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #481 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.3, Mg<=0.3, Si<=1) [RHS<=1.4]` | #439, #475, #480 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #441, #453, #493 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #448 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #446, #449, #492, #494 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #461 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #454, #542, #554 | sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #545 `Na <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.4, Si<=0.2) [RHS<=1.4]` | #460, #485, #543, #555, #569 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #479, #547, #568, #618, #680 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #557 `Na <- (Al<=0, Ca<=0, ID<=13) [RHS<=1.4]` | #511, #515, #517, #521, #572, #592, #662, #678 | condizione ridondante × 8 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #575, #581, #690, #696, #703 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #513 `Na <- (Ca<=1, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #516 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=1, Type<=1) [RHS<=1.4]` | #551, #609 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #518 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #698 `Na <- (Al<=0.2, K<=0.4, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.4]` | #527, #529, #531, #535 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #532 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #579 `Na <- (Al<=0.9, Ca<=0, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #533, #539 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #550 `Na <- (Al<=0.8, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #558 `Na <- (Ca<=2, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.4]` | #645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #562, #563, #612, #613 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #573 `Na <- (Al<=0.8, Ca<=2, K<=0, Mg<=0) [RHS<=1.4]` | #669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #676 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #689, #695, #700 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #617, #619, #632, #634, #635 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #667 `Na <- (Al<=0.1, Ca<=5, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.4]` | #691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #688 `Na <- (Al<=0.2, K<=0, Mg<=0.7, Si<=1, Type<=0) [RHS<=1.4]` | #697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #704 `Na <- (Ca<=0, Mg<=0, Si<=0.1) [RHS<=1.3]` | #708, #711, #712, #714, #716, #727, #728, #729, #731, #734, #735, #740, #746, #751, #754, #756, #758, #760, #764, #767, #768, #769, #771, #772, #773, #777, #781, #795, #805, #810, #829, #854, #857, #858, #859, #860, #861, #864, #873, #876, #877, #878, #879, #880, #881, #884, #886, #887, #890, #891, #892, #893, #894, #896, #897, #898, #899, #900, #906, #910, #932, #940, #965, #982, #985, #998, #1003 | condizione ridondante × 67 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #872 `Na <- (Al<=0, Ca<=0, Si<=0.7, Type<=3) [RHS<=1.3]` | #709, #710, #713, #715, #717, #757, #759, #762, #791, #803, #806, #811, #846, #958, #973, #974, #1012 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #718, #719, #770, #783 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #720, #721, #722, #739, #749, #750 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Na, soglia 1.3 | #723 `Na <- (Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #784, #787 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #947 `Na <- (Al<=0.8, Ca<=2, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #724, #851 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #743 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #726 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #797 `Na <- (ID<=14, Mg<=1.3, Si<=0) [RHS<=1.3]` | #732, #996 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #733 `Na <- (Al<=0, Si<=0.3, Type<=1) [RHS<=1.3]` | #802, #955, #995, #1006, #1007, #1008, #1026, #1027, #1032, #1033 | condizione ridondante × 10 |
| RHS=Na, soglia 1.3 | #736 `Na <- (Ca<=1, ID<=8, K<=0, Mg<=1.5, Si<=0.9) [RHS<=1.3]` | #745, #801, #832 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #738 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #836, #845 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #744, #849 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #747, #831, #850 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #842 `Na <- (Al<=0.7, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #748, #844 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #922 `Na <- (Ca<=1, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #753 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #914 `Na <- (Al<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=1.3]` | #761 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #915 `Na <- (Al<=0.1, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #763 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #765 `Na <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=1.3]` | #798, #853, #961, #968, #1018 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #945 `Na <- (Al<=0.5, Ca<=2, ID<=15, Mg<=0, Si<=0.8) [RHS<=1.3]` | #774 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #776, #780 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #779, #825, #826, #827, #869 | condizione ridondante × 5 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #785, #800, #839, #848, #870 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #841 `Na <- (Al<=0.2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #786 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #978 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #871 `Na <- (Al<=0, Ca<=0, Si<=1.2, Type<=0) [RHS<=1.3]` | #789, #793, #794, #804, #807, #816, #843, #919, #964, #994, #1034 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #882, #889, #901, #1015, #1029, #1039 | condizione ridondante × 7 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #792 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #823 `Na <- (Al<=0.4, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.4, Type<=0) [RHS<=1.3]` | #812, #822 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #817 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.3]` | #813, #815, #818 | sbilanciata × 3 |
| RHS=Na, soglia 1.3 | #1010 `Na <- (Al<=0.2, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #814, #820, #821 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #824 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #867 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #975 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.1) [RHS<=1.3]` | #828, #833 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #835, #939, #1004 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #921 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #852, #938, #954, #979, #980, #1005 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #903, #904, #959, #967, #969, #970, #1002, #1016, #1019 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #863 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.7) [RHS<=1.3]` | #925, #971 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #865 `Na <- (Al<=0, ID<=5, K<=0.3, Mg<=1.5, Si<=1.1, Type<=1) [RHS<=1.3]` | #866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #885 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=0.3) [RHS<=1.3]` | #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #918 `Na <- (Al<=0, Mg<=0, Si<=1.5, Type<=0) [RHS<=1.3]` | #888, #963, #987 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #907 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #923, #933, #944, #972, #983, #986, #1000 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #908 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1.3]` | #931, #934, #948, #981, #984, #997, #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #992, #1009, #1011, #1020, #1025, #1028 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #917 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.3]` | #912, #956 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #920 `Na <- (Al<=0, Mg<=0.1, Si<=1, Type<=1) [RHS<=1.3]` | #1021 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #927 `Na <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1.3]` | #991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #936 `Na <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1.3]` | #1017 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #941 `Na <- (Al<=0.4, Ca<=2, ID<=14, Mg<=0, Si<=1) [RHS<=1.3]` | #942, #943 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #952 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.3) [RHS<=1.3]` | #946 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #957 `Na <- (Al<=0.1, Ca<=4, K<=0, Si<=0.8, Type<=1) [RHS<=1.3]` | #1023, #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1022, #1036 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1047 `Na <- (Al<=0, K<=0, Si<=0.4) [RHS<=1.2]` | #1042, #1044, #1045, #1046, #1051, #1055, #1059, #1061, #1063, #1071, #1081, #1083, #1093, #1095, #1097, #1103, #1110, #1125, #1132, #1146, #1174, #1177, #1198, #1214, #1230, #1237, #1240, #1264, #1265, #1279, #1282, #1284, #1286, #1309 | condizione ridondante × 34 |
| RHS=Na, soglia 1.2 | #1301 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #1043, #1089 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1122 `Na <- (Al<=0, ID<=3, Si<=1.5) [RHS<=1.2]` | #1048, #1049, #1054, #1056, #1060, #1062, #1070, #1080, #1082, #1092, #1094, #1096, #1102, #1109, #1114, #1131, #1133, #1139, #1153, #1165, #1170, #1172, #1176, #1196, #1204, #1207, #1212, #1216, #1217, #1226, #1227, #1234, #1239, #1247, #1251, #1253, #1263, #1278, #1280, #1287, #1288, #1290, #1291 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1121 `Na <- (Al<=0, ID<=15, Si<=0.3) [RHS<=1.2]` | #1050, #1052, #1053, #1066, #1067, #1155, #1163, #1190, #1297 | condizione ridondante × 9 |
| RHS=Na, soglia 1.2 | #1271 `Na <- (Al<=0, ID<=15, Mg<=0.3, Si<=1) [RHS<=1.2]` | #1057, #1058, #1068, #1154, #1160, #1189, #1289, #1342 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064, #1101 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1232 `Na <- (Ca<=2, ID<=2, Mg<=0, Si<=1) [RHS<=1.2]` | #1065, #1258, #1262 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1276 `Na <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1069, #1191, #1231, #1244, #1257, #1344, #1345 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1130, #1147, #1166, #1188, #1293 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1073 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1098, #1156, #1183, #1298 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1074 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1311, #1312 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1091, #1182, #1306, #1332 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1185, #1307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1171 `Na <- (Al<=0, Ca<=4, ID<=3) [RHS<=1.2]` | #1079, #1086, #1108, #1113, #1116, #1129, #1150, #1158, #1167, #1175, #1179, #1203, #1206, #1233, #1238, #1250, #1252, #1256, #1296, #1316, #1323, #1324, #1326, #1327, #1328, #1346, #1352 | condizione ridondante × 27 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1085, #1088, #1105, #1118, #1119, #1148, #1168, #1330, #1331 | condizione ridondante × 9 |
| RHS=Na, soglia 1.2 | #1194 `Na <- (Al<=0, Ca<=0, Si<=0.8, Type<=0) [RHS<=1.2]` | #1090, #1112, #1115, #1135, #1149, #1159, #1202, #1221, #1242, #1303, #1334 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1099, #1107, #1228, #1254, #1261 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1104, #1157 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1106 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1245, #1356 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111, #1223 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1193 `Na <- (Al<=0, Ca<=0, Si<=0.4, Type<=3) [RHS<=1.2]` | #1124, #1126, #1137, #1151, #1152, #1205, #1314, #1348 | condizione ridondante × 8 |
| RHS=Na, soglia 1.2 | #1162 `Na <- (Al<=0.2, ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1127, #1128 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1134 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.5) [RHS<=1.2]` | #1145, #1164 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1199, #1318, #1320, #1353 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1144 `Na <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.2]` | #1169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1274 `Na <- (Al<=0, ID<=13, Mg<=0.3, Si<=1.5) [RHS<=1.2]` | #1161, #1283, #1300 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1173, #1213, #1243, #1260, #1343 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1220 `Na <- (Al<=0, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=1.2]` | #1192, #1224, #1317, #1333, #1336, #1340, #1347, #1349, #1350, #1351, #1355 | condizione ridondante × 6; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1208 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1241 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #1215 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1222 `Na <- (Al<=0, Mg<=0.1, Si<=0.6, Type<=1) [RHS<=1.2]` | #1329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1225 `Na <- (Ca<=1, ID<=3, Mg<=0, Si<=1) [RHS<=1.2]` | #1248 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1266 `Na <- (Al<=0.2, ID<=15, Mg<=0, Si<=0.4) [RHS<=1.2]` | #1249, #1272 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1281 `Na <- (Al<=0.1, Ca<=4, ID<=3, K<=0) [RHS<=1.2]` | #1285, #1302, #1304, #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.2 | #1292 `Na <- (Al<=0, Ca<=4, ID<=13, Mg<=0.3) [RHS<=1.2]` | #1305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1335 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #1315 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1337 `Na <- (Al<=0.3, K<=0.1, Si<=0, Type<=1) [RHS<=1.2]` | #1322 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1357 `Na <- (ID<=15, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1360, #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1361, #1363, #1421, #1422, #1423, #1442, #1459, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1359, #1413, #1448 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #1377 `Na <- (Al<=0, K<=0, Si<=0.1) [RHS<=1.1]` | #1362, #1370, #1372, #1383, #1384, #1387, #1394, #1399, #1400, #1401, #1404, #1405, #1412, #1416, #1417, #1418, #1419, #1424, #1425, #1450, #1452, #1453, #1466, #1467, #1468, #1476 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1364, #1407, #1443, #1454 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1366 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #1391, #1403, #1435, #1470, #1473, #1474 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1368, #1375, #1376, #1379, #1382, #1392, #1458, #1472 | condizione ridondante × 8 |
| RHS=Na, soglia 1.1 | #1447 `Na <- (Al<=0.5, ID<=9, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1369, #1409, #1446 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #1371 `Na <- (Ca<=1, ID<=14, K<=0, Si<=0.1) [RHS<=1.1]` | #1411, #1444 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1380 `Na <- (ID<=15, K<=0.4, Si<=0) [RHS<=1.1]` | #1393, #1397, #1426, #1430, #1445, #1478, #1480, #1482, #1483 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1386 `Na <- (Al<=0, Ba<=0, Ca<=1, Si<=0.1) [RHS<=1.1]` | #1402, #1456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1429, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1451 `Na <- (Al<=0.5, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.1]` | #1410, #1449 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1471 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1437, #1440, #1484, #1485, #1486 | condizione ridondante × 6 |
| RHS=Na, soglia 1.1 | #1469 `Na <- (Ca<=3, ID<=1, K<=0, Mg<=0) [RHS<=1.1]` | #1487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1490, #1518, #1520 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1537 `Na <- (Al<=0.6, ID<=14, K<=0, Si<=0.1) [RHS<=1]` | #1491, #1497, #1531, #1533 | condizione ridondante × 4 |
| RHS=Na, soglia 1 | #1525 `Na <- (ID<=15, K<=0.2, Mg<=1.5, Si<=0) [RHS<=1]` | #1494, #1529, #1530, #1536, #1539, #1547 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Na, soglia 1 | #1501 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #1495, #1496, #1502, #1514, #1515, #1522, #1538, #1541 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1 | #1524 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #1498, #1510, #1516, #1519, #1523, #1526, #1528, #1532, #1543, #1544, #1545, #1546 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1499, #1513, #1521, #1534 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1500 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1504 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #1511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1548, #1549, #1551, #1552, #1554, #1558, #1567, #1587, #1601, #1604 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #1556 `Na <- (Al<=0.7, ID<=7, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1560, #1564, #1584, #1585 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1576 `Na <- (ID<=7, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #1557, #1566, #1577, #1581, #1582, #1599, #1600, #1602, #1606, #1610 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1578 `Na <- (Al<=0.1, ID<=14, Mg<=1.3, Si<=0.1) [RHS<=0.9]` | #1559, #1569, #1572, #1579, #1592, #1608 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1568, #1590, #1591, #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #1597 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #1580 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1594 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1611 `Na <- (Al<=0.3, K<=0, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=0.9]` | #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1640 `Na <- (ID<=2, K<=0.2, Mg<=0, Si<=0.1) [RHS<=0.8]` | #1613, #1637, #1641, #1648 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1615 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=0.8]` | #1619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1621 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #1631, #1646 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.8 | #1625 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #1656, #1660 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1650 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #1657, #1661 | condizione ridondante × 2 |
| RHS=Na, soglia 0.7 | #1677 `Na <- (Al<=0, K<=0.1, Mg<=0, Si<=0.1) [RHS<=0.7]` | #1662, #1666, #1671, #1674, #1675, #1682, #1684, #1687, #1696, #1699 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1670 `Na <- (Al<=0.1, ID<=5, Si<=0.1, Type<=0) [RHS<=0.7]` | #1679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1690 `Na <- (Al<=0, ID<=14, Si<=0.1) [RHS<=0.7]` | #1680, #1685 | condizione ridondante × 2 |
| RHS=Na, soglia 0.7 | #1681 `Na <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=0) [RHS<=0.7]` | #1686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #1750 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #1700, #1701, #1703, #1709, #1715, #1718, #1722, #1723, #1727, #1730, #1733, #1735, #1738, #1740, #1743, #1744, #1752, #1753, #1755, #1756, #1758, #1759 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #1741 `Na <- (Al<=0.1, ID<=12, K<=0.1, Si<=0) [RHS<=0.6]` | #1705, #1706, #1707 | condizione ridondante × 3 |
| RHS=Na, soglia 0.6 | #1710 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.6]` | #1711, #1717 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #1719 `Na <- (Ca<=2, ID<=2, K<=0, Si<=0.1) [RHS<=0.6]` | #1726, #1746 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.5 | #1784 `Na <- (Al<=0, ID<=7, K<=0, Si<=0.1) [RHS<=0.5]` | #1760, #1761, #1762, #1763, #1764, #1766, #1767, #1768, #1769, #1770, #1772, #1773, #1774, #1775, #1776, #1777, #1778, #1779, #1781, #1785, #1789, #1790, #1791, #1793, #1794, #1795, #1796 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.4 | #1803 `Na <- (Al<=0.1, ID<=1, Mg<=0.1, Si<=0.1) [RHS<=0.4]` | #1798 | condizione ridondante × 1 |
| RHS=Na, soglia 0.3 | #1822 `Na <- (Al<=0, ID<=1, Si<=0.1) [RHS<=0.3]` | #1808, #1809, #1810, #1812, #1813, #1815, #1818 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.5 | #2125 `Mg <- (Al<=0.1, ID<=5, K<=0.1, Si<=0.2) [RHS<=1.5]` | #1826, #1855, #1869, #1885, #1887, #1890, #1893, #2024, #2025, #2071, #2102 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #1829, #1860, #2052, #2127 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1831, #1833, #1834, #2027, #2029, #2107, #2115, #2144 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1832, #1952, #1965, #1972, #1994, #2030, #2082, #2088, #2095 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.5 | #1999 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.1, Type<=5) [RHS<=1.5]` | #1835 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1836 `Mg <- (Al<=0.1, Ba<=0, K<=0, Si<=0.2, Type<=0) [RHS<=1.5]` | #1841, #1874 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1837 `Mg <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.2, Type<=5) [RHS<=1.5]` | #1845, #1977, #1981, #2022, #2031, #2057, #2077, #2078, #2079, #2080, #2081, #2085, #2089, #2090, #2091, #2096 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1848 `Mg <- (Al<=0, K<=0, Na<=0.9, Type<=2) [RHS<=1.5]` | #1838, #1842, #1878, #1882, #2026, #2033, #2036, #2073, #2074, #2099 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1840 `Mg <- (Al<=0.2, Ba<=0, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #2084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2068 `Mg <- (Al<=0.1, ID<=3, Si<=0.2) [RHS<=1.5]` | #1843, #1859, #1914, #2006 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #2004 `Mg <- (Al<=0.4, ID<=2, K<=0) [RHS<=1.5]` | #1858, #2047, #2119, #2123 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1861 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #2002 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2041 `Mg <- (Al<=0, ID<=9, K<=0.2, Na<=0.8) [RHS<=1.5]` | #1863, #2003, #2010, #2128, #2129, #2131 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1873 `Mg <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.2, Type<=1) [RHS<=1.5]` | #1879, #2075 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #1953, #1959, #2086, #2087, #2138 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1899, #1958, #1966, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1900 `Mg <- (Al<=0.8, Ca<=1, Na<=0.4, Si<=0) [RHS<=1.5]` | #1901, #2000 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1902 `Mg <- (Al<=0.7, Ca<=0, Na<=0.5, Si<=0.1) [RHS<=1.5]` | #1904, #1905, #1950, #1960, #1987, #1997 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1906 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.3) [RHS<=1.5]` | #1971 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1915, #2069 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1916 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1940, #2009, #2012, #2100, #2103 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1929 `Mg <- (Al<=0.5, Ca<=1, ID<=3, Na<=0.5, Si<=1) [RHS<=1.5]` | #1918, #1926 | sbilanciata × 2 |
| RHS=Mg, soglia 1.5 | #1919 `Mg <- (Al<=0.8, Ca<=1, ID<=13, Na<=0.8, Si<=0) [RHS<=1.5]` | #1945, #2098, #2104 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1928 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1927, #1932, #1943 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #1930, #2017 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1938 `Mg <- (Ca<=1, ID<=3, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #1939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1941 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, ID<=14, Na<=0.6, Si<=1.1) [RHS<=1.5]` | #2072 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1942 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, ID<=6, Na<=0.9, Si<=0.2) [RHS<=1.5]` | #1944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1946 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.5]` | #1957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1951 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.4, Si<=0.3) [RHS<=1.5]` | #1993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1956 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1954, #1984, #2058 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1955 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1, Si<=0) [RHS<=1.5]` | #2139 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1961 `Mg <- (Al<=0.4, Na<=0, Si<=0.3, Type<=1) [RHS<=1.5]` | #1992 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1962 `Mg <- (Al<=0.1, Na<=0, Si<=1.5, Type<=1) [RHS<=1.5]` | #1996, #2143 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1963 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1976, #1983, #2083, #2134 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2023 `Mg <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1.5]` | #1988, #1990, #2028, #2054, #2114, #2142 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.5 | #1989 `Mg <- (Al<=0.5, Ca<=2, Na<=0, Si<=0.8, Type<=2) [RHS<=1.5]` | #2055, #2056, #2059, #2106 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1991 `Mg <- (Al<=1, Ca<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1.5]` | #2093 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2016 `Mg <- (Al<=0.9, Ca<=2, ID<=2, Na<=0.7) [RHS<=1.5]` | #2014, #2070 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2021 `Mg <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Na<=0.5, Si<=0) [RHS<=1.5]` | #2146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2040 `Mg <- (Al<=0, ID<=10, K<=0.1, Na<=1.1) [RHS<=1.5]` | #2042, #2060 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2043 `Mg <- (Al<=0, ID<=7, K<=0.2, Na<=1.5) [RHS<=1.5]` | #2130 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2045 `Mg <- (Al<=0.1, ID<=3, K<=0.2, Na<=0.5) [RHS<=1.5]` | #2062 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2046 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #2063, #2064 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2076 `Mg <- (Al<=0.6, Ba<=0, Ca<=2, Fe<=0, Na<=0, Type<=0) [RHS<=1.5]` | #2108 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2101 `Mg <- (Al<=1, Ba<=0, Ca<=1, ID<=4, Si<=0.1) [RHS<=1.5]` | #2116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2109 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=3) [RHS<=1.5]` | #2137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2148 `Mg <- (Al<=0.3, ID<=2, K<=0.1, Si<=0.8, Type<=0) [RHS<=1.4]` | #2252, #2284 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2270 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Si<=0, Type<=0) [RHS<=1.4]` | #2149 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2150 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1.3, Si<=0, Type<=3) [RHS<=1.4]` | #2263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2154 `Mg <- (Al<=0, Ca<=2, K<=0.3, Na<=0.4, Type<=0) [RHS<=1.4]` | #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2155 `Mg <- (Al<=0, Ca<=2, K<=0.1, Na<=0.2, Type<=2) [RHS<=1.4]` | #2172, #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2268 `Mg <- (Al<=0.5, Ba<=0, Ca<=1, ID<=15, Si<=0) [RHS<=1.4]` | #2156 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2159 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #2238 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2160 `Mg <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1.4]` | #2201, #2285, #2287 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2161 `Mg <- (Al<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.4]` | #2190, #2257 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2260 `Mg <- (Al<=0, ID<=5, Si<=0.5) [RHS<=1.4]` | #2165, #2174, #2181, #2225, #2234, #2281, #2282 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2166 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2280 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Si<=0.8) [RHS<=1.4]` | #2167, #2168, #2244 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2247 `Mg <- (Al<=0, ID<=15, K<=0.1, Na<=0.4) [RHS<=1.4]` | #2171 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2177, #2261 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2243 `Mg <- (Al<=0, ID<=10, K<=0.1, Na<=0.5) [RHS<=1.4]` | #2179, #2180, #2254, #2255 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2183 `Mg <- (Al<=0.1, Ca<=0, ID<=14, Na<=1, Si<=1.1) [RHS<=1.4]` | #2186, #2187, #2250 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2188 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2194 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2210, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2195 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1.4]` | #2204, #2206, #2291, #2293 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.4 | #2275 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.4]` | #2199 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2205 `Mg <- (Al<=1, Ca<=0, K<=0.2, Na<=0.1, Si<=0.6) [RHS<=1.4]` | #2267, #2294 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2216 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2217 `Mg <- (Al<=0, ID<=5, Na<=1.5, Si<=1.1) [RHS<=1.4]` | #2219, #2220, #2224, #2242, #2245, #2246, #2283 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2226 `Mg <- (Al<=0, ID<=14, Na<=0.4, Si<=1.1, Type<=1) [RHS<=1.4]` | #2227, #2286 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2481, #2494 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2358 `Mg <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0) [RHS<=1.3]` | #2300, #2465 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2440 `Mg <- (Al<=0.2, Ca<=1, K<=0.4, Na<=0.6, Si<=0) [RHS<=1.3]` | #2301, #2513, #2626 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2302 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1.3, Si<=0, Type<=2) [RHS<=1.3]` | #2514, #2516 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2600 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.4, Type<=3) [RHS<=1.3]` | #2304, #2562, #2564, #2571 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2352 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.3]` | #2305, #2409, #2436, #2568, #2572 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.3 | #2407 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.3]` | #2306 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2312 `Mg <- (Al<=0.3, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=1.3]` | #2307, #2308, #2309, #2453, #2518, #2519, #2604 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2310 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1.3]` | #2333, #2405, #2477, #2560, #2561, #2567 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2317 `Mg <- (Al<=0.1, Na<=0, Type<=0) [RHS<=1.3]` | #2359 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2319 `Mg <- (Al<=0, K<=0, Na<=0.4, Type<=2) [RHS<=1.3]` | #2318, #2594 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2444, #2538, #2541 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2597 `Mg <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1) [RHS<=1.3]` | #2324, #2328, #2336, #2339, #2545 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.3 | #2530 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2326, #2446 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2330, #2396, #2479, #2493, #2503, #2611 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2348 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=0.5) [RHS<=1.3]` | #2332, #2355, #2361, #2365, #2366, #2413, #2421, #2422, #2423, #2424, #2464, #2468, #2469, #2475, #2607 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2334 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.3, Type<=1) [RHS<=1.3]` | #2433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2350 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #2431, #2573, #2627 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2598 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.2) [RHS<=1.3]` | #2353, #2410, #2437, #2461 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2356 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.2) [RHS<=1.3]` | #2357, #2406, #2411, #2447, #2458 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2360 `Mg <- (Al<=0.4, Ca<=0, Na<=0.5, Si<=0.2) [RHS<=1.3]` | #2474, #2499, #2575, #2582 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2363 `Mg <- (Al<=0.5, Ca<=2, Na<=0, Si<=0.1) [RHS<=1.3]` | #2439 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2377 `Mg <- (Al<=0.2, Ca<=1, ID<=9, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2389 `Mg <- (Al<=0.5, Ca<=1, ID<=3, Na<=0.4, Si<=1) [RHS<=1.3]` | #2383, #2385 | sbilanciata × 2 |
| RHS=Mg, soglia 1.3 | #2398 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=1.3]` | #2384 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2386 `Mg <- (Al<=0.4, Ca<=1, ID<=5, Na<=0.1, Si<=1) [RHS<=1.3]` | #2550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2495 `Mg <- (Al<=0.3, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1.3]` | #2391, #2590 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2535 `Mg <- (Al<=0.1, ID<=4, K<=0.2, Na<=0.2) [RHS<=1.3]` | #2393, #2496, #2551 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2486, #2507 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2412 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.2) [RHS<=1.3]` | #2467, #2539, #2576, #2583 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2420 `Mg <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1.3]` | #2463, #2470, #2478 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2546 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2434 `Mg <- (Al<=0.8, Ca<=1, K<=0.2, Na<=0.4, Si<=0) [RHS<=1.3]` | #2435, #2540 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2438 `Mg <- (Al<=0, Ca<=1, K<=0.4, Na<=0.4, Si<=1.1) [RHS<=1.3]` | #2445, #2462 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2615 `Mg <- (Ca<=4, Fe<=0, ID<=1, Na<=0.9) [RHS<=1.3]` | #2455, #2536 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2459 `Mg <- (Al<=0.5, Ca<=1, Na<=0, Si<=0.8, Type<=3) [RHS<=1.3]` | #2547 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2520 `Mg <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=1.3]` | #2472, #2473, #2517, #2605 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2480, #2485, #2557, #2612 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2487 `Mg <- (Al<=0.5, ID<=1, Na<=1.5, Si<=0.9) [RHS<=1.3]` | #2610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2508 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1.3]` | #2515, #2543 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2549 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Si<=0.8, Type<=3) [RHS<=1.3]` | #2566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2678 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.4, Type<=4) [RHS<=1.2]` | #2633 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2635, #2680, #2684, #2685 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2679 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0, Type<=2) [RHS<=1.2]` | #2636, #2692, #2714 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2648 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #2637, #2708, #2713, #2719 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.2 | #2646 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #2638, #2693, #2747 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2640 `Mg <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.1, Type<=5) [RHS<=1.2]` | #2674, #2675, #2676, #2698, #2724 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2738 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2) [RHS<=1.2]` | #2642, #2665, #2686, #2687, #2688, #2690, #2691, #2725, #2726, #2729, #2730 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.2 | #2655 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.3) [RHS<=1.2]` | #2643, #2645, #2666, #2667, #2668, #2683, #2711, #2721, #2723, #2727, #2728, #2731, #2732, #2733, #2734, #2735, #2737, #2742, #2744 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2739 `Mg <- (Al<=0.1, Ca<=0, K<=0.3, Na<=0.4) [RHS<=1.2]` | #2644, #2660 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2656 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #2677 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2657 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=1) [RHS<=1.2]` | #2736 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2659 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, Na<=1.3, Si<=0.8) [RHS<=1.2]` | #2712, #2720 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2681 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #2702, #2710 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2700 `Mg <- (Al<=0.8, Ca<=1, K<=0.2, Na<=0.4, Si<=0, Type<=2) [RHS<=1.2]` | #2701, #2706 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2741 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=0) [RHS<=1.2]` | #2716, #2717 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2748 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, Na<=1.3, Si<=0.8, Type<=2) [RHS<=1.1]` | #2831, #2857 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2764 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #2749, #2789, #2818, #2833 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.1 | #2797 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=1, Type<=4) [RHS<=1.1]` | #2750, #2800, #2823 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2751 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1.1]` | #2832 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2795 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.4, Type<=2) [RHS<=1.1]` | #2752, #2847 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2783 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.7, Si<=0.5) [RHS<=1.1]` | #2753, #2784, #2786, #2814, #2822 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2882 `Mg <- (ID<=13, Na<=0.2, Si<=0) [RHS<=1.1]` | #2756, #2774, #2782, #2810 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.1 | #2762 `Mg <- (Al<=0.1, Ca<=0, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #2785, #2796, #2801, #2820, #2835, #2870 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2763 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #2799, #2803, #2869 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2766 `Mg <- (Al<=0.5, Ca<=0, ID<=15, Na<=0.6, Si<=1.1) [RHS<=1.1]` | #2767, #2776, #2777, #2778, #2781, #2845, #2846, #2855, #2864 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2768 `Mg <- (Al<=0.9, Ca<=2, ID<=2, Na<=0.7, Si<=0.5) [RHS<=1.1]` | #2850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2775 `Mg <- (Ca<=4, ID<=2, Na<=0.2, Si<=1.1) [RHS<=1.1]` | #2812, #2815 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2793, #2852 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2805 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #2807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2817 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.3, Type<=4) [RHS<=1.1]` | #2827, #2828, #2830 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2824 `Mg <- (ID<=2, K<=0.3, Si<=0.1) [RHS<=1.1]` | #2853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2966 `Mg <- (Al<=0.8, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=1]` | #2888, #2891 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2894 `Mg <- (Al<=0.4, Ca<=0, Fe<=0, Na<=0) [RHS<=1]` | #2889, #2915, #2917, #2918, #2920, #2939, #2969, #2973, #3095, #3106, #3107 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1 | #2919 `Mg <- (Al<=0.2, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1]` | #2890, #2892, #2896, #2941, #2946, #2956, #2970, #2983, #2988, #2996, #3001, #3010, #3040, #3044, #3061, #3071, #3073, #3112 | condizione ridondante × 18 |
| RHS=Mg, soglia 1 | #2902 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2, Type<=4) [RHS<=1]` | #2904, #2958, #2991, #3006, #3007, #3008, #3033, #3034, #3039, #3043 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2903 `Mg <- (Al<=0.1, Ca<=0, K<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #2998, #3004, #3037, #3048, #3049 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #2909 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #3022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3021 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #2910, #3019, #3054 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1 | #2922 `Mg <- (Al<=0.5, Ca<=0, ID<=13, Na<=0.6, Si<=1.1) [RHS<=1]` | #2923, #2924, #2927, #2936, #2937, #3024, #3026, #3028, #3053, #3083, #3094, #3102 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2933, #2978, #2994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2953 `Mg <- (Al<=0.9, Ca<=0, K<=0.2, Na<=0.1, Si<=0.7) [RHS<=1]` | #3032, #3042, #3045, #3047 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #3099 `Mg <- (Ca<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #2971, #2986, #2990, #2997, #3009, #3038, #3041, #3050, #3069, #3072 | condizione ridondante × 10 |
| RHS=Mg, soglia 1 | #3100 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #2972 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2974 `Mg <- (Al<=0, ID<=3) [RHS<=1]` | #2976, #3023, #3059 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2975 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #3093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #2981, #2993, #3055 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2995 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3070 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=1]` | #3005 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3017 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4) [RHS<=1]` | #3018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3058 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #3108 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3197 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.2) [RHS<=0.9]` | #3123, #3268, #3269, #3270, #3274, #3275, #3280, #3282, #3286, #3325, #3327, #3351, #3352, #3353, #3354, #3356, #3389, #3398, #3431, #3432, #3434, #3435, #3436, #3438, #3443, #3444, #3445, #3448, #3450, #3452, #3491, #3493, #3498, #3500 | condizione ridondante × 34 |
| RHS=Mg, soglia 0.9 | #3299 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3124 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3264 `Mg <- (Al<=0, Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #3125, #3293, #3303, #3466 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #3362 `Mg <- (Al<=0.2, Ca<=0, Na<=0) [RHS<=0.9]` | #3127, #3200, #3259, #3296, #3468, #3488, #3489 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.9 | #3131 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #3294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3134 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3365 `Mg <- (Al<=0, ID<=15, K<=0, Na<=1) [RHS<=0.9]` | #3140, #3189, #3261, #3478 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #3144 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3172, #3181, #3364 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3363 `Mg <- (Al<=0.2, ID<=14, K<=0, Na<=0.1) [RHS<=0.9]` | #3148, #3161, #3167, #3173, #3178, #3307, #3367, #3409 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3408 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3149, #3404 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #3348 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #3150 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3151 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3169 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3210 `Mg <- (Al<=0, Ca<=1, ID<=15, Na<=1, Si<=1.1) [RHS<=0.9]` | #3403, #3480 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3247 `Mg <- (Ca<=0, ID<=12, Na<=0.2, Si<=1.1) [RHS<=0.9]` | #3212, #3213, #3214, #3220, #3248, #3251, #3255, #3346, #3369, #3370, #3371, #3376, #3402, #3412, #3413, #3416, #3418, #3419, #3456, #3463, #3479 | condizione ridondante × 21 |
| RHS=Mg, soglia 0.9 | #3246 `Mg <- (Ca<=1, ID<=15, Na<=0.3, Si<=0) [RHS<=0.9]` | #3218, #3225, #3226, #3229, #3231, #3253, #3257, #3458, #3503, #3504 | condizione ridondante × 10 |
| RHS=Mg, soglia 0.9 | #3244 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3228 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3230 `Mg <- (Al<=0, Ca<=1, ID<=14, Na<=1.5, Si<=1.1) [RHS<=0.9]` | #3406, #3407 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3232 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3236, #3237, #3238, #3460 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3459 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3496 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3234, #3322 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3243 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3239, #3313 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3320 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3240, #3311, #3314 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3323 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #3324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3433 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0.9]` | #3355 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3656 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3507, #3680, #3741 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3508 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #3525, #3561, #3580, #3584, #3679, #3716, #3721 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Mg, soglia 0.8 | #3526 `Mg <- (Al<=0.1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #3560, #3579 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3530 `Mg <- (Ca<=5, Fe<=0, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3654 `Mg <- (Ca<=0, ID<=12, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #3534, #3553, #3596, #3618, #3635, #3636, #3638, #3667 | condizione ridondante × 8 |
| RHS=Mg, soglia 0.8 | #3593 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #3558, #3616, #3646, #3722, #3747 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3651 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3591, #3647, #3674, #3717, #3743 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3624 `Mg <- (Al<=0.1, Ca<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #3694 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3724 `Mg <- (Ca<=0, Na<=0, Si<=0.1) [RHS<=0.8]` | #3627, #3629, #3648, #3649, #3683, #3709 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.8 | #3655 `Mg <- (Ca<=1, ID<=15, Na<=0.2, Si<=0) [RHS<=0.8]` | #3739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3761 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3762 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1) [RHS<=0.7]` | #3797 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3817, #3904 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3883 `Mg <- (Al<=0.1, Ca<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.7]` | #3768, #3769 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3792 `Mg <- (Al<=0.1, Ca<=0, ID<=15, K<=0.3, Na<=0.9) [RHS<=0.7]` | #3776, #3777, #3796, #3835, #3843 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3901 `Mg <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3811, #3905, #3916 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3812 `Mg <- (Al<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #3813, #3830, #3848, #3891 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3832 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.2) [RHS<=0.7]` | #3834, #3882 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3849 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3869, #3895 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3852 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3872 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #3858 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3888 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #3898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #3990 `Mg <- (Al<=0.2, Ca<=0, Na<=0, Si<=0.3) [RHS<=0.6]` | #4033 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4225 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #4061 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4143 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #4062, #4126, #4127, #4192 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4063, #4174, #4180, #4193, #4221 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #4067 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #4070, #4072 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #4069 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #4118, #4128 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #4112 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #4123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4211 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #4113, #4121, #4122, #4200, #4203 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #4175 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4218 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4264 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #4299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4271 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #4292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4288 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4280, #4289, #4305 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4332 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #4386, #4387, #4398 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4377, #4380, #4381 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4391 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #4341 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4415 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4354, #4373 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4378 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4396 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #4392 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4402 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #4395 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4399 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #4400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4416 `Mg <- (Al<=0.5, Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #4417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4490 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #4449 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4475 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #4461, #4462, #4473, #4474, #4478, #4500 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4692, #4709, #4721, #4737, #4764, #4785, #4786, #4788, #4791 | condizione ridondante × 9 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4595, #4597, #4598, #4621, #4622, #4710, #4711, #4716, #4740, #4753, #4754, #4756, #4766, #4798 | condizione ridondante × 14 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596, #4675, #4824 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4628 `Al <- (Ca<=1, ID<=15, K<=1.5, Mg<=1.5) [RHS<=1.5]` | #4599, #4799 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4767 `Al <- (ID<=2, K<=1.3, Na<=1.2) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4655, #4687, #4715, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4701, #4712, #4742, #4751, #4773, #4789 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4603, #4713, #4714 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4680, #4719, #4729, #4731, #4732, #4734, #4736, #4747, #4748, #4749, #4813 | condizione ridondante × 11 |
| RHS=Al, soglia 1.5 | #4694 `Al <- (Ba<=0, Na<=0.7, Si<=1.4, Type<=0) [RHS<=1.5]` | #4610, #4678 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4669 `Al <- (Ca<=0, K<=0.4, Type<=0) [RHS<=1.5]` | #4611, #4619, #4632, #4633, #4635, #4670, #4671, #4776, #4828 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4817 `Al <- (Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.5]` | #4612 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4792 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8) [RHS<=1.5]` | #4613, #4636, #4637 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4720, #4726 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4615, #4667 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4664, #4688 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4626 `Al <- (Ba<=0, Ca<=3, ID<=7, Mg<=1.5) [RHS<=1.5]` | #4618, #4624, #4695, #4752, #4755, #4816 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4730 `Al <- (Ca<=1, Mg<=1.5, Na<=1.5, Type<=1) [RHS<=1.5]` | #4623, #4682, #4683, #4814 | sbilanciata × 4 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4654, #4738, #4782 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4812 `Al <- (Ba<=0, Ca<=1, Si<=0.5, Type<=1) [RHS<=1.5]` | #4631, #4702, #4703, #4705, #4793, #4829 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4771 `Al <- (Ba<=1, Ca<=2, ID<=4) [RHS<=1.5]` | #4638, #4657, #4674, #4690, #4821 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4699 `Al <- (Na<=0.6, Si<=1.4, Type<=0) [RHS<=1.5]` | #4639, #4641, #4676, #4727, #4759, #4774 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4640 `Al <- (K<=0.4, Na<=1.5, Type<=0) [RHS<=1.5]` | #4741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4642 `Al <- (ID<=15, K<=0.5, Na<=1.5, Type<=0) [RHS<=1.5]` | #4661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4685 `Al <- (Ca<=4, ID<=15, Na<=0.7, Type<=0) [RHS<=1.5]` | #4643, #4672, #4684, #4696, #4770 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4648, #4689 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4823 `Al <- (Ca<=2, ID<=7, Na<=0.7) [RHS<=1.5]` | #4650, #4659, #4686, #4724, #4765, #4790, #4825 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4658 `Al <- (Ba<=0, Ca<=5, ID<=8, Na<=0.7) [RHS<=1.5]` | #4722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4784 `Al <- (Ca<=3, ID<=3, K<=1) [RHS<=1.5]` | #4662, #4772 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4761 `Al <- (Ba<=0, K<=0.5, Si<=1.5, Type<=0) [RHS<=1.5]` | #4677, #4807 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4728 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4691 `Al <- (Ba<=0, ID<=8, K<=0.5, Si<=1.5) [RHS<=1.5]` | #4723, #4819 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4797 `Al <- (Ca<=1, ID<=8, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4697 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4700 `Al <- (Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.5]` | #4818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4779 `Al <- (Ca<=0, Na<=0.5, Si<=1.5, Type<=3) [RHS<=1.5]` | #4704, #4809, #4815 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4725, #4794, #4800, #4808 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4735 `Al <- (Ca<=3, ID<=15, K<=1.5, Mg<=1.5, Type<=0) [RHS<=1.5]` | #4739, #4778 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4780 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4796 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #4830 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4831 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.6, Type<=3) [RHS<=1.4]` | #4833 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4866 `Al <- (Ca<=0, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=1.4]` | #4832, #4876, #4911, #4916, #4930 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4874 `Al <- (Ba<=0, Ca<=1, Na<=0.9, Si<=0.2, Type<=3) [RHS<=1.4]` | #4834 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4938 `Al <- (ID<=13, Na<=0.2, Si<=1.4) [RHS<=1.4]` | #4836, #4885, #4893, #4920, #4929 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4934 `Al <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4840, #4860 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4841, #4845, #4847, #4855, #4859, #4877, #4905, #4941 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4842, #4843, #4880, #4917, #4946, #4947 | condizione ridondante × 6 |
| RHS=Al, soglia 1.4 | #4863 `Al <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.4]` | #4844, #4921 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4856 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.8) [RHS<=1.4]` | #4846 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4849 `Al <- (Ca<=3, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.4]` | #4881, #4919 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4850 `Al <- (Ba<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4864, #4867, #4902, #4924, #4931 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4878, #4907, #4927 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4913 `Al <- (Ba<=0, Ca<=4, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4853, #4923, #4933 | sbilanciata × 3 |
| RHS=Al, soglia 1.4 | #4854 `Al <- (Ba<=0, K<=0.5, Na<=0.2, Si<=0.7) [RHS<=1.4]` | #4912, #4942, #4943 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4862 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0.1) [RHS<=1.4]` | #4925, #4932 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944, #4945 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4895 `Al <- (ID<=15, K<=1.5, Na<=0) [RHS<=1.4]` | #4935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4939 `Al <- (ID<=13, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #4896, #4936 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4903 `Al <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.4]` | #4922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5034 `Al <- (Ca<=0, Na<=0.3, Si<=1.5, Type<=3) [RHS<=1.3]` | #4956, #4957, #4962, #5005, #5068, #5077 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4958, #4992, #5026, #5053, #5075, #5081 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4985 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #4959, #5009, #5037, #5066, #5076 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961, #5008 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4991 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=0.3) [RHS<=1.3]` | #4966, #5007, #5042 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #4977 `Al <- (Ca<=2, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.3]` | #4967, #4988 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4969 `Al <- (Ba<=0, Ca<=1, Fe<=0, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #5043 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4972 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5046 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #4974, #5041, #5064 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5013 `Al <- (Ca<=2, K<=0.9, Na<=0, Type<=3) [RHS<=1.3]` | #4975, #4976, #4987, #5045, #5078, #5088, #5092 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #5031 `Al <- (Ca<=1, Na<=0.3, Si<=1.5, Type<=2) [RHS<=1.3]` | #4978, #4993, #5016, #5033, #5089 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4979, #4980, #5015, #5018, #5020 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #5002 `Al <- (Ba<=0, Na<=0, Si<=0.4) [RHS<=1.3]` | #4983, #5047, #5055 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5024, #5030, #5032, #5061 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4990 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0) [RHS<=1.3]` | #5065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #5082 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5003 `Al <- (Ba<=0, Ca<=0, Fe<=0, Si<=0.3, Type<=4) [RHS<=1.3]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5012 `Al <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #5017, #5090 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5091 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5038 `Al <- (Ca<=2, Na<=0, Si<=0.4, Type<=4) [RHS<=1.3]` | #5062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5048 `Al <- (Ca<=1, ID<=15, Si<=0.4) [RHS<=1.3]` | #5049, #5057 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5093 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #5117 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5094 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #5131, #5155 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5207, #5218, #5235 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5231 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5213 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5098 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5099 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5104, #5110, #5111, #5121, #5122, #5123, #5126, #5142, #5146, #5176, #5181, #5187, #5232 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 1.2 | #5100 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #5120, #5144 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5124, #5125, #5143 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5103, #5105, #5202 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5106, #5130, #5198 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5107 `Al <- (Ca<=1, Mg<=0.7, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5108, #5200 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5205 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #5112, #5172 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5219 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5159 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #5116, #5135, #5173, #5221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5247, #5249 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5248 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5217 `Al <- (Ca<=3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5127, #5174, #5199 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5129, #5134, #5157, #5190, #5238, #5241 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5132 `Al <- (Ba<=1, Ca<=3, ID<=15, Na<=0) [RHS<=1.2]` | #5189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5239 `Al <- (Ba<=0, ID<=15, Na<=0.2, Si<=1.5) [RHS<=1.2]` | #5133, #5191 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5153 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #5137, #5225, #5229 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5141 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5192, #5193 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5209 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5149, #5195 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5154, #5162, #5163, #5164, #5188, #5203, #5206, #5208 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5234 `Al <- (Ba<=0, Ca<=6, Si<=0.5, Type<=0) [RHS<=1.2]` | #5161, #5233 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5210 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5166 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5175 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.6, Type<=3) [RHS<=1.2]` | #5180 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5178 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #5184, #5226 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397, #5511 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5253, #5257, #5267, #5329, #5350, #5374, #5398, #5401, #5403, #5413, #5454, #5465, #5510, #5513 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5307 `Al <- (ID<=15, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5254, #5266, #5325, #5342, #5349 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5336, #5423 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5260 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #5299 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5262 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5261, #5283, #5387, #5389, #5405 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5384 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #5263, #5269, #5271, #5272, #5276, #5281, #5282, #5290, #5294, #5295, #5388, #5395, #5406, #5428, #5492, #5527 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5273, #5313, #5332, #5334, #5524 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5275, #5443, #5482, #5483, #5484, #5490 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5287 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #5362, #5365 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5288 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #5358, #5450 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5522 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5461 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5293, #5346, #5377, #5379, #5422, #5462 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5486, #5487, #5491, #5493 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5347 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.1]` | #5297 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5348 `Al <- (Ba<=0, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5298, #5420, #5429 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5368 `Al <- (Ba<=1, Mg<=0.3, Na<=0, Si<=0.2) [RHS<=1.1]` | #5300, #5497 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5409, #5417, #5426, #5432, #5449, #5478, #5481, #5499, #5502 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5473 `Al <- (Ca<=2, Na<=0.1, Type<=0) [RHS<=1.1]` | #5303, #5375, #5416, #5448, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5506 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5410 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5305, #5324, #5441, #5442, #5456, #5459, #5508 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5509 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.1]` | #5310, #5411 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5311 `Al <- (Ca<=1, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #5444, #5485 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5359, #5445 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5321, #5326, #5330, #5331, #5355, #5370, #5371, #5373, #5407, #5439, #5469, #5470 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Al, soglia 1.1 | #5327 `Al <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #5320, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5337, #5376, #5418, #5480, #5500 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5474 `Al <- (Ca<=0, Na<=0.3, Type<=0) [RHS<=1.1]` | #5338, #5380, #5385, #5393, #5396, #5424, #5523 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5341, #5399, #5412, #5460, #5467, #5489 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5505 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5357, #5363, #5419, #5421, #5452, #5453, #5475 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5378 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #5394 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5381 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #5386, #5392 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521, #5528 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5404 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5438 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5415, #5464, #5514, #5517 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5435 `Al <- (Ca<=0, Mg<=1.5, Si<=0.4, Type<=1) [RHS<=1.1]` | #5436, #5494, #5503, #5504 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5530 `Al <- (Ba<=1, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5800, #5808, #5819, #5842, #5871 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5531 `Al <- (Ba<=1, ID<=3, Mg<=1.5, Si<=0.4) [RHS<=1]` | #5600, #5685, #5818, #5841, #5862 | sbilanciata × 5 |
| RHS=Al, soglia 1 | #5532 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5653, #5723, #5843 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5865 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5534, #5547, #5612, #5651, #5652, #5695, #5696, #5719, #5731, #5769, #5770, #5789, #5790 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5536, #5603, #5650, #5683, #5692, #5710, #5857 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5537, #5604, #5613, #5656, #5712, #5718, #5784, #5867, #5869, #5885, #5891 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5538 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5637, #5640, #5655, #5780, #5786, #5893 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5733, #5763, #5806, #5848, #5852 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5825 `Al <- (Ba<=2, ID<=12, K<=0.5, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5619, #5665, #5673, #5674, #5681, #5682, #5797, #5798, #5801 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5542 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.3) [RHS<=1]` | #5546, #5578, #5614, #5620, #5621, #5736, #5836 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5641, #5687 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5860 `Al <- (Ca<=2, Na<=0, Si<=0.2) [RHS<=1]` | #5544, #5545, #5570, #5582, #5645, #5686 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #5754 `Al <- (ID<=12, K<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #5548, #5552, #5593 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5551, #5555, #5557, #5711, #5753 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5553 `Al <- (ID<=15, Na<=1, Si<=0, Type<=0) [RHS<=1]` | #5821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5781 `Al <- (ID<=8, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5554, #5717, #5755, #5823, #5890 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5716, #5750, #5812 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5580, #5587, #5772 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5839 `Al <- (Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #5566 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5850 `Al <- (Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5573, #5615, #5826 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5829 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5577 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #5705 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5594, #5689, #5691, #5727, #5761 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597, #5636, #5694, #5721, #5752 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5598 `Al <- (Ca<=1, ID<=13, K<=0, Si<=0.6) [RHS<=1]` | #5693, #5762 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5861 `Al <- (Ba<=1, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #5599, #5647, #5658, #5675, #5722, #5811, #5815, #5872 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5601, #5678, #5726, #5757, #5799 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5610, #5679, #5730, #5759 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5751 `Al <- (ID<=15, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #5617, #5677, #5796 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5864 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5635, #5664, #5863 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5639 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #5700, #5776, #5840 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648, #5813, #5814 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5817 `Al <- (ID<=7, K<=0.7, Na<=0.3, Si<=1) [RHS<=1]` | #5649, #5720, #5791 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5657 `Al <- (Ba<=0, ID<=15, Mg<=0.4, Na<=0.1, Si<=1.5) [RHS<=1]` | #5662, #5783, #5892 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5666, #5667, #5668, #5670, #5671, #5672, #5735, #5737, #5738, #5739, #5740, #5747, #5775, #5805, #5807, #5838, #5859, #5881 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5680 `Al <- (Ca<=1, ID<=12, K<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #5690, #5760 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5803, #5828, #5851 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5701 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #5849 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5782 `Al <- (ID<=6, Mg<=1.5, Si<=0.2) [RHS<=1]` | #5713 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5725 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #5728, #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5748 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.2, Type<=4) [RHS<=1]` | #5749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5870 `Al <- (Ba<=0, ID<=8, Na<=0.4, Si<=0.6) [RHS<=1]` | #5764 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5765, #5766, #5767, #5768, #5787, #5788 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #5779 `Al <- (K<=1.5, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #6075, #6149, #6326 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5895 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #6077, #6151, #6327 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6338 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #5896, #5937, #6060, #6180, #6310 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5898 `Al <- (ID<=2, Si<=0) [RHS<=0.9]` | #5926, #5927, #5938, #6011, #6043, #6127, #6128, #6146, #6204, #6207, #6248, #6305, #6307, #6308, #6336, #6378 | condizione ridondante × 16 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6065, #6071, #6137, #6259 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6134 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #5900 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5901 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #6067, #6253 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6376 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5903 `Al <- (ID<=15, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #5988, #6070, #6096, #6300 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5906 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #6126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5911 `Al <- (Ca<=2, ID<=13, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #5907, #6082, #6131, #6138, #6256, #6260, #6368 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #5909, #6125 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6271 `Al <- (ID<=7, K<=1.5, Na<=0) [RHS<=0.9]` | #5910, #6142, #6366 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #5942, #6323 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6348, #6350 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5987 `Al <- (Ba<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #5914, #5915, #5932 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #5916 `Al <- (Ca<=2, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.9]` | #5989, #6231 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5917, #5929, #5931, #5990, #6184, #6233 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5980 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5919 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #5978, #6031, #6192, #6195, #6196, #6294 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6001 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #5920, #5945, #5982, #6299 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6382 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #5925 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5935 `Al <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=0.9]` | #5934, #6053, #6055, #6061 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #5995, #5999, #6041, #6212, #6309, #6389 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6130 `Al <- (ID<=7, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #5939, #6161, #6226 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #5940, #6000 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5944 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #5966, #5971, #6320 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5946 `Al <- (Ca<=1, Mg<=1.5, Na<=0, Si<=0.5) [RHS<=0.9]` | #5957, #6100, #6194 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5951 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #6292 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5954, #5994, #6038, #6102, #6263, #6296 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #5956 `Al <- (Ca<=2, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #6097, #6297 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144, #6383 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5961 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #6360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6242 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #5962, #5963, #5964, #5967, #6013, #6014, #6015, #6019, #6020, #6112, #6201, #6239, #6243, #6244, #6312, #6313, #6318, #6344 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5972, #6122, #6217 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #5975, #6335 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6109 `Al <- (Na<=0, Si<=1.1, Type<=0) [RHS<=0.9]` | #5991, #6190, #6199, #6240, #6276, #6277, #6345 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6225 `Al <- (Ca<=1, ID<=10, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=0.9]` | #5997, #6187 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6266, #6269, #6342, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6008, #6024, #6104 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6354 `Al <- (Ba<=1, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6010, #6285, #6287 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6021, #6091, #6208 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6022 `Al <- (ID<=15, K<=1.2, Na<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6090, #6274 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6379 `Al <- (ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #6023, #6105, #6206 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6047 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #6264 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6150 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6048 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6057 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6056, #6062 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #6059, #6203 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6172 `Al <- (Ca<=2, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6063, #6083, #6173 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6064 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6168, #6175, #6185, #6186, #6234, #6236 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6068 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6074, #6165, #6258 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6129 `Al <- (ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #6072, #6080, #6170, #6255 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6078 `Al <- (Ba<=0, ID<=9, Mg<=1.5, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6087, #6252 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6079 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6081, #6254 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6085 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6108 `Al <- (Na<=1, Si<=0, Type<=0) [RHS<=0.9]` | #6191, #6210, #6228, #6278, #6340, #6346 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6114 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.2, Type<=4) [RHS<=0.9]` | #6359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6119, #6135, #6283 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6245 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #6124, #6167, #6246 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #6133, #6370 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6250 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6148 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #6261, #6262 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6188 `Al <- (Ca<=1, ID<=15, Mg<=0.3, Na<=0.6, Si<=0.1) [RHS<=0.9]` | #6373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6193 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6241, #6343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6216 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #6224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6334 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6218 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6377 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #6284, #6286 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6302 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6367 `Al <- (ID<=14, Mg<=0.1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #6369, #6371 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6387 `Al <- (ID<=12, Mg<=0.3, Si<=0.1, Type<=0) [RHS<=0.9]` | #6372, #6388 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6584 `Al <- (ID<=7, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.8]` | #6393, #6395, #6396 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6579 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6394, #6536, #6605, #6659 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6402, #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6465 `Al <- (Ba<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6404, #6411, #6420, #6428, #6470 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6421, #6466 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6615 `Al <- (Ca<=2, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6407, #6422, #6554, #6589 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6602 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #6408, #6467, #6642 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6533 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6409, #6426, #6468, #6608 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6609 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6410, #6427, #6469, #6534 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6472 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #6413, #6415, #6450, #6474, #6506, #6524, #6565, #6567, #6573, #6619, #6622, #6648 | condizione ridondante × 12 |
| RHS=Al, soglia 0.8 | #6414 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6525, #6543, #6545, #6588, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #6607 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.8]` | #6417, #6418 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6721 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #6424, #6544, #6728 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6535 `Al <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6429, #6530, #6644 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6446, #6460, #6571, #6572, #6574, #6627, #6628, #6651, #6652, #6653 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6448 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6566, #6623 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6691 `Al <- (ID<=15, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6452 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6610 `Al <- (Ca<=2, ID<=14, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6453, #6471, #6519, #6520, #6521, #6547 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6508 `Al <- (K<=0.3, Mg<=1.5, Si<=0, Type<=0) [RHS<=0.8]` | #6458, #6459, #6523, #6621, #6727 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6507 `Al <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #6461, #6494, #6495, #6496, #6514, #6618, #6633, #6675, #6715, #6717, #6718 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6473, #6477, #6585, #6616, #6617, #6657, #6672, #6742 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6479 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #6630, #6683 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6480 `Al <- (Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.8]` | #6631, #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6483, #6682, #6688 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6735 `Al <- (Ba<=1, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6485, #6680, #6690 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6738 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6486, #6487, #6500, #6556, #6569, #6640, #6673, #6686 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6497, #6515, #6667, #6695, #6697, #6702 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #6498 `Al <- (K<=0.4, Mg<=1.5, Na<=0.2, Si<=0, Type<=1) [RHS<=0.8]` | #6719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6612 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #6522, #6613 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6555 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6528, #6599, #6603, #6614 | sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6546 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6705 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6550 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #6551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6558 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6570 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6562 `Al <- (Ba<=1, ID<=1, Si<=0.1, Type<=0) [RHS<=0.8]` | #6632, #6689, #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6576 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6582, #6679 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6669 `Al <- (ID<=1, K<=1.3, Na<=0.3) [RHS<=0.8]` | #6586, #6636, #6707, #6733, #6743 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6598, #6643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6658, #6661 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #7121, #7143 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7114 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #6774, #6913, #6928, #6929, #6993, #7119 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #6778 `Al <- (ID<=7, K<=0.3, Mg<=1.5, Si<=0) [RHS<=0.7]` | #6895 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #6788, #6970, #6971, #6975, #7016, #7042 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6790 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.1, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6789, #6873, #7061 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6817 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #6794, #6795, #6814, #6831, #6872, #6884, #7101 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #6910 `Al <- (ID<=10, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6796, #6797, #6819, #6820, #6832, #6876, #6877, #6878, #6880, #6888, #6889, #6912, #6924, #6925, #6942, #6947, #7001, #7005 | condizione ridondante × 11; sbilanciata × 7 |
| RHS=Al, soglia 0.7 | #6808 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #7013, #7142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6927 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6816, #6883 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6822 `Al <- (Ba<=0, Ca<=1, ID<=15, Na<=0) [RHS<=0.7]` | #7008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6824, #6843, #6900, #6965, #7018, #7076, #7080, #7129 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6825 `Al <- (ID<=1, K<=1.3, Mg<=0.2, Si<=0.2, Type<=0) [RHS<=0.7]` | #6931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6858 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #6826, #6914, #7120 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #6943, #7019, #7092 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #7010, #7055, #7138 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7085, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7091, #7133 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7130 `Al <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6837, #7038, #7071, #7089 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7090 `Al <- (ID<=10, K<=1.3, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6838, #7134 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #7086 `Al <- (ID<=9, K<=1.3, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #6844, #7082, #7132 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #6860 `Al <- (Ba<=0, K<=0, Na<=0, Type<=0) [RHS<=0.7]` | #6851, #6972, #6973, #6974, #7011, #7017 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #7084 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6856 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6865 `Al <- (Ba<=0, ID<=15, K<=0.5, Na<=0, Type<=0) [RHS<=0.7]` | #6866, #6890, #6891, #6952, #7057 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6885, #6886 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907, #6937 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7088 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6896, #7028, #7098 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6926, #7000, #7006 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6908 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6911 `Al <- (ID<=2, K<=1.3, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=0.7]` | #7122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6945 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #7100 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7037 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #6979, #7021, #7025 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7079 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #6984, #7023, #7103 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7093 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #7022 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7078 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #7024 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7027 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7050 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.5, Na<=0.3) [RHS<=0.7]` | #7097 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7054 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #7095 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7212 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #7145, #7146, #7151, #7153, #7154, #7214 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7171 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #7176, #7208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7173, #7175, #7210, #7324 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7177 `Al <- (ID<=4, K<=0.3, Si<=0) [RHS<=0.6]` | #7357 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7179, #7249, #7256, #7362, #7383, #7388, #7519, #7554 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #7180 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #7235, #7254, #7374, #7375, #7389, #7401, #7461 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7354 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7185, #7187, #7206, #7257, #7258, #7261, #7274, #7307, #7356, #7373, #7452, #7479, #7481, #7509 | condizione ridondante × 12; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7202, #7454, #7462, #7483, #7490 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #7218 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #7470, #7521, #7551 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7220 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #7473, #7506, #7550 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7237, #7369, #7377, #7381, #7406, #7539 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7497 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #7239, #7301, #7371, #7402, #7440 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7372 `Al <- (Ba<=0, ID<=15, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #7240, #7410 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7502 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7242, #7300, #7329, #7411, #7435, #7436, #7441, #7520 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7243 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #7404, #7405 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7284 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #7253, #7340, #7472, #7515, #7526, #7527, #7553 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7485 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7294, #7431, #7492 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7505 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #7295, #7296, #7331, #7430 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7297, #7303 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7302 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #7330, #7432 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7309 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #7537 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7359, #7528 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7361 `Al <- (ID<=1, K<=0.4, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #7465 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7495 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7382 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7419 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7641 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7765, #7779, #7783, #7838, #7887 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #7595 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #7615, #7823, #7844 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7731 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7598, #7671, #7672, #7734, #7748, #7757, #7780, #7821, #7843, #7866, #7871, #7873, #7874, #7889 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #7618 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #7812, #7839 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7759 `Al <- (ID<=1, K<=0, Na<=0.5, Si<=0.6) [RHS<=0.5]` | #7665, #7766, #7784, #7822, #7888 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #7842 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #7705, #7771, #7793, #7850 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7708 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #7806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7749 `Al <- (ID<=10, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #7752, #7758, #7815 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7770, #7849, #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7869 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=1, Si<=0.1) [RHS<=0.5]` | #7890 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7903 `Al <- (ID<=2, K<=0.2, Si<=0) [RHS<=0.4]` | #7990, #7997, #8000 | condizione ridondante × 3 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #8034, #8058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #7908 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #8035, #8059 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #8002 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.4]` | #8010, #8014, #8089 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8609 `Si <- (Al<=0.7, Ca<=4, Mg<=0.3, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8253 `Si <- (Al<=0, Ca<=1, Mg<=1.5, Na<=1.1, Type<=0) [RHS<=1.5]` | #8274, #8276, #8305, #8307 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.5 | #8607 `Si <- (Al<=0.9, Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.5]` | #8255, #8257, #8474, #8475 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8261 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.5]` | #8262, #8298, #8299, #8303, #8363, #8469, #8529 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8590 `Si <- (Al<=0, Mg<=0.6, Na<=1.1, Type<=0) [RHS<=1.5]` | #8264, #8267, #8297, #8346, #8387, #8559 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8265 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.8, Type<=1) [RHS<=1.5]` | #8561 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8272 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8415, #8480 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8348 `Si <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.5]` | #8281, #8287, #8477, #8478, #8479 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8452 `Si <- (ID<=15, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8282, #8494 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8353 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1.5]` | #8283, #8304, #8451, #8483, #8497, #8600, #8621, #8629, #8632 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8491, #8492 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8288 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.5]` | #8488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8290 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.2, Mg<=0) [RHS<=1.5]` | #8473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8639 `Si <- (Ca<=1, K<=0, Mg<=0.2, Type<=3) [RHS<=1.5]` | #8291, #8409, #8635 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8574, #8575, #8577, #8583 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8424 `Si <- (Al<=1.1, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8295, #8319, #8337, #8374, #8376, #8377, #8423, #8518, #8525, #8527 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Si, soglia 1.5 | #8641 `Si <- (Ca<=3, K<=0, Mg<=0.2, Type<=0) [RHS<=1.5]` | #8296, #8301, #8302 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8428 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=1.3) [RHS<=1.5]` | #8300, #8383, #8553, #8610 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8315, #8511 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8317, #8318, #8324, #8333, #8338, #8513, #8637 | condizione ridondante × 7 |
| RHS=Si, soglia 1.5 | #8614 `Si <- (Al<=0.1, Ca<=1, Mg<=0.1, Na<=0.8) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8466 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8427 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8327, #8519 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8328 `Si <- (Al<=1.4, Ca<=2, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.5]` | #8503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8343 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8344 `Si <- (Al<=0, Ba<=0, Ca<=4, Mg<=0.3, Type<=0) [RHS<=1.5]` | #8526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8347 `Si <- (Ca<=3, ID<=6, K<=0, Mg<=0.4) [RHS<=1.5]` | #8408, #8447 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8651, #8652, #8657 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8358 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=1.5]` | #8357, #8359 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8532 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8366 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8367, #8368 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8370 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.5, Na<=0.4, Type<=3) [RHS<=1.5]` | #8371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8380 `Si <- (Al<=0.1, Ca<=2, K<=0.4, Mg<=0) [RHS<=1.5]` | #8595, #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8386 `Si <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.5]` | #8552 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8396, #8402 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8397 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8416 `Si <- (Ca<=0, ID<=15, K<=0.1, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8420, #8422, #8499, #8505 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.5 | #8425 `Si <- (Al<=0.2, K<=0.1, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8636 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8434 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8460, #8461, #8601 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8623 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, K<=0.2) [RHS<=1.5]` | #8444, #8567, #8568 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8537 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=1, Na<=1.5) [RHS<=1.5]` | #8458, #8573, #8622 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8459 `Si <- (Al<=0.2, Ba<=2, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8582, #8588 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8465 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.1) [RHS<=1.5]` | #8472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8654 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=0.6, Na<=1) [RHS<=1.5]` | #8482, #8653, #8655 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8508 `Si <- (Ca<=1, K<=0.7, Mg<=0.8, Na<=0.4, Type<=1) [RHS<=1.5]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8514, #8516, #8642 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8542, #8625 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8539 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=4, Na<=1.1) [RHS<=1.5]` | #8624 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8545 `Si <- (Al<=0, Ca<=1, ID<=5) [RHS<=1.5]` | #8628, #8631 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8549 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8550 `Si <- (Al<=0.3, Ba<=0, Ca<=1, Mg<=0, Na<=1.2, Type<=0) [RHS<=1.5]` | #8579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8563 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=1.5]` | #8584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8566 `Si <- (Al<=0.3, Ba<=2, ID<=4, K<=0.5, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8570 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.1, Na<=0.9) [RHS<=1.5]` | #8571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8627 `Si <- (Fe<=0, ID<=15, K<=0.2, Na<=0) [RHS<=1.5]` | #8647 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8660 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8661, #8670, #8891 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8682 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #8684, #8815, #8856 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8739 `Si <- (Al<=0, ID<=15, Mg<=0.3, Na<=1.5) [RHS<=1.4]` | #8686, #8811, #8895, #8897 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838, #8839 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8901 `Si <- (Al<=1, Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8696, #8857, #8861 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8775 `Si <- (Ca<=0, ID<=15, K<=0.1, Mg<=0.3, Na<=1) [RHS<=1.4]` | #8698, #8701, #8702, #8705, #8828 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8707, #8708, #8726, #8773, #8858, #8871, #8903, #8905 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8710 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1.5, Na<=0.8) [RHS<=1.4]` | #8715, #8733, #8734, #8735, #8736 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8712, #8713, #8727, #8732, #8752, #8884 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8789 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #8729 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8730, #8742, #8836, #8837, #8845 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8754 `Si <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8851 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8868 `Si <- (Al<=0, Mg<=0.3, Na<=1.1, Type<=0) [RHS<=1.4]` | #8765 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8873 `Si <- (Al<=0.1, Ba<=0, K<=0.3, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8772 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8807, #8881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8887 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8797 `Si <- (ID<=2, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.4]` | #8799, #8834 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8809 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=1.4]` | #8890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8812 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=1.4]` | #8904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8879 `Si <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8907 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8917 `Si <- (Al<=0, ID<=15, Na<=0.3) [RHS<=1.3]` | #8976, #9015, #9016, #9072, #9088, #9162, #9233, #9269, #9315, #9322, #9323 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8919 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=1) [RHS<=1.3]` | #9227 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9263 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3, Type<=1) [RHS<=1.3]` | #8920, #8922 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8924, #8929 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #8926, #9040, #9041, #9043, #9044, #9283 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9264 `Si <- (Al<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #8927, #8928, #8949, #8973, #9197 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8930, #9268 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9291 `Si <- (Al<=0.7, Ca<=4, Mg<=0.3, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9267 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #8933, #9064, #9143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8937 `Si <- (Ca<=2, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9104, #9115 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9113, #9116 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8940 `Si <- (Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9207 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #8942, #8983, #8984, #8985, #8993, #9000, #9005, #9186, #9280 | condizione ridondante × 9 |
| RHS=Si, soglia 1.3 | #8943 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=0.8, Type<=0) [RHS<=1.3]` | #8950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955, #8956 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9117 `Si <- (Al<=0, Ca<=1, Na<=0.4, Type<=0) [RHS<=1.3]` | #8952 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8957 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0.4) [RHS<=1.3]` | #8958, #8959, #8970, #8971, #8972, #8974, #9093, #9094, #9146, #9167, #9234 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.3 | #9098 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.2) [RHS<=1.3]` | #8960 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8962 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9055 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.4) [RHS<=1.3]` | #8964, #8965, #8969, #9258 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9061 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8975, #9027, #9285, #9286 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9058 `Si <- (Ca<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=1.3]` | #8980 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9003 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9246 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9011 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0.4) [RHS<=1.3]` | #9013, #9060, #9066, #9068, #9112, #9120 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9017 `Si <- (Al<=0.2, ID<=9, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9121 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9020 `Si <- (Al<=1.1, ID<=4, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9170, #9202, #9208, #9316 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9024 `Si <- (Ca<=3, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9054, #9073, #9191 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9028 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.5) [RHS<=1.3]` | #9153, #9165 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9192 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.3]` | #9029 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9195 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #9030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9034 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1.1, Na<=0.8, Type<=1) [RHS<=1.3]` | #9042, #9270, #9274 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #9172 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1.3]` | #9037 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9225 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9047 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9063 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9059, #9142 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9075 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.6) [RHS<=1.3]` | #9076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9124 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.2, Na<=1.5) [RHS<=1.3]` | #9095 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9096 `Si <- (Al<=0.3, Ba<=2, Ca<=3, ID<=2, K<=0.2, Mg<=0.2) [RHS<=1.3]` | #9237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9123 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9097, #9122, #9133, #9228, #9252 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9099 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.3]` | #9147, #9163 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9100 `Si <- (Ca<=1, ID<=3, K<=0.2, Na<=0.6) [RHS<=1.3]` | #9114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9103 `Si <- (Ca<=1, ID<=3, K<=0.7, Na<=0.5) [RHS<=1.3]` | #9105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9106 `Si <- (Al<=0.7, Mg<=0.4, Na<=0) [RHS<=1.3]` | #9261 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9107 `Si <- (Al<=0.5, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9284 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9288 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9126 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9273 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9141 `Si <- (Ba<=0, K<=0, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9272 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9209 `Si <- (Al<=0.1, Ba<=1, Ca<=1, ID<=5, Na<=0.7) [RHS<=1.3]` | #9148, #9313 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9298 `Si <- (Al<=0, Ca<=4, ID<=11, Mg<=0.3) [RHS<=1.3]` | #9149, #9188 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9230 `Si <- (Ca<=1, ID<=3, K<=0) [RHS<=1.3]` | #9173, #9260 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9190 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9174, #9200 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9279 `Si <- (Al<=1.5, Ca<=0, Mg<=0.5, Na<=0.3) [RHS<=1.3]` | #9180 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9271 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9213 `Si <- (Al<=0.3, Ba<=2, Ca<=0, ID<=4, Na<=1.2) [RHS<=1.3]` | #9254 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9215 `Si <- (Al<=0, Ca<=1, ID<=4) [RHS<=1.3]` | #9300 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9236 `Si <- (Al<=0.3, Ba<=2, ID<=2, K<=0.5, Mg<=0.2, Na<=1.1) [RHS<=1.3]` | #9257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9310 `Si <- (Al<=0.3, Ca<=1, ID<=5, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9251 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9325 `Si <- (Al<=0, ID<=15, Na<=0.2) [RHS<=1.2]` | #9357, #9369, #9370, #9371, #9406, #9434, #9463, #9464, #9538, #9539, #9566, #9567, #9572, #9653, #9654, #9666, #9667, #9668, #9669, #9670, #9688, #9736, #9772, #9773, #9774 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9362 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #9326 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9721 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9330 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9700 `Si <- (Al<=0.6, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.2]` | #9331 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9506 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #9334, #9456, #9509, #9576, #9694, #9696, #9747 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9337 `Si <- (Ca<=2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9335, #9403, #9458, #9512, #9548 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9336 `Si <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9409, #9515 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9338 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9453, #9549, #9755 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9645 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #9340 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9725 `Si <- (Al<=0.6, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9346, #9384, #9387 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9350 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.2]` | #9533, #9560, #9581 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9351 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #9587, #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9746 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #9352 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9495, #9679 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9452 `Si <- (Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9358, #9451 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9383 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9646 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.2) [RHS<=1.2]` | #9364, #9413, #9438 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9367, #9542 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9374, #9397, #9400, #9511, #9661 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9415 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #9390 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9398 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9510, #9601, #9697 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9527, #9529, #9530, #9543, #9660 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9491 `Si <- (Al<=0.1, Ca<=1, ID<=2, Na<=1.5) [RHS<=1.2]` | #9407, #9738, #9742, #9744, #9759 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9410 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9590, #9614, #9636, #9763 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9468, #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9416 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9475, #9606 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9631 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9578, #9612 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9598 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=1) [RHS<=1.2]` | #9424 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9473 `Si <- (Al<=0, K<=0.4, Mg<=0.2, Na<=0.5) [RHS<=1.2]` | #9427, #9474 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9502 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #9430, #9522 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9620 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9431, #9432, #9433 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9437 `Si <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=1.2]` | #9643, #9730, #9770 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9662 `Si <- (Ba<=0, Ca<=1, ID<=15, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9440, #9443, #9664 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9613 `Si <- (Ba<=0, ID<=15, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #9441 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9630 `Si <- (Ba<=0, Ca<=1, ID<=5, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #9442, #9640 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9445, #9695, #9698 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9704 `Si <- (Al<=0.2, Ba<=0, K<=0.4, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9748 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9555, #9638 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9503 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #9514, #9550, #9552, #9553, #9561, #9675 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9528 `Si <- (Al<=0.2, Ba<=0, ID<=14, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9526, #9583, #9584 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9541 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9551 `Si <- (Al<=0.5, Ca<=1, ID<=14, K<=0, Na<=0.1) [RHS<=1.2]` | #9582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9556 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.3) [RHS<=1.2]` | #9639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9562 `Si <- (Al<=0.2, Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #9563, #9737 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9745 `Si <- (Al<=0.1, Ca<=1, ID<=2, K<=0.2) [RHS<=1.2]` | #9564 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9676 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9605 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9618 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9610 `Si <- (Al<=0.7, Ba<=0, Ca<=2, Fe<=0, Na<=0, Type<=0) [RHS<=1.2]` | #9673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9619 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #9749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9624 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #9706 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9677 `Si <- (Al<=0.3, Ba<=2, ID<=2, K<=0.5, Mg<=0.1, Na<=1.1) [RHS<=1.2]` | #9692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9685 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=14, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9739 `Si <- (Al<=0, Ca<=4, ID<=3, Mg<=1.4) [RHS<=1.2]` | #9740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9753 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.7, Na<=0.6) [RHS<=1.2]` | #9757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10080 `Si <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1.1]` | #9777, #9816, #9881 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9963 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #9783, #9785, #9875 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9960 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #9784, #9792, #9964, #10002, #10029 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9933 `Si <- (ID<=5, K<=0, Mg<=0, Na<=0.8) [RHS<=1.1]` | #9793, #9891, #9892, #9901, #9939, #9941, #10014, #10021, #10024, #10076, #10077 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #9794 `Si <- (Ca<=1, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.1]` | #9948 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9863, #9931, #10016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9806 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9801, #9867, #9936 | sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9808 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10043 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #9817 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9973 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.3, Na<=0.7) [RHS<=1.1]` | #9830 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9832 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #9859, #9945, #9946, #9990, #9991, #10039 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9834 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #9835, #10085 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9871 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #9852, #9916, #10012, #10015, #10040 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9917 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.7) [RHS<=1.1]` | #9858, #9861, #10093 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9949 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9870, #9954, #10008 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9874 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10031 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9878 `Si <- (Al<=0.2, Ca<=1, K<=0.4, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880, #10030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9883, #9907 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10037 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #9884 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9886 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #9929 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10082 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9893 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9896 `Si <- (Ba<=0, K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9966 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9902, #9930, #9965, #10018, #10022, #10057 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9910 `Si <- (Al<=1.5, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #10010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9911, #10028, #10081 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9919 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #9979 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9981, #9987 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9934 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9923, #9938 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9924 `Si <- (Ca<=1, ID<=13, K<=0, Na<=0.2) [RHS<=1.1]` | #9976, #9982, #9989 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9935 `Si <- (ID<=4, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9980 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #10044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9985 `Si <- (Al<=0.5, Ca<=1, ID<=5, K<=0.2, Na<=0.3) [RHS<=1.1]` | #10038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10013 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10034 `Si <- (Al<=0.2, K<=0.4, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #10035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10084 `Si <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10439 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10198 `Si <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1]` | #10110, #10116, #10194, #10257, #10275, #10403, #10422, #10496 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10111 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #10404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10117 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10125 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #10173, #10289, #10290, #10292, #10510, #10531 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10126 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.1) [RHS<=1]` | #10234, #10276, #10329 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10129, #10163, #10165, #10280, #10516 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10131 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #10133, #10142, #10143, #10144, #10166, #10174, #10175, #10177, #10180, #10270 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10440 `Si <- (ID<=14, K<=0.1, Na<=0) [RHS<=1]` | #10134, #10179, #10392 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10135 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10137, #10185, #10191, #10206, #10253, #10266, #10271, #10272, #10273, #10274, #10278, #10302, #10330, #10333, #10366, #10367, #10374, #10382, #10386, #10397, #10407, #10446, #10459, #10460, #10491, #10492, #10495, #10511, #10533, #10541, #10544, #10551, #10568, #10569 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139, #10524 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10147 `Si <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0) [RHS<=1]` | #10254, #10409, #10564 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10149 `Si <- (Ca<=2, ID<=15, Mg<=0, Na<=0.1) [RHS<=1]` | #10167, #10168, #10368 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10151 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10153 `Si <- (Ca<=3, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10181, #10391 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10158 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10155, #10170, #10383 | sbilanciata × 3 |
| RHS=Si, soglia 1 | #10156 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1]` | #10239, #10559 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10186 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #10160, #10428 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10555 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10196, #10402, #10408, #10431, #10558 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10199 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #10201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10202 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10204 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10358 `Si <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10205, #10348 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #10437 `Si <- (ID<=1, Mg<=1, Na<=0.2) [RHS<=1]` | #10248 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10249 `Si <- (Al<=0.6, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1]` | #10250, #10251, #10305, #10347, #10461, #10467, #10468, #10469 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10349, #10398 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10372 `Si <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.7) [RHS<=1]` | #10324, #10328 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10334, #10462 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10354 `Si <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10532 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10542 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10534 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10436 `Si <- (ID<=1, Mg<=1.2, Na<=0.1) [RHS<=1]` | #10389 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10515 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10579 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #10668, #10685, #10721, #10722, #10738, #10831 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10580 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #10593, #10604, #10769 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10603, #10683, #10684, #10755, #10786, #10792 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10601 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #10590, #10693, #10720 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10591 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10596, #10597, #10598, #10607, #10608, #10610, #10611 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.9 | #10599 `Si <- (ID<=15, K<=0.3, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10711 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10605 `Si <- (ID<=2, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10671, #10762 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10609 `Si <- (ID<=1, K<=0.3, Mg<=0.9, Na<=0.2) [RHS<=0.9]` | #10726, #10764, #10777, #10872 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10620 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #10621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10647, #10658 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718, #10727 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10710 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10754 `Si <- (K<=0.1, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #10791, #10830 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10757 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #10796, #10867 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10774 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10887 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #10917, #10918 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #10889, #10910, #11071, #11216, #11219 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10890 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #10990 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11103 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #10905, #10912, #10915, #10921, #11080, #11202 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10916, #10919, #11181, #11186 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10993 `Si <- (Al<=0.1, Ca<=1, ID<=7, K<=0, Na<=0.3) [RHS<=0.8]` | #10925, #11027, #11110, #11158, #11160 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11022 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10944 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10947 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #11057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10948 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10949 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10989, #11031, #11099 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #10955 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #11024, #11168 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10959 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #11013, #11059, #11065 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11079 `Si <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #10987, #10999, #11018, #11019, #11020, #11026, #11175, #11176, #11223 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11014 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #11054, #11063, #11115, #11125, #11165 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11072 `Si <- (Al<=0.1, ID<=11, Mg<=0, Na<=0.6) [RHS<=0.8]` | #11028 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11030 `Si <- (Al<=0.1, ID<=8, K<=0.4, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #11127 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11061 `Si <- (Ba<=0, ID<=2, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.8]` | #11062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11064 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11116 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11211 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11093 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #11206 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11201 `Si <- (Al<=0.1, Ca<=1, ID<=8, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #11106 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11212 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.3) [RHS<=0.8]` | #11123 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11124 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #11131, #11169 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.7 | #11224 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #11225, #11250, #11275, #11289, #11304, #11305, #11309 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11264 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #11245, #11266, #11277, #11279 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11248 `Si <- (Ba<=0, ID<=12, K<=0.1, Na<=0) [RHS<=0.7]` | #11311, #11317 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11322 `Si <- (Al<=0, ID<=15, Na<=0) [RHS<=0.6]` | #11332, #11339, #11340, #11346, #11347, #11348, #11355, #11369, #11379, #11387, #11388, #11390, #11392, #11393, #11407 | condizione ridondante × 15 |
| RHS=Si, soglia 0.6 | #11382 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11325, #11331, #11373, #11374, #11403 | condizione ridondante × 5 |
| RHS=Si, soglia 0.6 | #11341 `Si <- (Al<=0.1, ID<=15, K<=1.3, Na<=0) [RHS<=0.6]` | #11333, #11335, #11342, #11343, #11344, #11345, #11350, #11354, #11356, #11359, #11363, #11365, #11367, #11396, #11402, #11404, #11409, #11410 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.5 | #11461 `Si <- (Al<=0.3, ID<=13, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.5]` | #11415, #11468, #11469, #11470, #11481, #11492, #11495 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Si, soglia 0.5 | #11428 `Si <- (Al<=0.2, Ba<=0, ID<=10, Mg<=0.4, Na<=0) [RHS<=0.5]` | #11429, #11445 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #11498 `Si <- (Al<=0.2, ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #11452, #11463, #11482 | condizione ridondante × 3 |
| RHS=Si, soglia 0.4 | #11529 `Si <- (Al<=0.1, ID<=9, K<=1.3, Mg<=0.3, Na<=0) [RHS<=0.4]` | #11539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #11551 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0) [RHS<=0.4]` | #11546 | condizione ridondante × 1 |
| RHS=Si, soglia 0.3 | #11593 `Si <- (Al<=0, ID<=8, Mg<=0.4, Na<=0) [RHS<=0.3]` | #11572 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11608, #11617, #11618, #11679 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11682 `K <- (Al<=1.5, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11609, #11621, #11655, #11677 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11625, #11628, #11629, #11642, #11658, #11664 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11647 `K <- (Ca<=2, ID<=15, Na<=0.6, Type<=1) [RHS<=1.5]` | #11612, #11648 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11614 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616, #11656 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11626, #11627, #11662, #11668, #11674 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11630 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=1.5, Type<=0) [RHS<=1.5]` | #11653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11634 `K <- (Al<=0.5, ID<=4, Type<=0) [RHS<=1.5]` | #11631, #11635, #11644, #11646, #11673 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11632 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11636, #11637 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11650, #11652 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11657 `K <- (Al<=0.4, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11685 `K <- (Al<=0.3, Na<=0.1) [RHS<=1.5]` | #11665, #11667 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11678 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11689 `K <- (Fe<=0, ID<=2, Na<=0.2) [RHS<=1.4]` | #11995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11691 `K <- (Al<=1.1, ID<=5, Na<=0.1) [RHS<=1.4]` | #11782, #12175 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11692 `K <- (Al<=1.4, ID<=15, Na<=0) [RHS<=1.4]` | #12179, #12182 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11717, #11794, #11861, #11870, #11961, #11972, #11980, #11983, #11993, #12171, #12187 | condizione ridondante × 12 |
| RHS=K, soglia 1.4 | #11900 `K <- (Al<=1, ID<=1) [RHS<=1.4]` | #11695, #11711, #11841, #11905, #11981, #12184 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11726 `K <- (ID<=2, Na<=0.1) [RHS<=1.4]` | #11696, #12185 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11970 `K <- (Ca<=2, Mg<=0.8, Na<=1.5, Type<=1) [RHS<=1.4]` | #11697, #11698, #11722, #11751, #11753, #11772, #11773, #11830, #11954, #12010, #12044, #12046, #12057, #12063, #12064, #12075, #12076, #12078, #12080, #12116 | condizione ridondante × 12; sbilanciata × 8 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11754, #11829, #11969, #11971, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 11 |
| RHS=K, soglia 1.4 | #12068 `K <- (Al<=0.6, Mg<=0.7, Na<=0.6, Type<=4) [RHS<=1.4]` | #11700, #11701, #12090 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11702, #11732, #11760, #12029, #12048, #12065, #12117 | condizione ridondante × 7 |
| RHS=K, soglia 1.4 | #12103 `K <- (Al<=1, Ca<=4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #11703 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12164 `K <- (Al<=0.5, Mg<=0.7, Na<=0.5, Si<=1) [RHS<=1.4]` | #11704, #11817, #11835, #12093, #12094, #12163, #12169 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #11975, #12062 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11706 `K <- (Al<=0.4, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11708, #11771, #11823, #11866, #11958, #12024, #12031, #12121, #12166 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11710 `K <- (Al<=0.6, Na<=0, Si<=1.5) [RHS<=1.4]` | #11926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11712 `K <- (ID<=2, Si<=0.6) [RHS<=1.4]` | #12177 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11853 `K <- (Al<=0.5, Mg<=1.3, Type<=0) [RHS<=1.4]` | #11714, #11761, #11973 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11715, #11786, #11791, #11793, #11881, #11960, #12009, #12084, #12085, #12086, #12127, #12172 | condizione ridondante × 12 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11865 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721, #11919, #12019, #12022, #12110, #12135 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11867 `K <- (Al<=1.1, Fe<=0, ID<=4, Si<=1.5, Type<=0) [RHS<=1.4]` | #11723, #11836, #11967 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11878 `K <- (Ca<=2, ID<=15, Na<=0.9, Type<=0) [RHS<=1.4]` | #11725, #11888, #11889 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11948, #12059, #12113 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11729 `K <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=1.4]` | #11839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11730 `K <- (Ba<=1, Ca<=2, Na<=0.4, Type<=1) [RHS<=1.4]` | #11942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11846 `K <- (Ca<=2, ID<=15, Na<=0.9, Si<=1.1) [RHS<=1.4]` | #11731, #11827, #12005 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11733, #11826, #12049, #12089, #12114, #12141 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11906 `K <- (Al<=0.8, Ca<=4, ID<=4, Na<=0.3) [RHS<=1.4]` | #11734, #11780, #11807 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11736 `K <- (Al<=0.2, Ba<=1, ID<=4, Na<=1.2) [RHS<=1.4]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11742 `K <- (Ca<=2, Mg<=1.5, Na<=0.9, Si<=1.2) [RHS<=1.4]` | #11739, #11745, #11749, #11752, #11774, #11834, #11887, #12027, #12028, #12045, #12053, #12054, #12115 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #12096, #12101, #12147, #12148 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11743 `K <- (Ca<=5, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=1.4]` | #11746, #11747, #12149, #12150 | sbilanciata × 4 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #11744, #12153 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12098, #12104, #12105, #12155 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11750 `K <- (Ca<=2, Mg<=0.4, Na<=1.5, Si<=1.2) [RHS<=1.4]` | #11893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11755, #11820, #11943, #11985 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11758 `K <- (Al<=1.5, Ca<=2, Si<=0.1) [RHS<=1.4]` | #11756, #12088 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11757 `K <- (Al<=0.7, Ca<=2, Si<=0.5) [RHS<=1.4]` | #12136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11818, #12021 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11763 `K <- (Al<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #12160 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #12082, #12152 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11766 `K <- (Al<=0.6, Mg<=0.7, Si<=0.4) [RHS<=1.4]` | #11892, #12050, #12157 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11767 `K <- (Al<=0.1, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #12159 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #12097, #12102, #12151 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11769 `K <- (Al<=0.5, Mg<=0.1, Si<=1.3) [RHS<=1.4]` | #11770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #12034, #12036 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11849 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.2) [RHS<=1.4]` | #11777, #11929 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11850 `K <- (Al<=1.2, Fe<=0, ID<=2, Na<=0.8) [RHS<=1.4]` | #11778, #11806, #11851, #11890, #11930, #11931 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11779 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.3, Type<=0) [RHS<=1.4]` | #11868, #11932 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11989 `K <- (ID<=4, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11781, #11796, #11810, #11860, #11882, #11911, #12124, #12126, #12183 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11934 `K <- (ID<=7, Mg<=1, Na<=0.3, Si<=1.5) [RHS<=1.4]` | #11783, #11784, #11902, #11933, #11935, #11962 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11842 `K <- (Ca<=2, ID<=15, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #11785, #11802 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787, #11798, #11874 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11992 `K <- (ID<=7, Mg<=0.9, Si<=1.4) [RHS<=1.4]` | #11789, #11876, #11880, #12083, #12170 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11790 `K <- (Al<=1.1, ID<=9, Mg<=0.7, Na<=1.5) [RHS<=1.4]` | #11792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12000 `K <- (Al<=0.7, Ca<=4, ID<=3) [RHS<=1.4]` | #11795, #11800, #11869, #11871, #12123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797, #12073, #12129, #12130 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #11799, #11879, #11912, #11978, #11987 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12001 `K <- (Al<=0.3, Ca<=4, ID<=4) [RHS<=1.4]` | #11801, #11873 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11803 `K <- (Ba<=1, Ca<=2, ID<=9, Na<=0.6) [RHS<=1.4]` | #11804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11979 `K <- (Fe<=0, ID<=3, Na<=0.3, Si<=1.5) [RHS<=1.4]` | #11805, #11848 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11837 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1) [RHS<=1.4]` | #11808, #11959 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11809 `K <- (Al<=1.1, Ba<=0, Ca<=4, Fe<=0, ID<=3) [RHS<=1.4]` | #11938 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11811 `K <- (Al<=0.2, ID<=7, Si<=0.2, Type<=0) [RHS<=1.4]` | #11913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11812 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12025 `K <- (Ca<=3, Na<=1, Si<=0.2, Type<=3) [RHS<=1.4]` | #11813, #11897, #12118 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11814, #11819, #11886, #11974, #11976, #12077, #12167 | condizione ridondante × 7 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11815, #11816, #11824, #12072 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11896 `K <- (Al<=0.5, Ca<=2, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #11821, #11894 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11941 `K <- (Al<=0.4, Ca<=1, Na<=1.4, Type<=3) [RHS<=1.4]` | #11822, #12060, #12079, #12091 | sbilanciata × 4 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11828, #11840, #11845, #12008 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11946 `K <- (Al<=0.6, Ca<=1, Na<=0.8, Type<=3) [RHS<=1.4]` | #11832, #11833, #11947, #11949, #11953 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11884 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11852 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.4) [RHS<=1.4]` | #11847 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11855, #11940, #11944, #11951, #12081, #12158 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11859, #12043 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12002 `K <- (Al<=0.5, Ca<=2, ID<=4) [RHS<=1.4]` | #11872, #12132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11885, #12023 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11895 `K <- (Al<=0.7, Ca<=2, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #12071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11899 `K <- (Al<=0, ID<=4) [RHS<=1.4]` | #12003 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11907 `K <- (Al<=0.6, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.4]` | #11997 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12133 `K <- (Al<=0.2, Ca<=2, ID<=15, Mg<=1.5) [RHS<=1.4]` | #11909, #12125 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #11928, #12146, #12165 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11918 `K <- (Na<=0, Si<=1.5, Type<=3) [RHS<=1.4]` | #11950, #11957, #11964, #11968, #12013, #12014, #12056 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12143 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11922 `K <- (Al<=0.4, Mg<=0.7, Na<=0.3) [RHS<=1.4]` | #12069, #12144 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11925 `K <- (Al<=1, Mg<=0.3, Na<=0) [RHS<=1.4]` | #12162 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11936 `K <- (Al<=0.6, Ba<=1, Ca<=2, ID<=10, Type<=0) [RHS<=1.4]` | #11937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11998 `K <- (Al<=1.1, Ba<=1, Ca<=3, ID<=15, Na<=0.1) [RHS<=1.4]` | #12032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12007 `K <- (Al<=1.5, Ba<=1, Ca<=2, ID<=12, Si<=1.3) [RHS<=1.4]` | #12006, #12033, #12035 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12120 `K <- (Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=1.4]` | #12051 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12119 `K <- (Mg<=0.4, Na<=0.6, Si<=1.2, Type<=3) [RHS<=1.4]` | #12052, #12067 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12066 `K <- (Al<=1.1, Mg<=0.2, Na<=0.6, Type<=4) [RHS<=1.4]` | #12122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12070 `K <- (Al<=1, Mg<=0.4, Na<=0, Type<=5) [RHS<=1.4]` | #12100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12154 `K <- (Al<=1, Mg<=0.3, Na<=0.5, Si<=1.5) [RHS<=1.4]` | #12099, #12106, #12161 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12168 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12190 `K <- (Al<=0.8, Mg<=0.4, Si<=0) [RHS<=1.3]` | #12198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12191, #12196, #12197, #12204 | condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #12239 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3) [RHS<=1.2]` | #12207, #12238 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12277 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12209, #12235, #12245, #12278 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12221 `K <- (Al<=0.5, Mg<=1.2, Si<=0) [RHS<=1.2]` | #12212, #12244 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12216 `K <- (Al<=0.5, Ca<=5, Si<=0) [RHS<=1.2]` | #12217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12234, #12265 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12220 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #12240, #12242 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12222 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #12261, #12274 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12223 `K <- (Al<=0.6, Mg<=0.7, Si<=0) [RHS<=1.2]` | #12266, #12267, #12275 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12246 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12224 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12228 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=1.3) [RHS<=1.2]` | #12230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12231 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12254, #12257, #12271, #12273 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12396 `K <- (Al<=0.5, Ca<=1, Mg<=1.5) [RHS<=1.1]` | #12281, #12311, #12312, #12329, #12364, #12365, #12384 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12290 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12282, #12299, #12300, #12301, #12305, #12306, #12307, #12374, #12385, #12392, #12393, #12410, #12416 | condizione ridondante × 13 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12284 `K <- (Al<=0.2, Na<=1.5, Si<=0) [RHS<=1.1]` | #12292, #12310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12319 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12435 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #12287, #12379 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12431 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.1]` | #12288, #12332, #12389, #12390, #12399, #12412, #12413 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12289, #12328, #12333, #12426, #12434, #12437, #12439 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12447 `K <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12291, #12317, #12421, #12424, #12452 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12418 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12446 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #12294, #12296, #12323, #12324, #12348, #12440 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12298 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=5) [RHS<=1.1]` | #12339, #12411 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12336, #12338, #12391, #12394, #12397 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383, #12405, #12406 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12419 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12314 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12341, #12441 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12448 `K <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12318, #12443, #12451 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12320 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=0.9) [RHS<=1.1]` | #12321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12327, #12436 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12331, #12334, #12335, #12358, #12361, #12369, #12395 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12377 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=1.3, Na<=0.9) [RHS<=1.1]` | #12337, #12367, #12375, #12414, #12415 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12409 `K <- (Al<=0.5, Ba<=2, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=4) [RHS<=1.1]` | #12342, #12343, #12344, #12407, #12408 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12346, #12380 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12423 `K <- (Al<=1, Ba<=0, Na<=1, Si<=0.2) [RHS<=1.1]` | #12355, #12362, #12429 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12428 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=0.6) [RHS<=1.1]` | #12360 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12376 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=1.3, Na<=0.6) [RHS<=1.1]` | #12398, #12417 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12387 `K <- (Ba<=0, Na<=0.7, Si<=0.1) [RHS<=1.1]` | #12400 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12432 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=1.4) [RHS<=1.1]` | #12433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12442, #12445 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12456, #12462, #12478, #12479, #12480, #12519, #12522, #12559, #12560, #12608, #12609, #12639, #12640, #12646, #12650, #12676, #12682, #12689, #12698, #12699, #12706 | condizione ridondante × 17; sbilanciata × 4 |
| RHS=K, soglia 1 | #12614 `K <- (Ca<=1, Mg<=1.5, Na<=1.5, Type<=1) [RHS<=1]` | #12457, #12469, #12470, #12474, #12485, #12513, #12545, #12546, #12547, #12615, #12620, #12652, #12653, #12654, #12655, #12684 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 1 | #12589 `K <- (Al<=1.5, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.6) [RHS<=1]` | #12458, #12494, #12599, #12605, #12683 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12616 `K <- (Al<=0.5, Ca<=1, Mg<=1.5, Type<=3) [RHS<=1]` | #12459, #12460, #12465, #12471, #12507, #12540, #12623 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12461, #12500, #12501, #12587, #12588, #12598, #12600, #12632, #12635 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #12715 `K <- (Ba<=0, Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1]` | #12464, #12467, #12506, #12514, #12533, #12534, #12596, #12622, #12666, #12667, #12714 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12523, #12643, #12701 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12495, #12510, #12657 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12472 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #12548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473, #12483 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12475 `K <- (Ba<=1, Ca<=1, Na<=1.4, Type<=0) [RHS<=1]` | #12505, #12664, #12665, #12713 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12675 `K <- (Ca<=1, Na<=0.9, Si<=1.2, Type<=2) [RHS<=1]` | #12476, #12484, #12516, #12537, #12551, #12552, #12553, #12554, #12555, #12671, #12673 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12477, #12491, #12575, #12580, #12581, #12582, #12638, #12659, #12660, #12661, #12670, #12674, #12693, #12694, #12705, #12720 | condizione ridondante × 16 |
| RHS=K, soglia 1 | #12566 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #12481, #12492, #12611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12520 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.5) [RHS<=1]` | #12486, #12521, #12524, #12562, #12607, #12679, #12681 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 1 | #12488 `K <- (Al<=1.5, Ca<=2, Si<=0) [RHS<=1]` | #12718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12719 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #12489, #12703, #12716 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12490 `K <- (Al<=0.3, Ca<=0, Si<=1.4) [RHS<=1]` | #12530, #12669 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12597 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=1.5, Type<=1) [RHS<=1]` | #12493, #12508, #12535, #12633, #12651 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12617, #12628 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12497, #12618 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499, #12556, #12565, #12697 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12502, #12504, #12543, #12544, #12631, #12634, #12656, #12658 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503, #12627 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12567 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #12509 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12525, #12584, #12663, #12668, #12691 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12583 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.5) [RHS<=1]` | #12526, #12585, #12621, #12624, #12687 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #12528 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=0.6) [RHS<=1]` | #12529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12619 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=1.2, Type<=3) [RHS<=1]` | #12538, #12539, #12625, #12688 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12542 `K <- (Ca<=0, ID<=15, Si<=1.5) [RHS<=1]` | #12724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12561 `K <- (Ba<=1, Ca<=1, ID<=13, Na<=1.5, Type<=0) [RHS<=1]` | #12641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12563, #12637 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #12564 `K <- (Al<=0.4, Ca<=1, ID<=15, Na<=1.4) [RHS<=1]` | #12572, #12710, #12712 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12569, #12590, #12591, #12601, #12602, #12613 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12696 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12577, #12578, #12610, #12642, #12644, #12647, #12648, #12649, #12677, #12680, #12709 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 1 | #12586 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.3) [RHS<=1]` | #12592, #12593, #12603, #12606 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12707 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=10) [RHS<=1]` | #12700 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12723 `K <- (Ca<=0, ID<=13, Na<=1.5) [RHS<=1]` | #12708 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12754, #12791, #12927, #12928, #12930, #12965, #12970 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12727, #12728, #12743, #12748, #12749, #12750, #12751, #12752, #12755, #12759, #12834, #12835, #12837, #12843, #12844, #12845, #12903, #12904, #12905, #12908, #12945, #12946, #12948, #12950, #13001, #13002, #13015 | condizione ridondante × 26; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12817 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1, Type<=1) [RHS<=0.9]` | #12729, #12932, #12933, #12975 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12999 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=1.2) [RHS<=0.9]` | #12731, #12780, #12797, #12799, #12800, #12816, #12818, #12819, #12821, #12827, #12829, #12830, #12831, #12832, #12871, #12879, #12881, #12897, #12916, #12931, #12974, #13017 | condizione ridondante × 20; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12894 `K <- (Al<=1.5, Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=0.9]` | #12732, #12744, #12877, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12874 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12733, #12870, #12872, #12895, #12918, #12919 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12806 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #12734, #12814, #12876, #12896, #12914 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12926 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=15, Si<=1) [RHS<=0.9]` | #12737, #12741, #12889, #12923, #12925, #12971 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12957 `K <- (Al<=0.4, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.9]` | #12738, #12769, #12775, #12884, #12885, #12886, #12910, #12941 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739, #12794, #12854 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #12909, #13006, #13010 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12912, #13008 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12862 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #12756, #12758, #12763, #12785, #12833, #12863, #12864, #12883, #12902, #12907, #12920, #12938, #12953, #12954, #12985, #12986, #13000, #13018, #13019 | condizione ridondante × 19 |
| RHS=K, soglia 0.9 | #12996 `K <- (Ba<=2, Ca<=1, Na<=1.2, Si<=0.5) [RHS<=0.9]` | #12757, #12803, #12808, #12810, #12849, #12977, #12982, #12992, #12995 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12952 `K <- (Ca<=1, Na<=0.9, Si<=0.9, Type<=2) [RHS<=0.9]` | #12760, #12762, #12772, #12988, #12991 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #12987 `K <- (Ca<=1, Mg<=0.2, Na<=1.4, Si<=1, Type<=2) [RHS<=0.9]` | #12761, #12989, #13012, #13013 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12764 `K <- (Ba<=0, Mg<=0.2, Na<=1.5, Si<=1, Type<=2) [RHS<=0.9]` | #12779, #12869 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12765, #12766, #12773, #12774, #12942, #13009 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12867 `K <- (Al<=1.2, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12767, #12873 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12939 `K <- (Ca<=0, Na<=1.4, Type<=0) [RHS<=0.9]` | #12770, #12771, #12911, #13004 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12998 `K <- (Ca<=1, ID<=14, Mg<=1.5, Si<=0.9) [RHS<=0.9]` | #12776, #12826, #12887, #12888, #12963, #12968 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12993 `K <- (Ba<=1, Ca<=1, Na<=0.8, Si<=1) [RHS<=0.9]` | #12778, #12801, #12802, #12804, #12809, #12813, #12990, #13014, #13016 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #12783 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12811 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12786, #12787, #12789, #12790, #12853 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12924 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=15, Na<=0.8) [RHS<=0.9]` | #12792, #12846, #12847, #12850, #12851, #12890, #12921, #12922, #12964, #12969 | sbilanciata × 9; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12855 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12858 `K <- (Al<=0.8, Ca<=1, ID<=13, Si<=0.5) [RHS<=0.9]` | #12795, #12796, #12859, #12984 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12878 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12805, #12820, #12848, #12865, #12866, #12898, #12901, #12956, #12979, #12981 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12947 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #12807, #12836, #12838, #12839, #12841, #12944, #12955, #12958, #12961 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12823 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #12812, #12822, #12935, #12936, #12937, #12976 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12824 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #12960 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12825 `K <- (Ca<=0, ID<=15, Na<=1.4, Type<=0) [RHS<=0.9]` | #12852, #12857 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12962 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12951, #12983, #12997 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12842, #12994 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12868 `K <- (Al<=1.5, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12892, #12893 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12899, #12917 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12882 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #12943 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12959 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #12980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13023 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #13581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13025, #13048, #13049, #13087, #13230, #13253, #13259, #13452, #13453, #13485, #13495 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13027, #13050, #13051, #13052, #13086, #13144, #13260 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13029, #13053, #13056, #13066, #13085, #13152, #13232, #13254, #13255, #13256, #13339, #13342, #13423, #13424, #13493, #13494, #13524, #13525, #13559 | condizione ridondante × 17; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13455 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #13030, #13106, #13146, #13151, #13160, #13243, #13247, #13257, #13290, #13337, #13425, #13436, #13483, #13545 | condizione ridondante × 14 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13191 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13034 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #13316 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13572 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13037, #13038, #13039, #13042, #13070, #13073, #13091, #13128, #13210, #13215, #13276, #13299, #13300, #13313, #13315, #13363, #13383, #13497, #13499, #13500 | condizione ridondante × 20 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13040, #13356, #13404, #13498 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13041 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13043, #13115, #13298, #13355, #13469 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13089 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #13044, #13202, #13203, #13216, #13274, #13275, #13302, #13312, #13367, #13370, #13419, #13458, #13463, #13464 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13045, #13075, #13186, #13187, #13188, #13190, #13192, #13212, #13307, #13317, #13371, #13400, #13401, #13406, #13409, #13481, #13482 | condizione ridondante × 17 |
| RHS=K, soglia 0.8 | #13149 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13046, #13047, #13150, #13335, #13336, #13434, #13451 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13055 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #13068, #13193, #13414, #13416, #13556 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13197 `K <- (Ca<=0, ID<=13, Si<=1) [RHS<=0.8]` | #13058, #13198, #13265, #13278, #13279, #13284, #13443, #13454, #13520, #13521, #13540, #13547, #13549, #13551, #13580 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #13527 `K <- (Ca<=1, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13060, #13061, #13228, #13346, #13528, #13553 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13526 `K <- (Ca<=1, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13062, #13143, #13227, #13345, #13532 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13063, #13182, #13226, #13270 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13289 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=13, Type<=0) [RHS<=0.8]` | #13064, #13065 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13067, #13142, #13196, #13402, #13411, #13415 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13474, #13479 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13293 `K <- (Al<=0.1, Ca<=1, Na<=1.4, Type<=3) [RHS<=0.8]` | #13071, #13234, #13376, #13475, #13505 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13214 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Type<=4) [RHS<=0.8]` | #13072, #13301, #13324, #13373 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13074 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #13465 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13134 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=1.5, Type<=5) [RHS<=0.8]` | #13076, #13211, #13222 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13080, #13081, #13082, #13097, #13139, #13387, #13471, #13517 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13294 `K <- (Al<=0.1, Ca<=1, Na<=0.8, Type<=4) [RHS<=0.8]` | #13078 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13295 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13393 `K <- (Ca<=0, Mg<=0.5, Na<=1.3) [RHS<=0.8]` | #13088, #13388, #13422, #13509, #13510, #13537 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13114, #13305, #13306, #13309, #13353, #13368, #13369, #13386, #13420 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13413 `K <- (Al<=0.8, Ba<=0, ID<=4, Si<=1.5) [RHS<=0.8]` | #13093, #13340, #13574 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248, #13296, #13357 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13168 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13096, #13174, #13236, #13408 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13099, #13102, #13391, #13511, #13512, #13515, #13534, #13563, #13564, #13565 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13100, #13121, #13208, #13220, #13347, #13421, #13460, #13461, #13514 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13249 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13101 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13399 `K <- (Ca<=1, Mg<=0.2, Si<=1.4, Type<=0) [RHS<=0.8]` | #13103, #13104, #13390 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13105, #13341, #13343 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13109 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #13418, #13478 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169, #13506 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13116 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.9, Type<=1) [RHS<=0.8]` | #13496 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13466 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #13117, #13118, #13140, #13141, #13351 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13560 `K <- (Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.8]` | #13119, #13555 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13219 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=0.8]` | #13120, #13131, #13132, #13221, #13308, #13323, #13352, #13459, #13462, #13501 | sbilanciata × 6; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13133, #13206, #13319, #13320, #13358, #13359 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13125, #13127, #13349, #13398 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13126, #13310, #13375, #13384, #13535 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13129 `K <- (Ba<=0, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13557 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #13135, #13136, #13137, #13194, #13195, #13348 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13145 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #13148, #13488, #13489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13157 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=1) [RHS<=0.8]` | #13164, #13437, #13438 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13161, #13548 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13582 `K <- (Ca<=1, ID<=7, Na<=1.5) [RHS<=0.8]` | #13163, #13200, #13285, #13444, #13523, #13583 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13332 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13165, #13297, #13311, #13374, #13377, #13417, #13503 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13507 `K <- (Al<=0.2, Ba<=1, Ca<=1, Si<=1.1) [RHS<=0.8]` | #13166, #13233, #13235, #13292, #13327, #13330, #13468, #13476 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13224, #13241, #13242 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13172 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #13518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175, #13429 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13486 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13490 `K <- (Ba<=0, Ca<=2, ID<=11, Na<=0.8, Si<=1.5) [RHS<=0.8]` | #13177, #13178, #13440, #13492 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13491 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=0.8]` | #13179, #13344, #13439 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13427 `K <- (Ba<=0, Ca<=2, ID<=15, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13180, #13245, #13251, #13334, #13435, #13487 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13204, #13209, #13217, #13303, #13304, #13382, #13533, #13567 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13207 `K <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #13350, #13457 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13536 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13213, #13314, #13372 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13378 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=0.2, Na<=1.1) [RHS<=0.8]` | #13218, #13380 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13240 `K <- (Ba<=1, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13223, #13238, #13407, #13472 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13550 `K <- (Al<=0.4, Ca<=1, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13229, #13269, #13286, #13552 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13239 `K <- (Ba<=0, Na<=0.7, Si<=0.1, Type<=3) [RHS<=0.8]` | #13516 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13428 `K <- (Ba<=0, Ca<=2, ID<=13, Mg<=1.5, Na<=1) [RHS<=0.8]` | #13244, #13246, #13250, #13433, #13484 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #13426 `K <- (Ba<=0, Ca<=2, ID<=15, Mg<=0.5, Na<=1) [RHS<=0.8]` | #13252, #13258, #13338 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13282 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=1.1) [RHS<=0.8]` | #13267, #13431, #13449 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13268 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.4) [RHS<=0.8]` | #13281, #13432 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13283, #13543 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13539 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #13288, #13538 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13561 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13318, #13568 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13321 `K <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=0.8, Si<=1.3) [RHS<=0.8]` | #13325, #13354, #13385 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13366 `K <- (Al<=1.1, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #13322, #13360, #13381 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13326 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #13362 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13328 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13379 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.5, Na<=0.6) [RHS<=0.8]` | #13504 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13392 `K <- (Ca<=0, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13467, #13473, #13570 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13405 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13542 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #13430 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13445 `K <- (Al<=0, Ca<=1, ID<=13) [RHS<=0.8]` | #13541 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13446 `K <- (Al<=1, Ca<=0, ID<=3) [RHS<=0.8]` | #13529, #13530, #13531 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13569 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.8]` | #13513, #13566 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13519 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13522 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13844 `K <- (Al<=0.6, Ca<=0, Na<=0.5, Type<=0) [RHS<=0.7]` | #13584, #14002, #14043, #14047, #14222, #14223, #14225 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13585 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #13685, #14003, #14198 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14004 `K <- (Ba<=0, Fe<=0, ID<=6, Mg<=1.3, Si<=0.8) [RHS<=0.7]` | #13586, #13739, #14199 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13742 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #13587, #13588, #13681, #13682, #13684, #13687, #13740, #13743, #13747, #13968, #14005, #14086, #14089, #14119, #14279, #14281 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14075 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=1.4) [RHS<=0.7]` | #13589, #13744, #13748, #14090 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14197 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13592, #13595, #14218 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13593 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=15, Si<=0.3) [RHS<=0.7]` | #13779 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13594, #13783, #14217, #14221 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13635 `K <- (Ca<=0, Fe<=0, ID<=6, Si<=1.5) [RHS<=0.7]` | #13596, #13601, #13602, #13603, #13604, #13638, #13639, #13640, #13686, #13688, #13741, #13991 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990, #14200, #14201 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13600 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.5) [RHS<=0.7]` | #14202 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13607, #13804, #13891, #14127, #14132 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13609, #13703, #13803, #13849, #13892 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14131 `K <- (Al<=0.8, ID<=15, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13610, #13700, #14128 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #14283 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #13611, #13725, #13731, #13875, #14059, #14269 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #13737, #13839, #13886, #13947, #13989, #14041, #14139, #14243, #14270 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13613, #13615, #13616, #13618, #13727, #13728, #13729, #13749, #13752, #13753, #13770, #13772, #13939, #13972, #14112, #14168, #14240, #14245 | condizione ridondante × 18 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13617, #13726, #13730, #13771, #13963 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #13619, #13910, #13933, #14022, #14070, #14276 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13782 `K <- (Ba<=0, Ca<=2, ID<=3, Type<=0) [RHS<=0.7]` | #13620, #13676, #13980, #14025, #14098, #14153, #14298 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13629, #13789, #13790, #13889, #14256 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13622 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13631, #13900, #13949, #14007, #14077 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13623 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.4) [RHS<=0.7]` | #13634, #13654, #13678, #13755, #13781, #13785, #13854, #13902, #13903, #13945, #13951, #13975, #14026, #14110, #14124, #14126, #14151, #14186, #14230, #14249, #14299 | condizione ridondante × 18; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624, #13745, #14232 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13632 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13625, #13627, #13977, #13982, #13983 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14260 `K <- (Al<=0.3, Ba<=0, Ca<=2, ID<=13, Si<=0.4) [RHS<=0.7]` | #13626, #13633 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13694, #13696, #13895, #14080, #14192 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13800 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13630, #13799, #13801, #13893, #13984, #13985, #13986 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13923 `K <- (Ca<=1, ID<=4, Si<=1.4, Type<=0) [RHS<=0.7]` | #13641, #13763, #13851, #13897, #14258, #14303 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13873 `K <- (Al<=0.4, Ca<=0, ID<=6) [RHS<=0.7]` | #13642, #13643, #13644, #13645, #13646, #13690, #13697, #13698, #13699, #13705, #13713, #13714, #13759, #13760, #13761, #13780, #13811, #13821, #13828, #13865, #13920, #13962, #14024, #14147, #14152, #14227, #14251, #14300, #14305, #14306, #14307, #14308, #14309, #14327 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13647, #14044, #14045, #14239, #14242, #14247 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #13648, #14121, #14122, #14125, #14319 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14317 `K <- (Ba<=0, ID<=2, Na<=1.1, Si<=1.4) [RHS<=0.7]` | #13649, #13788, #14049, #14187 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13656 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #13650, #13651, #14050, #14255 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14231 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #13652, #13653 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13655 `K <- (Al<=1.4, Ba<=0, ID<=15, Na<=0) [RHS<=0.7]` | #14190, #14320 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13657, #13956, #13957, #14174, #14203 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14117 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13658, #13958, #13959, #14017 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13660, #13954, #13955, #13961, #14102, #14292, #14293 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13836 `K <- (Ca<=2, Mg<=1.5, Si<=0) [RHS<=0.7]` | #13661, #13662, #13842, #13884, #13936, #13988, #14138 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13872 `K <- (Al<=1, Ca<=1, ID<=1) [RHS<=0.7]` | #13663, #13670, #13746, #13754, #13831, #14234, #14257, #14326 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13870 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #13665, #14144, #14266 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13666 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #14038, #14039, #14241 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13668 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #14040, #14237, #14268 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #14037 `K <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0.2, Type<=0) [RHS<=0.7]` | #13669, #14238 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13974, #14184 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13672 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #13976 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13674 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #13855, #13973, #14079, #14149, #14185, #14188, #14189 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13820, #14259, #14297 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #14193, #14304 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13680 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.7) [RHS<=0.7]` | #13816, #13953, #13979, #14027, #14123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13683 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #14120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13689 `K <- (Ba<=0, Si<=0, Type<=0) [RHS<=0.7]` | #14013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14302 `K <- (Ca<=1, ID<=6, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13692, #13718, #13921 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13693 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13695 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14146, #14253 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13702 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #14133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14109 `K <- (Ba<=1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13711, #14094, #14095 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13719, #13762, #13766, #13896 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14060 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13732, #14166, #14178 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13841 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13733, #14069, #14113, #14158 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14028 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #13735, #14064 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736, #13863, #14072, #14097 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13764 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13765, #13767, #13848, #14052 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13768, #14042, #14101, #14108, #14143, #14294, #14295 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13769 `K <- (Al<=0.5, Ca<=1, Na<=1, Si<=0.3, Type<=5) [RHS<=0.7]` | #13905 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13774 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13773, #13912, #14099 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13993 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #13775, #13881, #13934, #14096, #14271, #14273, #14278, #14290 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #13776 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #14100 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13777 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13911 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14030 `K <- (Al<=0.2, Ca<=0, Si<=1.3) [RHS<=0.7]` | #13778, #13843, #13867, #13941, #13942, #14056, #14065, #14068 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14324 `K <- (Ca<=0, Fe<=0, ID<=6, Na<=1.5) [RHS<=0.7]` | #13784, #13852, #14111 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13786 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13787 `K <- (Ba<=0, ID<=6, Mg<=0.7, Na<=1.5, Si<=0.4) [RHS<=0.7]` | #13792, #14229 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13793 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13794 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13888, #14078 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13797 `K <- (Ba<=0, ID<=13, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13981, #14006 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13798 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14318 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13806 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13810 `K <- (Al<=0.2, Ca<=0, ID<=15, Na<=1.4) [RHS<=0.7]` | #13812, #13824, #13864, #13899, #13922, #14048, #14150, #14154, #14228 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13826 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.5) [RHS<=0.7]` | #13823, #14261 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13871 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #13829, #13946, #14051, #14224, #14301 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13926 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=1) [RHS<=0.7]` | #13833, #14010, #14263, #14264, #14328 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14313 `K <- (Ca<=0, Na<=0.5, Si<=1.1) [RHS<=0.7]` | #13834, #14018, #14021, #14062, #14116, #14274 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13943 `K <- (Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #13835, #13937, #14286 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13837 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13909, #14036, #14136, #14140, #14159, #14163, #14164, #14167, #14176, #14183, #14205 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14115 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Si<=0.2) [RHS<=0.7]` | #13838, #13878, #14285 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14141 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #13857, #13859, #13906, #13908, #14137, #14160, #14206 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13916 `K <- (Al<=0.4, Ba<=0, Na<=0.6, Si<=0.2) [RHS<=0.7]` | #13858, #13862 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860, #13918 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13866 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #13913, #13914, #13966, #14066, #14314, #14316 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14287 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13876, #13997, #14046, #14226, #14272 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14114 `K <- (Al<=0.3, Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #13877, #14169, #14236, #14284 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13994 `K <- (Al<=0.4, Ba<=0, Si<=0.1) [RHS<=0.7]` | #13879 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13964 `K <- (Al<=0.2, Na<=0.8, Si<=0) [RHS<=0.7]` | #13883 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13901 `K <- (Ba<=0, Ca<=2, ID<=6, Si<=0.8, Type<=0) [RHS<=0.7]` | #13950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14162 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.8) [RHS<=0.7]` | #13904, #14035, #14053, #14161, #14170, #14171, #14172, #14173, #14179, #14180, #14204, #14211, #14212, #14213, #14214, #14244, #14248 | sbilanciata × 11; condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14155 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.3) [RHS<=0.7]` | #13907, #14165, #14177 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13924 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.3) [RHS<=0.7]` | #13927, #14008 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14009 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #13925, #13930 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13987 `K <- (Al<=1.1, Ca<=1, Fe<=0, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #13928, #13929 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14011 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #13931, #14265 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14015 `K <- (Ca<=1, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13932, #13960, #14019, #14023, #14118, #14275 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13938 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #13935, #14291 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13940 `K <- (Al<=0.3, Ca<=0, Mg<=1.3, Na<=0.5) [RHS<=0.7]` | #14067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13944 `K <- (Ca<=0, Si<=0.3, Type<=0) [RHS<=0.7]` | #14031 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13967 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13978 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13995, #14148 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14012 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #14034 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14311 `K <- (Ca<=0, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #14014, #14057, #14058 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14054, #14055, #14288 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14310 `K <- (Ca<=0, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14061 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #14085, #14087, #14088 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14082 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=11, Na<=1.1, Si<=1.5) [RHS<=0.7]` | #14081, #14084 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14104 `K <- (Al<=0, Ba<=0, Mg<=1.3) [RHS<=0.7]` | #14282, #14296 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14181, #14207, #14215 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14156 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #14182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14208 `K <- (Al<=0.2, Ba<=0, Ca<=2, Mg<=1.5, Na<=1.1) [RHS<=0.7]` | #14157, #14209, #14210 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14698 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14329 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15332 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14900, #14955, #14956, #15193 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #15383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #15369 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449, #15139 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14493, #14494, #14504, #14520, #14544, #14547, #14555, #14631, #14782, #14793, #14892, #14901, #14905, #14914, #14926, #15051, #15066, #15099, #15233, #15239, #15240, #15241, #15283, #15285, #15329, #15337, #15344, #15346, #15358 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14337 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14741, #14932, #15355 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14338 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #14625, #14726 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14339 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14633, #14701, #15076, #15339 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #15357, #15359 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14341 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #14921, #14987 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14344 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14617, #14803, #14924, #15093, #15188, #15201 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14374 `K <- (Al<=0, Ba<=0, Mg<=1.3, Na<=0.5) [RHS<=0.6]` | #14345, #14450, #14451, #14692, #15323, #15342 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14346, #14510, #15209, #15211 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14509 `K <- (Al<=1.1, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #14347, #14515, #15210 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15103 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #14348, #14557, #14559, #15048, #15054, #15055, #15254 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14685 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14349, #14368, #14656, #14844, #15174 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14350, #15001 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14877 `K <- (Al<=0.5, ID<=4, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14356, #14645 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14646 `K <- (Al<=0.2, Ca<=2, ID<=12, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14357, #14480 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14647 `K <- (Al<=0.4, Ca<=2, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14358, #14481, #14599 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15003 `K <- (Ca<=2, ID<=13, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14359, #14361, #14836, #15002 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14383 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #14362, #14831, #15000 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14653 `K <- (Al<=0.5, Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14363, #14369, #14482, #15004 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14364, #14483, #14654, #14770 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14365 `K <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14366 `K <- (Al<=0.5, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14414, #14838 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14370, #14840, #14843, #15172 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14371 `K <- (Al<=0, Ba<=0, Mg<=1, Na<=1.5) [RHS<=0.6]` | #15053, #15146, #15257 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14372 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #14418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15255 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #14373, #14454, #14458, #14624, #14695, #14777, #15033 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15331 `K <- (Ca<=1, Na<=0, Si<=1.5) [RHS<=0.6]` | #14375, #14459, #14462, #14691, #14931, #15035, #15041, #15164, #15199, #15200 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945, #15261 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14377, #14465, #14898 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15163 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #14378, #14702, #15065 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14521 `K <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.3) [RHS<=0.6]` | #14379, #14385, #14389, #14392, #14463, #15030, #15108, #15224 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14380 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14401, #14402, #14814, #14827 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14530 `K <- (Ba<=0, ID<=11, Si<=0) [RHS<=0.6]` | #14381 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14412, #14826, #15175, #15180, #15287 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #14384, #14403, #14425, #14464, #14523, #14581, #15107, #15244, #15272 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #14883 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #14386, #15374 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14533 `K <- (Ba<=1, ID<=7, Si<=0) [RHS<=0.6]` | #14387, #15097, #15266 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14388, #14712, #15098, #15252 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14390 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14393, #14396, #14407, #14409, #14410, #14411, #14817, #14819, #15047 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14841 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #14391, #14839 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15012 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Na<=1.1) [RHS<=0.6]` | #14394, #14404, #14406, #14816, #15009, #15010, #15021, #15044, #15046, #15225 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14395 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14416, #14818 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15017 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Na<=1.1) [RHS<=0.6]` | #14397, #14825 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15018 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.4, Na<=1.1) [RHS<=0.6]` | #14398, #14399, #15016 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14582 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #14400, #14822, #14823, #15169 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15045 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #14405, #14579 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14408 `K <- (Al<=1, Ba<=0, ID<=13, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=0.6]` | #14413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14415 `K <- (Al<=1.3, Ba<=0, ID<=4, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.6]` | #14771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14417 `K <- (Al<=0, Ba<=0, Mg<=1.3, Type<=3) [RHS<=0.6]` | #14560, #15145 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14538, #14540, #14716, #14717, #14719, #15083, #15086, #15133, #15137, #15181, #15183, #15191 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14722, #14723, #14942, #15036, #15057, #15091, #15260 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14421 `K <- (Ca<=0, Fe<=0, ID<=5, Si<=1.5) [RHS<=0.6]` | #14443, #14610, #14611, #14713, #15115 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14422 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #14460, #15386 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15127 `K <- (Al<=0.4, Ca<=0, ID<=5) [RHS<=0.6]` | #14423, #14424, #14428, #14431, #14432, #14435, #14524, #14525, #14580, #14756, #14859, #14863, #14920, #15112, #15205, #15230, #15231, #15251, #15270, #15271, #15277, #15379 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14427 `K <- (Ca<=1, ID<=4, Mg<=0.3, Na<=1.5) [RHS<=0.6]` | #14426, #14429, #14675, #14766, #15232, #15245 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14671 `K <- (Ca<=1, ID<=3, Na<=0.8, Si<=1.5) [RHS<=0.6]` | #14430, #14850, #15280 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14434 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #15027 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14574 `K <- (Al<=0.5, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14436, #14682, #14872 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14585 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #14437, #14587, #14918, #15011, #15019, #15023, #15028, #15117, #15178, #15267 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14438 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #14742, #15079 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14488 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #14439, #14440, #14518, #14543, #14567, #14568, #14732, #14795, #15059, #15063, #15064, #15067, #15068, #15069, #15070, #15092, #15140, #15141, #15142, #15143, #15144, #15149, #15150, #15151, #15153, #15236, #15237, #15264, #15289 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15084 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14541 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15032 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #14444, #14445 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15365 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.4) [RHS<=0.6]` | #14446, #14469, #14820, #15008, #15105, #15109, #15167 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14888 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #14447, #15367 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14478 `K <- (Al<=1.4, Ba<=0, ID<=1, Na<=0.8) [RHS<=0.6]` | #14448, #14594, #15177 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14452 `K <- (Al<=0, Ba<=1, Ca<=1, Na<=1.4, Type<=0) [RHS<=0.6]` | #14455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14457 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.3, Type<=4) [RHS<=0.6]` | #14453, #14697 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14461 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #14536, #14565, #14790, #14922 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14466 `K <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0) [RHS<=0.6]` | #14894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14467, #14590 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14591 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #14468, #15126 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14470 `K <- (Al<=1.4, Ba<=0, ID<=13, Na<=0) [RHS<=0.6]` | #14471, #14501, #14592, #14672, #14678, #14860, #14884, #15118, #15168, #15343, #15360, #15361, #15373 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14472, #14812, #15024 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14473 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #14593, #15025, #15368 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14608 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #14476, #14577, #14649, #14864, #14879 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14846 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14613 `K <- (Ba<=1, ID<=2, Na<=0.1) [RHS<=0.6]` | #14479, #14595 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14485 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #14981, #15165 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14486 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #14537, #14806, #15234 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14487 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #14566, #14725, #14791, #14797, #15077, #15147, #15238, #15281, #15288, #15290 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #14489 `K <- (Ca<=0, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=0.6]` | #14490, #14519, #15058 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14562 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #14491, #14492, #14563, #14621, #14627, #14902, #14907, #15052, #15154, #15223, #15235, #15284, #15330, #15345, #15350, #15351 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14495 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14496 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #15212, #15310 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14497, #14936, #14938, #14953, #15037 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14498 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14517, #15213, #15307 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14499 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14500, #14626, #14729, #14787, #15155, #15202 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #15220 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14906 `K <- (Ba<=1, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14503, #14970, #15320, #15338, #15340 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14506 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15222 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14507 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #14989, #14990, #15138 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15296 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Na<=1.3, Si<=0.4) [RHS<=0.6]` | #14508, #14928, #15094 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14511 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #14743, #14755, #15301, #15325, #15326 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14606 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #14512, #14935, #15090 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14514 `K <- (Al<=1.1, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #14513, #15221 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #14516, #15305, #15306 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14522 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #14821, #14835, #15106, #15229 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15132 `K <- (Al<=0.5, Ca<=0, ID<=3) [RHS<=0.6]` | #14526, #14668, #14799, #14919, #15049, #15114, #15243, #15273 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #14711, #15082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14785, #15061, #15062, #15071 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14558 `K <- (Al<=1, Ba<=0, Ca<=1, Mg<=0.1, Type<=0) [RHS<=0.6]` | #14539, #14714, #14715, #15087, #15134, #15135, #15136, #15182, #15190 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542, #14658 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14545, #14754, #14786, #14788, #14890, #15198, #15216, #15219 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14546, #14551, #14570, #14663, #15217 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #15318 `K <- (Al<=0.5, Ca<=3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14548, #14966, #15316 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14893 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #14550, #14607, #14943, #14950, #14984, #14986, #15038, #15039, #15101 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #14728 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14794 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14792 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14733, #15073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15333 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #14554, #14798 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15215 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14556, #14746, #14749, #14779, #14781 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954, #14960 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14709 `K <- (Ca<=2, ID<=15, Si<=0) [RHS<=0.6]` | #14572, #14573, #14852, #15080, #15096, #15362 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14575 `K <- (Al<=0.8, ID<=3, Mg<=1.5, Na<=0.2) [RHS<=0.6]` | #15372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14584 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #15022, #15029 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14589 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #15228 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14757 `K <- (Al<=1.1, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #14596, #14598, #14847, #14991, #15295 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14597 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.5) [RHS<=0.6]` | #14848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14767 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14600, #14758, #14769, #14993 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14601 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #14707, #15161, #15378, #15385 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14637 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #14602, #15160 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15300 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #14604, #14929, #14933, #14937, #15302, #15303, #15304 | sbilanciata × 7 |
| RHS=K, soglia 0.6 | #14972 `K <- (Al<=0.5, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.3) [RHS<=0.6]` | #14605, #14735, #14737, #14738, #14934, #14939, #14971, #14974, #15040, #15088, #15184, #15185, #15187 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=K, soglia 0.6 | #14609 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #14703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14612 `K <- (Al<=0.8, ID<=15, Si<=0, Type<=0) [RHS<=0.6]` | #14853, #14855, #15179 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14619 `K <- (Al<=0.1, Ca<=0, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #14977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14916 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #14620, #15256 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14660 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #14968, #15204, #15322 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14635 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15246 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14638, #14666, #14764, #14995, #15291 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14642, #14824, #14997, #15020, #15120, #15170, #15292 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14640 `K <- (Al<=0.7, Ca<=1, ID<=6, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #14996, #14998 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14667 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #14641, #15206, #15248 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14643 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #15125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14650 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15364 `K <- (Ba<=0, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14651, #14875 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15341 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14659, #15311 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15377 `K <- (Ba<=1, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14680, #14885 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14880, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14684 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14881, #15363 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14686 `K <- (Ca<=2, ID<=1, Na<=0.8, Si<=0.2) [RHS<=0.6]` | #15376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #15176 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15014 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14689, #14828, #15121 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14699 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14700 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14780, #14959, #15192 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14876 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #14704, #14705, #15110, #15370 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14720, #14940, #14941, #14949, #15089, #15259 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15186 `K <- (Al<=1, Ba<=0, Mg<=0, Na<=1.2, Si<=1.5, Type<=1) [RHS<=0.6]` | #14736, #15189 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14744 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14783 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #14745 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14747, #14778, #15194, #15214, #15218 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14748, #14752, #14753, #15195, #15196, #15197 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #15072 `K <- (Al<=0.8, Ba<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #14750, #15075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14760 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14759, #14992, #14994 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15249 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #14761, #14762, #14763, #14765, #15227, #15275, #15293, #15294 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14768 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #15102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14796 `K <- (Ba<=1, Na<=0, Si<=0.5, Type<=0) [RHS<=0.6]` | #14815, #14976, #15026, #15156 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14800 `K <- (Al<=0, Ca<=1, Mg<=1.3, Si<=0.1) [RHS<=0.6]` | #15078, #15299 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14927, #15297 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14923 `K <- (Al<=0.3, Ba<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14805, #14930, #15298 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14807 `K <- (Al<=0.2, Ca<=2, Mg<=1, Si<=0) [RHS<=0.6]` | #15148, #15336 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14808 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #14809, #15308, #15309 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14829 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #15005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14832 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14833 `K <- (Ba<=1, ID<=3, Mg<=0, Na<=0.4, Si<=1.4) [RHS<=0.6]` | #15111 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15366 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #14842, #14889 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14849 `K <- (Al<=0, Ca<=1, ID<=15, Si<=1.5) [RHS<=0.6]` | #14862, #14865, #15095 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14854 `K <- (Ba<=1, ID<=5, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.6]` | #14867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15381 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #14858 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15131 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #14861, #14917, #15113 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14878 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14964, #14975, #15312 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15352 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #14909, #15356 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14913 `K <- (Ca<=1, Mg<=1.2, Si<=0) [RHS<=0.6]` | #15265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14925 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #15085 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14944 `K <- (Al<=1.1, Ba<=0, Mg<=0, Na<=1.5, Si<=0.3) [RHS<=0.6]` | #14985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14946 `K <- (Al<=1, Ba<=0, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #14947, #14948 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14951 `K <- (Al<=1.5, Ba<=0, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14957 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14961 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14962 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14963 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #14967, #15315, #15319 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15013 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=0.6]` | #15015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15208 `K <- (Al<=0, Mg<=1.3, Na<=0.5, Type<=4) [RHS<=0.6]` | #15034 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15042 `K <- (Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #15328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15116 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=5, Na<=0.6) [RHS<=0.6]` | #15119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15130 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #15268, #15274 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15353 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15324 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15387 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #15414, #15441, #15442, #15453, #15488, #15489, #15497 | condizione ridondante × 7 |
| RHS=K, soglia 0.5 | #15392 `K <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #15435, #15503, #15526, #15530, #15595 | sbilanciata × 5 |
| RHS=K, soglia 0.5 | #15654 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15394 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15419 `K <- (Ca<=1, ID<=8, Mg<=1.5, Na<=0) [RHS<=0.5]` | #15395, #15521, #15544, #15548, #15642, #15655 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15396 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15428, #15434, #15591, #15612 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15622 `K <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15532, #15539 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15398 `K <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15399 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #15601 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15401 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #15476, #15477, #15480, #15515, #15587, #15607, #15609, #15636 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15402 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #15514, #15580, #15586 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15403 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #15467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15404 `K <- (Al<=0.3, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #15424, #15425, #15462, #15465, #15570, #15606, #15632 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15663 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #15415, #15499, #15520, #15537, #15538, #15621, #15647, #15648 | condizione ridondante × 8 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15433, #15495, #15611 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15545 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15429, #15522, #15599 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15454 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #15656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15638 `K <- (Al<=0.1, Ca<=4, ID<=4, Na<=0.3) [RHS<=0.5]` | #15455, #15491, #15510, #15657 | sbilanciata × 4 |
| RHS=K, soglia 0.5 | #15624 `K <- (Ba<=0, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15457, #15615 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15458 `K <- (Al<=0, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.5]` | #15470, #15472, #15473, #15504, #15505, #15512, #15513, #15525, #15527, #15643, #15644, #15645, #15668, #15669 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15603, #15635 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15471 `K <- (Al<=0.1, Ba<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=0.5]` | #15553, #15554 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15478 `K <- (Ba<=0, Na<=0, Si<=0.1) [RHS<=0.5]` | #15558, #15588 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15506 `K <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=0.5]` | #15569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15507 `K <- (Al<=0.9, Ca<=0, ID<=1) [RHS<=0.5]` | #15550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15516 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #15556, #15579 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15658 `K <- (Al<=0.1, ID<=8, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #15528, #15600 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15547 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15531, #15618, #15625, #15629, #15653 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15540 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0) [RHS<=0.5]` | #15549, #15616, #15617, #15623, #15651 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15602 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #15578 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15619 `K <- (Al<=0.7, ID<=15, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #15630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15627 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0) [RHS<=0.5]` | #15661, #15662 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15671 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #15754 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15761 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #15675, #15681, #15685, #15791 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #15678 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15809, #15819, #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15721 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #15797, #15872 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15768 `K <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.4]` | #15722, #15723, #15724, #15770, #15826 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15873 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.4]` | #15735 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15772 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #15876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15775 `K <- (Ca<=0, Na<=0, Si<=0.3, Type<=0) [RHS<=0.4]` | #15776, #15779, #15813, #15833 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.4 | #15778 `K <- (Al<=0, Ca<=2, Na<=0.2, Si<=0.1) [RHS<=0.4]` | #15814, #15856 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15855 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #15783, #15784 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #15796 `K <- (Al<=0.4, Ca<=1, ID<=5, Na<=0, Si<=1.5) [RHS<=0.4]` | #15843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15875 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #15803 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15887 `K <- (Al<=0, ID<=3, Na<=0.5) [RHS<=0.3]` | #15925, #15940, #15955, #16004, #16017 | condizione ridondante × 5 |
| RHS=K, soglia 0.3 | #15891 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #15893, #15894, #15895, #15899, #15918, #16007 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.3 | #15991 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #15911, #15975, #15976, #15977, #15986 | condizione ridondante × 5 |
| RHS=K, soglia 0.3 | #15912 `K <- (Al<=0, Ba<=0, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #15913, #15933, #15984 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #15946 `K <- (Al<=0, ID<=4, Mg<=1.5, Na<=0.5) [RHS<=0.3]` | #15960, #16034 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15958 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #16020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16040 `K <- (Al<=0.1, ID<=4, Na<=0) [RHS<=0.2]` | #16043, #16064, #16076, #16077, #16124, #16129, #16184, #16185, #16253, #16274, #16275, #16284, #16289 | condizione ridondante × 13 |
| RHS=K, soglia 0.2 | #16148 `K <- (Al<=0, ID<=6, Mg<=0.8, Na<=0.4) [RHS<=0.2]` | #16061, #16062, #16149, #16152, #16278 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.2 | #16165 `K <- (Al<=0.4, Ca<=0, Na<=0, Si<=0.1) [RHS<=0.2]` | #16168, #16187, #16209 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 11 | #16481 `Ca <- (RI<=1.5) [RHS<=11]` | #16479, #16482, #16483, #16484 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #16486 `Ca <- (Al<=0.7) [RHS<=10]` | #16490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16502, #16505 | condizione ridondante × 2 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16493, #16494, #16503, #16507 | condizione ridondante × 4 |
| RHS=Ca, soglia 9 | #16496 `Ca <- (Mg<=1.5, Na<=1.5) [RHS<=9]` | #16497, #16499 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #16504 `Ca <- (Al<=1, Si<=1.5) [RHS<=9]` | #16506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16510, #16520, #16530, #16533 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16535 `Ca <- (K<=1.3, Si<=1) [RHS<=8]` | #16512, #16515, #16536 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16528 `Ca <- (Al<=0.9, Si<=1.5) [RHS<=8]` | #16513 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16519 `Ca <- (Al<=1.5, Si<=1.5, Type<=4) [RHS<=8]` | #16524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16521, #16527 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #16537 `Ca <- (Al<=0.6, Mg<=1.5) [RHS<=8]` | #16538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16539 `Ca <- (Al<=0.4, ID<=15, Na<=0.7) [RHS<=7]` | #16560 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16546, #16580, #16581, #16585, #16610, #16627 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16542, #16548, #16586, #16602, #16608, #16614, #16628 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 7 | #16544 `Ca <- (Al<=1.5, Mg<=1.5, Na<=1.5) [RHS<=7]` | #16584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16547 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #16589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16557 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #16551, #16554 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16552 `Ca <- (Ba<=0, K<=1.5, Si<=0.7) [RHS<=7]` | #16556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16558 `Ca <- (Al<=0.5, ID<=15, K<=0.5, Na<=0.7) [RHS<=7]` | #16559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16611 `Ca <- (K<=1.2, Na<=1.5, Si<=1.5) [RHS<=7]` | #16561 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16604 `Ca <- (ID<=5) [RHS<=7]` | #16563 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16568 `Ca <- (Al<=0.8, Na<=0.3, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16572 `Ca <- (Al<=1.5, Si<=0.7, Type<=4) [RHS<=7]` | #16578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16574 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #16573, #16577 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16575 `Ca <- (ID<=13, K<=0.3) [RHS<=7]` | #16576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16587 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #16617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16603, #16612 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16594, #16597 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16596 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #16598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16609 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16618 `Ca <- (Al<=0.5, ID<=15, K<=0.2) [RHS<=7]` | #16620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16683, #16756 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16808 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #16632, #16633, #16674, #16751, #16752, #16754 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16771, #16810 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16733 `Ca <- (Al<=0.2, Mg<=1.5, Type<=4) [RHS<=6]` | #16639, #16699 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16691 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #16640 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16641 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #16642, #16718 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16812 `Ca <- (Na<=1, Si<=0.2, Type<=4) [RHS<=6]` | #16645, #16648, #16678, #16716, #16720 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16649, #16803 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16650 `Ca <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=6]` | #16677, #16709, #16711, #16712, #16731, #16786 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #16654 `Ca <- (Al<=1.1, Ba<=2, Mg<=1.5, Si<=1.5) [RHS<=6]` | #16651, #16722, #16734, #16762, #16764, #16788 | sbilanciata × 6 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16653 `Ca <- (Al<=1.5, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=6]` | #16780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16655 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #16680, #16758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16656 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16657 `Ca <- (Al<=0.7, K<=1.3, Na<=1.2, Si<=1.5) [RHS<=6]` | #16661, #16663 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16773 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #16658, #16659, #16664, #16723 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16665, #16666, #16763, #16774 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16761 `Ca <- (Mg<=1.5, Na<=0.6, Si<=1.2) [RHS<=6]` | #16662, #16694, #16746, #16747, #16770, #16776, #16811 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16778 `Ca <- (K<=0.3, Na<=1.5, Si<=0.9) [RHS<=6]` | #16667, #16775, #16777 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16784 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=1.5) [RHS<=6]` | #16672 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16749 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.1, Type<=0) [RHS<=6]` | #16673, #16745, #16748, #16794 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16735 `Ca <- (Al<=1.5, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #16675, #16740, #16781 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16676 `Ca <- (ID<=4, Na<=1.5) [RHS<=6]` | #16689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16729 `Ca <- (ID<=15, K<=1.3, Na<=0.8, Si<=1.5) [RHS<=6]` | #16693 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16695, #16721, #16726, #16732, #16744, #16782 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16725, #16783 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16708, #16728, #16802 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16730 `Ca <- (ID<=15, K<=1.3, Na<=1, Si<=0.9) [RHS<=6]` | #16710 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16714 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #16737 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16736 `Ca <- (Al<=1, Ba<=0, Na<=1.4, Si<=0.6) [RHS<=6]` | #16742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16738 `Ca <- (Al<=0.7, Ba<=0, Na<=1.2, Si<=1.5) [RHS<=6]` | #16741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16753 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16766 `Ca <- (Al<=0.2, Ba<=2, K<=0.8, Si<=1.1) [RHS<=6]` | #16793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16767 `Ca <- (Al<=0.7, Ba<=1, K<=0.3, Si<=1.1) [RHS<=6]` | #16800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16768 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #16769, #16798, #16799 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16814 `Ca <- (Al<=1.5, ID<=4, Na<=0.4) [RHS<=5]` | #17113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16817, #16960 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #16818, #17192 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16952 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #16819 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16832 `Ca <- (Al<=0.4, Na<=1.3, Si<=0.1) [RHS<=5]` | #16822, #17041 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17057 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #16824 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17184 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #16825, #16863, #17045, #17147 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #16827, #16846, #16933, #17004, #17020, #17065, #17081 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #17076 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16992 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #16830, #16853, #16917, #16932, #16943, #17019 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16836, #16838, #16910, #16911, #16955, #17056, #17094, #17098, #17175, #17197, #17198, #17199 | condizione ridondante × 12 |
| RHS=Ca, soglia 5 | #16839 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.5, Type<=4) [RHS<=5]` | #16881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #17059, #17072 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16842 `Ca <- (Mg<=1.5, Si<=1.4, Type<=1) [RHS<=5]` | #16901, #16905, #17092, #17143, #17160, #17168 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16886 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #16843, #16869, #16870, #16906, #16909, #16924, #16925, #17106, #17109, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16844 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #16921, #17031, #17154 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16997 `Ca <- (Al<=1, Mg<=1.5, Na<=0.3) [RHS<=5]` | #16845, #16897 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16847 `Ca <- (Al<=0.2, Ba<=0, Si<=0) [RHS<=5]` | #17003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17071 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Si<=0.6) [RHS<=5]` | #16848 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17178 `Ca <- (Ba<=0, ID<=12, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16850, #16851, #16852 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17131 `Ca <- (ID<=12, K<=1.3, Na<=0.4, Si<=0.8) [RHS<=5]` | #16856, #16874, #16875, #16877, #16974, #16975, #16976, #16977, #17128 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16857, #16985, #17118, #17127, #17193, #17195 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16865 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #16858 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16859 `Ca <- (Al<=0.5, K<=0.1, Na<=1.1, Type<=0) [RHS<=5]` | #16887 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16860, #16862, #16916, #16969, #16972 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #16864 `Ca <- (Al<=0, Na<=1.5, Type<=0) [RHS<=5]` | #16867, #16964, #16996 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16908 `Ca <- (K<=1, Mg<=1.2, Si<=1.5, Type<=4) [RHS<=5]` | #16871, #16883, #16884, #16907, #16926, #16999, #17000, #17002, #17013, #17014, #17017, #17107 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ca, soglia 5 | #17015 `Ca <- (Al<=1.5, Ba<=0, Mg<=1.5, Si<=1.4) [RHS<=5]` | #16872, #17001, #17016, #17075 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16873 `Ca <- (Al<=0.4, ID<=15, K<=0.5, Na<=1.5, Si<=1.5) [RHS<=5]` | #16973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17187 `Ca <- (ID<=15, Na<=1, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17010, #17089 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #16878, #17100, #17172 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16879, #16880, #16882, #17200 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17050 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #16888, #17051 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17053 `Ca <- (K<=0.3, Na<=0.4, Si<=1.5, Type<=0) [RHS<=5]` | #16889 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16970 `Ca <- (Al<=0.4, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16890 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16967 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16892, #16971, #17049, #17052 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16918 `Ca <- (Al<=0.8, Na<=1.5, Si<=0, Type<=0) [RHS<=5]` | #16893, #16922, #17046 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #17047 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17170 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17171, #17173 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17159 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=5]` | #16898, #17125 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16899, #16930, #16946, #16994, #17060, #17156 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #16902, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16947 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.5) [RHS<=5]` | #16903, #16998 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16912 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #17024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16913 `Ca <- (Al<=0.5, Na<=0.4, Si<=0.7, Type<=1) [RHS<=5]` | #17021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16914 `Ca <- (Al<=0.4, Na<=0.9, Si<=0.7, Type<=1) [RHS<=5]` | #17026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16915 `Ca <- (Al<=0.3, Na<=1.5, Si<=0.5, Type<=1) [RHS<=5]` | #17018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16920 `Ca <- (Al<=0.5, Na<=0.9, Si<=0.3, Type<=1) [RHS<=5]` | #17030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16929 `Ca <- (K<=1.2, Na<=0.6, Si<=0.2) [RHS<=5]` | #16923, #16993, #17033 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16927, #16958, #17103 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16931, #16939, #16948, #16956, #16957, #16991, #17034, #17037, #17038, #17095, #17145 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17023, #17032, #17155 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #16995, #17022, #17029 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16938 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9) [RHS<=5]` | #16940, #16941, #17035, #17036, #17039, #17120 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16945 `Ca <- (K<=0.3, Na<=0.4, Si<=1.4) [RHS<=5]` | #16944, #17070 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17163 `Ca <- (Mg<=1.5, Na<=0.9, Si<=1.4, Type<=2) [RHS<=5]` | #16954, #17093, #17105, #17144, #17146, #17165, #17169, #17176 | sbilanciata × 8 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16959 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16990, #17054, #17091 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16962 `Ca <- (Al<=0.5, ID<=15, K<=0.1) [RHS<=5]` | #17055 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16963 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #16966 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16979 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16981, #17132 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17191 `Ca <- (ID<=15, Na<=0.5, Si<=0.3) [RHS<=5]` | #16988 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17006 `Ca <- (Al<=0.4, K<=0.5, Si<=0) [RHS<=5]` | #17007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17008 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #17040, #17043, #17112 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17011 `Ca <- (ID<=15, K<=0.4, Si<=0.3) [RHS<=5]` | #17086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17027 `Ca <- (Al<=0.4, K<=0.4, Na<=0.9, Si<=1.4) [RHS<=5]` | #17042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17061 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #17180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17062 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #17102 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17067 `Ca <- (K<=1.5, Mg<=0, Na<=0.5) [RHS<=5]` | #17158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #17141, #17142 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17079 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #17137 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17082 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #17090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17196 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Type<=3) [RHS<=5]` | #17096, #17097 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17104 `Ca <- (ID<=1, K<=1.5, Mg<=1.5) [RHS<=5]` | #17116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17114 `Ca <- (ID<=13, K<=0.5, Na<=0) [RHS<=5]` | #17194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17182 `Ca <- (ID<=15, K<=1, Mg<=1.5, Type<=0) [RHS<=5]` | #17124, #17126, #17181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130, #17185 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17135 `Ca <- (Al<=0.4, Ba<=0, Na<=0.9, Si<=0.7) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17202 `Ca <- (Al<=0, ID<=9, Na<=1.5) [RHS<=4]` | #17409, #17539, #17540 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17624 `Ca <- (Al<=1.5, ID<=1, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17203 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17439 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17364 `Ca <- (K<=0.2, Na<=0, Si<=1.4) [RHS<=4]` | #17206, #17220, #17365, #17431, #17499, #17535, #17577 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17208, #17285, #17334, #17363, #17370, #17429, #17533, #17610 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17476 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17210 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #17442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17432 `Ca <- (Na<=0.1, Si<=0.2, Type<=4) [RHS<=4]` | #17212, #17366, #17536 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17273, #17275, #17323, #17327, #17328, #17336, #17457, #17558, #17559, #17565, #17617, #17619, #17649, #17652, #17667 | condizione ridondante × 15 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17284 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #17216, #17332, #17356, #17475, #17557, #17560, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17217 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.3, Type<=2) [RHS<=4]` | #17254, #17422, #17471, #17548 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17606, #17645 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287, #17477 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17594 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #17222 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17224 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17520 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=1) [RHS<=4]` | #17230 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17658 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17657 `Ca <- (Ba<=0, ID<=15, Na<=0.5, Si<=0.3) [RHS<=4]` | #17237 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17369 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #17238, #17368, #17371, #17478, #17480, #17486 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17240, #17397, #17398, #17399, #17400 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17502 `Ca <- (Al<=0.1, ID<=11, K<=1.4, Na<=0.3) [RHS<=4]` | #17241, #17316, #17403 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17638 `Ca <- (Ba<=0, Mg<=1.5, Si<=1.4, Type<=2) [RHS<=4]` | #17246, #17278, #17342, #17445, #17461, #17464, #17467, #17468, #17531 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17456 `Ca <- (Al<=0.9, Ba<=2, Mg<=1.2, Si<=0.7) [RHS<=4]` | #17247, #17249, #17357, #17463 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17339 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=4]` | #17248, #17276, #17280, #17283, #17362, #17450, #17501, #17564, #17671 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17466 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #17250, #17527, #17532 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17563 `Ca <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.5) [RHS<=4]` | #17252, #17274, #17277, #17322, #17324, #17601, #17654 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253, #17426 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17562 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=4]` | #17255, #17653 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17256, #17425, #17472 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17424 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=4]` | #17257, #17621 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17626 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Si<=1) [RHS<=4]` | #17259, #17317, #17394, #17395 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17260, #17396 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17583 `Ca <- (ID<=15, K<=1.5, Na<=1, Si<=0.2) [RHS<=4]` | #17262, #17263, #17265, #17266, #17267, #17268 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #17584 `Ca <- (ID<=14, K<=0.4, Na<=1.1, Si<=0.3) [RHS<=4]` | #17269, #17270, #17272, #17582, #17585 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17521 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=4]` | #17279, #17428, #17473, #17474 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17550 `Ca <- (K<=1.3, Mg<=0, Na<=0.9, Type<=2) [RHS<=4]` | #17281, #17511, #17551, #17554 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17465 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #17282 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17485 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #17286, #17299, #17352, #17484 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17302, #17492 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17354, #17355, #17493 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17303, #17304, #17487 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17291 `Ca <- (Al<=0.5, K<=0.4, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17347 `Ca <- (Al<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17294 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297, #17488, #17495 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17300, #17498, #17500 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17392 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=4]` | #17301 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17308, #17662 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17592 `Ca <- (Al<=0.1, Ba<=0, Na<=1.5, Si<=0.1) [RHS<=4]` | #17313, #17315, #17596, #17675 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17374 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #17314 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17427, #17602, #17620 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17333 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.5, Type<=2) [RHS<=4]` | #17321, #17325, #17326, #17330, #17338, #17443, #17444, #17446, #17451, #17510, #17544, #17545, #17598, #17611, #17615, #17636, #17637, #17672 | condizione ridondante × 9; sbilanciata × 9 |
| RHS=Ca, soglia 4 | #17335 `Ca <- (K<=0.8, Mg<=0.7, Si<=1.5, Type<=4) [RHS<=4]` | #17447, #17666 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17556 `Ca <- (K<=1, Mg<=1.5, Na<=1, Si<=1.5) [RHS<=4]` | #17337, #17358, #17360, #17469, #17530, #17543, #17555, #17561, #17668, #17669 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17391, #17604, #17640 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17462 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17341, #17646 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17600, #17643 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17384 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]` | #17361, #17380, #17382, #17553, #17605, #17641, #17642, #17655, #17670 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17483 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17375 `Ca <- (Ba<=1, K<=0.2, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17523 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17376, #17549 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17385 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17387, #17388, #17603, #17644 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17435 `Ca <- (Na<=1, Si<=0, Type<=0) [RHS<=4]` | #17393, #17519 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17401 `Ca <- (Al<=0.6, ID<=12, Na<=1.5, Si<=0.3, Type<=0) [RHS<=4]` | #17402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17507 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.1) [RHS<=4]` | #17404, #17633 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17537 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #17405 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17406 `Ca <- (Al<=0.1, ID<=15, Na<=0.4, Si<=1.1) [RHS<=4]` | #17504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17411, #17664 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17622 `Ca <- (Mg<=1.5, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #17414, #17415, #17623 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17417 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=4]` | #17421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17418 `Ca <- (Ba<=2, Mg<=0.3, Na<=1.5, Si<=0.2) [RHS<=4]` | #17639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17441 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=4]` | #17575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17460 `Ca <- (Al<=1.5, Ba<=0, Mg<=1.5, Si<=0.5) [RHS<=4]` | #17448, #17449, #17458, #17528 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588, #17634 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17459 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Si<=1.1) [RHS<=4]` | #17529 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17503 `Ca <- (Al<=0.1, ID<=15, K<=0.2, Na<=1.5) [RHS<=4]` | #17632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17534 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #17512, #17591 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17659 `Ca <- (Al<=0, Si<=0.2) [RHS<=4]` | #17514 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17566 `Ca <- (ID<=15, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17578 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17586 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17587 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17579 `Ca <- (ID<=15, K<=0.3, Na<=1.1, Si<=1.4) [RHS<=4]` | #17580, #17581 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17677 `Ca <- (Al<=0, ID<=9, Na<=1.3) [RHS<=3]` | #17679, #17918, #17996, #17999, #18000, #18397, #18398, #18401, #18723, #18724 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #17681 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.5, Type<=0) [RHS<=3]` | #17682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17705, #18755, #18930 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17992 `Ca <- (Al<=0.8, ID<=14, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17684, #17975, #17986, #18473, #18700, #18705, #18708 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17685, #17777, #17990, #18292, #18503, #18758 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18303 `Ca <- (ID<=15, K<=1.5, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=3]` | #17686, #18300 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17710 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #17687, #18480, #18753, #19110 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17688 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #18565 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17689 `Ca <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2) [RHS<=3]` | #17696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18316 `Ca <- (Al<=0.1, K<=0.8, Mg<=1.3, Na<=1.4) [RHS<=3]` | #17690, #17781, #17782, #17788, #18012, #18028, #18029, #18078, #18213, #18241, #18242, #18244, #18329, #18687, #18938, #18939, #18977, #19042, #19116, #19122, #19123 | condizione ridondante × 13; sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17692 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17693, #18514 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18866 `Ca <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=3]` | #17694 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18452 `Ca <- (Al<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17695, #17764, #18453 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17697 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #18276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18421 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #17698, #17955, #18270, #18271, #18272, #18550, #18674, #18738, #18739, #18740, #18750, #18775, #18776, #18777, #18778, #18944, #18945, #18994, #19052, #19053, #19054 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17702 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #17699, #18349 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18422 `Ca <- (Na<=0, Si<=0.3, Type<=2) [RHS<=3]` | #17700, #17881, #18231, #18337, #18454, #18868, #18950, #19082 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18344 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #17703, #17721, #17932, #18216, #18410, #18546, #18559, #18742, #18780 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #17707, #18309 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17708 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #18481, #18891 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #17711, #18858 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19111 `Ca <- (ID<=15, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #17712, #17713, #17995, #18859, #18861, #18863, #19104, #19112 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #17714, #18476, #18494, #18761, #18887 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #18607, #18997 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #17914, #18138, #18150, #18166, #18180, #18249, #18252, #18265, #18595, #18835, #18971, #18978, #18982, #18993, #18998 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17717, #17793, #17794, #18077, #18107, #18173, #18184, #18980, #18983, #18989, #18990, #18991 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17778 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #17720, #17779, #18228, #18659 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18666 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #17726 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19095 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #17727, #17728 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19097 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #17729 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17730 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Na<=1.5, Si<=0.5) [RHS<=3]` | #17741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17731 `Ca <- (Al<=0.5, Ba<=0, ID<=10, Na<=1.5, Si<=0.3) [RHS<=3]` | #17732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18663 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #17733 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19098 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19100 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #17737, #17742, #17743 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18671 `Ca <- (Al<=0.4, Ba<=0, ID<=3, Si<=0.5) [RHS<=3]` | #17738 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17739 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.4, Si<=0.5) [RHS<=3]` | #18729 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18665 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Si<=0.7) [RHS<=3]` | #17740, #17784 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18670 `Ca <- (Al<=1, Ba<=0, ID<=9, Si<=0.1) [RHS<=3]` | #17746 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17749 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #18849 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #18372, #18386, #18387 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18364 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18853 `Ca <- (ID<=13, K<=0.2, Na<=0) [RHS<=3]` | #17752, #17991, #18474, #18856, #18877, #19109 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17753 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #18004, #18373, #18383, #18384 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17755 `Ca <- (ID<=15, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #18890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18488 `Ca <- (ID<=3, K<=1.5, Si<=0.3) [RHS<=3]` | #17756, #18889 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19113 `Ca <- (ID<=7, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #17757, #19033 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17907 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17901 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17761, #17877, #18080, #19000 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17765 `Ca <- (Al<=0.1, K<=0, Na<=1.5, Type<=0) [RHS<=3]` | #17894, #18358, #18576 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17766 `Ca <- (Al<=0.3, K<=0, Na<=1.4, Type<=0) [RHS<=3]` | #17768, #17880, #17893, #17908, #17909, #18598 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17767 `Ca <- (Al<=0.1, K<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #18362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18496 `Ca <- (ID<=13, K<=1, Mg<=0.9, Na<=1.3) [RHS<=3]` | #17769, #17770, #17771, #17773, #17774, #17775, #17776, #18286, #18293, #18298, #18299, #18301, #18302, #18304, #18492, #18493, #18495, #18504, #18696, #18706, #18707, #18711, #18712, #18715 | condizione ridondante × 13; sbilanciata × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17772, #18709 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17780 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #18239 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17783, #17787, #18258, #18336, #18515, #18521, #18942, #18948 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18404 `Ca <- (Ba<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17785, #18519, #19035 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17789, #19124 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #19102 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17795, #17929, #17958, #18112, #18433, #18460, #18819, #18921, #18926 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19034 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #17796, #17797, #17798, #17806, #17807, #18682, #18683, #18893, #18895 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17799, #17800, #17935, #18031, #18113, #18114 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17823, #18062 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18194 `Ca <- (Al<=1.2, Ba<=2, Mg<=0.1, Na<=1, Type<=1) [RHS<=3]` | #17802, #17803, #18192, #18900, #18961 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19037 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #17804, #18684, #18689, #18910, #18917, #18928 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17805, #17926, #18148, #18149, #18247, #18447, #18461, #19040 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18417 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #17808, #17818, #17957, #18406, #18567, #18816, #18831 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #17809, #18785 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17822 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #17810, #18920 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19039 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #17811, #17924, #17930, #17945, #18086, #18527, #18543, #18551, #18552, #18554, #18919 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #18402 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=3]` | #17812 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18836 `Ca <- (K<=1, Mg<=1.5, Na<=1.5, Si<=0.1) [RHS<=3]` | #17813, #17815, #18139, #18146, #18178, #18179, #18253, #18833 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18250 `Ca <- (Al<=0.9, K<=1.1, Mg<=0.4, Si<=0.1) [RHS<=3]` | #17816, #18137, #18256, #18807, #18834 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #17817, #18599, #18648 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17820 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.3, Si<=1.4, Type<=2) [RHS<=3]` | #17819, #18439, #18915, #18924 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.7, Type<=2) [RHS<=3]` | #17821, #18052, #18130 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18557 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1.5, Si<=1.5) [RHS<=3]` | #17824, #17952, #18549, #18566 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18095 `Ca <- (Al<=0.6, Ba<=1, K<=1, Mg<=1.1, Na<=1.4, Si<=1.5) [RHS<=3]` | #17825, #17829 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #17826, #18335, #18779, #19041 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18827 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.4, Si<=1) [RHS<=3]` | #17827, #17828, #18039, #18043, #18102, #18350, #18802 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17830, #18115, #18424, #18425, #18432 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18171 `Ca <- (K<=1.3, Mg<=0.9, Si<=1, Type<=1) [RHS<=3]` | #17831, #17832, #18103, #18104, #18127, #18135, #18136, #18142, #18172, #18181, #18185 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18170 `Ca <- (K<=1.3, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #17833, #18045, #18147, #18151, #18441, #18458, #18624, #19121 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18804 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.2, Si<=0.9) [RHS<=3]` | #17834, #17923, #17938, #17939, #18032, #18040, #18044, #18048, #18064, #18084, #18085, #18089, #18098, #18183, #18187, #18437, #18803, #18805 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19020 `Ca <- (Al<=0.2, ID<=11, K<=1.5, Si<=0.5) [RHS<=3]` | #17835, #18002, #19021 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17836 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17837 `Ca <- (Al<=0.5, ID<=12, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19026 `Ca <- (Al<=0.5, ID<=9, K<=1.5, Si<=0.3) [RHS<=3]` | #17838, #19027 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19003 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=3]` | #17839, #18285, #18369, #18376 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17997 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #17840, #18390, #19006 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17842 `Ca <- (Al<=0.9, ID<=11, K<=0.2, Na<=0.7, Si<=1.5) [RHS<=3]` | #17843, #17844 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18635 `Ca <- (Al<=0.9, ID<=14, K<=0.1, Na<=0.8) [RHS<=3]` | #17845, #18884 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19019 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Si<=0.7) [RHS<=3]` | #17846, #18001, #18377, #18378 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18630 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1.3) [RHS<=3]` | #17847, #18396, #18632, #19009 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18879 `Ca <- (ID<=10, K<=0.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17849, #17850, #17851, #17853 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18484 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #17852, #17854, #17856, #18155, #18871, #18881 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17855 `Ca <- (Al<=0.6, ID<=12, K<=1.5, Na<=1.5, Si<=0.1) [RHS<=3]` | #18284 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18619 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #17861, #17903 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18449 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #17864, #18221, #19073 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17866, #17896, #17898, #17900 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17867 `Ca <- (Al<=0.2, K<=0.2, Na<=0.8, Si<=1.5, Type<=0) [RHS<=3]` | #17868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18608 `Ca <- (K<=0.1, Na<=1.5, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18359 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18237 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17872 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17873 `Ca <- (Al<=0.3, K<=0.2, Na<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17874 `Ca <- (Al<=0.4, K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #17911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17878, #17879, #17888, #17897, #18611 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17882 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.9, Type<=2) [RHS<=3]` | #17884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18574 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #17883 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #17885, #17934, #18601 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17886, #17887 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18615 `Ca <- (K<=0.4, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #18609, #18610 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17917 `Ca <- (Al<=0.5, Mg<=0.3, Si<=0) [RHS<=3]` | #17892, #18218, #18225, #18264, #18418, #18593, #19074, #19090 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17895 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18243 `Ca <- (Al<=0.1, K<=0, Mg<=1.5, Si<=1.5) [RHS<=3]` | #17899 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17905, #17906, #18616 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18230 `Ca <- (Al<=0.6, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #17910 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #19084 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17913 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #18222, #18255, #18985, #19089 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17956 `Ca <- (Ba<=1, K<=0.8, Mg<=1.5, Na<=1.1, Si<=1.2) [RHS<=3]` | #17919, #18083, #18087, #18091, #18092, #18429 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18409 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.6, Si<=1) [RHS<=3]` | #17920, #17921 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17925, #17951, #18058, #18116, #18140, #18444, #18846 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #17927, #18059, #18074, #18125, #18815, #19130 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #17942, #17943, #18100, #18442, #18547, #18560 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18541 `Ca <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1.5, Si<=1.5) [RHS<=3]` | #17936, #17946, #17947, #18093 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18812 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.7, Si<=0.9) [RHS<=3]` | #17937, #17940, #18030, #18053, #18054, #18055, #18063, #18109, #18126, #18153, #18436, #18810, #18828, #18840 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #19038 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #17941, #18553, #18678, #18693 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17944 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.6) [RHS<=3]` | #18690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #17948, #18060, #18434 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17949, #17954, #18141, #18445, #18446, #18844, #18923, #18927 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17950, #18167, #18174, #18248, #18440, #18463, #18464, #18830 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18731 `Ca <- (K<=1.3, Mg<=0, Na<=1.3, Type<=1) [RHS<=3]` | #17953, #18111, #18528, #18530, #18542, #18732, #18817, #18843 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #19032 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=1.1, Type<=0) [RHS<=3]` | #17959 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18419, #18597 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18852 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #17961, #17962, #18287, #18499, #18699, #18854, #18885 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18857 `Ca <- (ID<=1, K<=0.3, Na<=1.5) [RHS<=3]` | #17963, #18490 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17964 `Ca <- (Al<=1.2, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17965 `Ca <- (Al<=1.2, ID<=5, Mg<=1, Na<=1.1) [RHS<=3]` | #18581 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19002 `Ca <- (Al<=0.1, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #17966, #17985, #18381, #19005 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17967 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1.5) [RHS<=3]` | #18379 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17969 `Ca <- (Al<=1.2, ID<=6, Mg<=1.5, Na<=0.3) [RHS<=3]` | #18468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #17971, #18305, #18470, #18471, #18584 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17972 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17973 `Ca <- (Al<=0.5, ID<=8, Mg<=1.5, Na<=0.3) [RHS<=3]` | #18394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17974, #18291, #18501, #18703 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17980 `Ca <- (Al<=0.9, ID<=15, Mg<=0.3, Na<=1.1) [RHS<=3]` | #17981, #17984, #18506, #18507, #18511, #18713 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17982 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17988 `Ca <- (Al<=1.2, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=3]` | #18509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17989 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.7) [RHS<=3]` | #18862 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #18006 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18263 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #18007, #18374, #19029 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18456 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #18009, #18353, #19086 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18011 `Ca <- (Al<=0.2, K<=0.8, Mg<=1, Na<=1.4, Si<=1.5) [RHS<=3]` | #18033, #18075, #18088, #18620, #18964, #19115 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18322 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Na<=1.5) [RHS<=3]` | #18013, #18014, #18765, #18772, #18800, #18965, #19117 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #19075 `Ca <- (Al<=0.2, Mg<=0.9, Na<=1.2, Si<=0.1) [RHS<=3]` | #18015, #18056, #18986, #19133 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18809 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=3]` | #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18105, #18106, #18131, #18133, #18152, #18169, #18751, #18769, #18788, #18841, #18842, #19119, #19127 | condizione ridondante × 16; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18018 `Ca <- (Al<=0.6, K<=0.6, Mg<=1.5, Na<=1.1, Si<=1) [RHS<=3]` | #18071, #18097, #18101 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18019 `Ca <- (Al<=0.5, K<=0.6, Mg<=1.5, Na<=1.2, Si<=1) [RHS<=3]` | #18096, #18770, #18962 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18333 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18021, #18767, #19118 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18328 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.5, Na<=1) [RHS<=3]` | #18022, #18023, #18027, #18035, #18768, #18792 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18799 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=1, Type<=3) [RHS<=3]` | #18024, #18771, #18774, #18963, #18968 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #18026, #18046, #18049, #18090, #18108, #18430, #18431, #18435, #18457, #18459, #18621, #18623, #18625, #18627, #18811, #19132 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18034 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #18042, #19129 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18821 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.1, Si<=1.3) [RHS<=3]` | #18036, #18037, #18066, #18072, #18123, #18132, #18736, #18789 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18822 `Ca <- (K<=0, Mg<=1.5, Na<=1.4, Si<=1.5) [RHS<=3]` | #18038, #18129, #18733 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19134 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Si<=0.9, Type<=1) [RHS<=3]` | #18041, #19120 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18829 `Ca <- (K<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=3]` | #18047, #18118, #18128, #18182, #19128, #19131 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18746 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=3]` | #18057, #18073, #18124, #18345, #18745, #18748, #18781, #18782, #18783, #18826, #19060, #19061 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18820 `Ca <- (K<=0.5, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=3]` | #18061, #18110, #18144, #18426, #18427, #18428, #18438, #18832 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18067 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=3]` | #18563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18069 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #18564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18334 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.5, Na<=0.3) [RHS<=3]` | #18070, #18099, #18330, #18338, #18773 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18076 `Ca <- (Al<=1.4, K<=1.2, Mg<=0, Na<=0.7, Si<=1.5) [RHS<=3]` | #18531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18992 `Ca <- (Mg<=0.7, Na<=0.1, Si<=1.4, Type<=3) [RHS<=3]` | #18079, #18558, #19087, #19088 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #18081, #18952 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #18120, #18269, #18415, #18730, #18943, #18996 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18673 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18121, #18122, #18845 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18134 `Ca <- (K<=0.9, Mg<=0.4, Na<=1.5, Si<=1.5, Type<=1) [RHS<=3]` | #18143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18154 `Ca <- (ID<=15, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18162, #18164 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18876 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=3]` | #18156, #18158 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #18157, #18159, #18283, #18875 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18510 `Ca <- (ID<=15, K<=0.5, Mg<=1.5, Na<=0.7) [RHS<=3]` | #18160, #18281, #18717 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18878 `Ca <- (ID<=12, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=3]` | #18161, #18163, #18288, #18289, #18500, #18638, #18710, #18874, #19071 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #18165 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18175 `Ca <- (K<=0, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=3]` | #19126 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18176 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #18351, #18352, #18743, #18744, #19055, #19056, #19125 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18974 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #18188, #18676, #18692, #18787, #18932, #18956, #18976, #18984, #19114 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18190 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=1.3, Type<=2) [RHS<=3]` | #18207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18784 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #18195, #18214 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18196 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.8, Type<=3) [RHS<=3]` | #18901, #18905 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18197 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=1.3, Type<=2) [RHS<=3]` | #18217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18198 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=1.3, Type<=1) [RHS<=3]` | #18791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18199 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=1.3, Type<=3) [RHS<=3]` | #18200, #18201, #18902, #18906, #18913 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18319 `Ca <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.9) [RHS<=3]` | #18202, #18532, #18534, #19049 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18318 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.6, Na<=0.9) [RHS<=3]` | #18203, #18947, #18966, #19047 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18206 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.5, Na<=1.3, Type<=3) [RHS<=3]` | #18204, #18958, #19048 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18346 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.2) [RHS<=3]` | #18209, #18790 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18210 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.3, Type<=5) [RHS<=3]` | #18793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18794 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #18211, #18798 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18212 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.3, Na<=1.3, Type<=1) [RHS<=3]` | #18795, #18796 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19044 `Ca <- (Al<=0.5, Ba<=1, K<=1.1, Mg<=0.2, Na<=1) [RHS<=3]` | #18215, #19065 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18420 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #18219 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #18571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18226, #18937, #19076 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #18233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18518 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #18246, #18414 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18273 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18332, #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #19058 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18277 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=3]` | #18275, #18278 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19068 `Ca <- (Al<=0.9, ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=3]` | #18280, #18282 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18491 `Ca <- (ID<=13, K<=1.4, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18290, #18295, #18296, #18502, #18702, #18704 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18475 `Ca <- (ID<=13, Mg<=0.7, Na<=0.3, Si<=1.5) [RHS<=3]` | #18294, #18472, #19103 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18306 `Ca <- (Ba<=1, ID<=4, Mg<=1.5, Na<=1.5, Si<=1.4) [RHS<=3]` | #18297, #18929 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18307 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Na<=1.3, Si<=1.4) [RHS<=3]` | #18308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18311 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.1, Type<=1) [RHS<=3]` | #18728 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19096 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=3]` | #18312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18317 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18315, #19043 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18797, #19063 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #19046 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18331, #18354, #18967, #19045, #19062 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18341 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.3, Na<=0.6) [RHS<=3]` | #18340, #18342, #19059 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18343 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18348, #18935, #19072, #19083 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18533 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18357 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18365 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18466 `Ca <- (Al<=0.1, K<=0, Si<=0.1) [RHS<=3]` | #18367, #18851 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18371 `Ca <- (Al<=1, ID<=14, Na<=1.2, Si<=0.1, Type<=0) [RHS<=3]` | #18385, #18388, #18389 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19017 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Si<=0.6) [RHS<=3]` | #18380 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #18400, #19013 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18562 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18405 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #18411, #18555, #18556 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18413 `Ca <- (Ba<=2, Mg<=0.5, Na<=0.2, Si<=0.1) [RHS<=3]` | #18561 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18443 `Ca <- (Ba<=2, K<=1.4, Mg<=1.5, Na<=0.4, Si<=0.4, Type<=5) [RHS<=3]` | #18925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18462 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #18691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18477 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #18478, #18645, #18888, #19025 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #19023 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18497 `Ca <- (ID<=15, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #18870, #18883 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18508 `Ca <- (ID<=15, K<=0.4, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18512, #18716, #18718 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18513 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #18520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19078 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #18516, #19093 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18522 `Ca <- (Al<=0.5, Ba<=2, Mg<=1.5, Na<=0.3, Si<=0.3) [RHS<=3]` | #18656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18523 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=3]` | #18677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18525 `Ca <- (Al<=0.8, Ba<=1, Mg<=0, Na<=1.4, Si<=1.4) [RHS<=3]` | #18524, #18526, #18529, #18536, #18539, #18540, #18544, #18548, #18918 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18535 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=3]` | #18537, #19050 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18568 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #18580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18578 `Ca <- (Al<=0.4, K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #18655 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18636 `Ca <- (Al<=0.3, ID<=2, K<=0.3, Na<=1.5) [RHS<=3]` | #18582, #18695 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18592 `Ca <- (Al<=0.8, Ba<=0, ID<=14, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18585, #18588, #18591, #18764 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18586 `Ca <- (Al<=1.2, Ba<=0, ID<=9, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18587, #18649, #18650 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18589 `Ca <- (Al<=1, Ba<=0, ID<=15, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18727 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18988 `Ca <- (Mg<=1.5, Na<=0.4, Si<=1, Type<=0) [RHS<=3]` | #18603, #18931 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #18617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18973 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #18613, #18808 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18686 `Ca <- (Al<=0.5, Ba<=0, Mg<=1.5, Si<=1, Type<=2) [RHS<=3]` | #18622 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18694 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1, Type<=3) [RHS<=3]` | #18626 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #19008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18631 `Ca <- (Al<=0.1, ID<=15, K<=0, Na<=1.5) [RHS<=3]` | #19010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18641 `Ca <- (Al<=0.5, ID<=15, K<=0, Na<=1.1) [RHS<=3]` | #18642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18652 `Ca <- (Ba<=0, K<=0.9, Mg<=0.2, Na<=1.3, Type<=2) [RHS<=3]` | #18651, #18959, #18960 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18680 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #18679, #18681, #18909, #18914 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18979 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #18685, #18908, #18916, #18936, #18949, #19094 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #19080 `Ca <- (Al<=0, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=3]` | #18688 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18698 `Ca <- (Al<=0.3, ID<=15, K<=0.9, Mg<=1, Na<=1.5) [RHS<=3]` | #18697, #18714, #18869 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18726 `Ca <- (Al<=0.4, ID<=2, Si<=0.5) [RHS<=3]` | #19012 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18752 `Ca <- (K<=1.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #18951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18762 `Ca <- (Ba<=1, ID<=13, K<=1.5, Mg<=1.5, Na<=1.1) [RHS<=3]` | #18760, #18763, #18957 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18766 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18801 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.7, Type<=4) [RHS<=3]` | #19066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18860 `Ca <- (Al<=1.1, ID<=15, Mg<=0.3, Na<=1.3, Type<=0) [RHS<=3]` | #18864, #18865 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18912 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.7, Na<=1.4, Si<=1.5, Type<=3) [RHS<=3]` | #18894, #18907, #18911 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18896 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.7, Na<=1.1, Si<=1, Type<=3) [RHS<=3]` | #18898, #18899, #18903 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18897 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=1.2, Si<=1, Type<=3) [RHS<=3]` | #18904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18946 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.6, Type<=4) [RHS<=3]` | #19077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18954 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.3, Type<=0) [RHS<=3]` | #18955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18981 `Ca <- (Al<=0, Mg<=1.5, Si<=0.9, Type<=4) [RHS<=3]` | #19081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19015 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=0.7) [RHS<=3]` | #19016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19024 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Si<=0.3) [RHS<=3]` | #19028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19069 `Ca <- (Al<=0.1, ID<=15, K<=0.2, Na<=1.5, Type<=0) [RHS<=3]` | #19070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #19281, #19914, #21154 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19139 `Ca <- (Al<=0, ID<=4, Na<=1.5) [RHS<=2]` | #19622, #21047, #21387, #21478, #21497 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19142 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #20495 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #19733, #20895, #21415 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20931 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #19144, #21268, #21398 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21401 `Ca <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=2]` | #19145, #19415, #19720 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21405 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.7) [RHS<=2]` | #19146, #19150, #19419, #19430, #21461 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #19147, #19428, #20932 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21410 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #19148, #19429, #21411 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19151 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Si<=0.4, Type<=1) [RHS<=2]` | #19404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19154 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #19403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19155, #19156, #19437, #19716, #19719, #19722, #21402 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19619 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #19157, #19618, #19659, #19660, #20419, #20989 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158, #19675, #19920, #19967, #20121, #20123, #20188, #20990 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19159 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=0.3, Si<=1.2) [RHS<=2]` | #21160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19162 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #19235, #20792 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19163 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19164, #21021, #21521 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19165 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.2) [RHS<=2]` | #19167, #19168, #19170, #19311, #19312, #19313, #19315 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21374 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=1) [RHS<=2]` | #19166, #19717, #19725, #19727, #19730, #19732, #19735 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #19314, #19680, #19690, #21003, #21013, #21020, #21162 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19172 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=1.3) [RHS<=2]` | #19180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #19174, #20815 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19663, #20816 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21370 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19178, #19712, #19715, #21378, #21406 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19632, #19634, #21016 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20523 `Ca <- (Al<=0.8, K<=1.2, Mg<=0, Na<=0.2) [RHS<=2]` | #19182, #20528, #21430 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19183 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #20332, #20570, #20666, #20675, #20676, #21181 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19184 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #19189, #20330, #21348, #21444 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #20524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19186 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #20058, #20343, #20520, #20721, #21131 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #19187, #20345, #20715, #20761, #20766, #21316, #21321, #21325, #21481, #21495 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19188 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Na<=0) [RHS<=2]` | #19493, #19514, #19544, #19545, #19575, #19790, #19846, #19879, #20294, #20342, #20415, #20561, #20590, #20751, #20910, #20928 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20616 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #19192, #19263, #19591, #19910, #19993, #20508, #20569, #20620, #20764, #21322, #21493, #21499 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21328 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #19193, #19465, #20351, #20352, #20571 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #20395, #20602 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19196 `Ca <- (Ba<=1, ID<=15, Mg<=0, Si<=0.3) [RHS<=2]` | #20005 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19197 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=1.1) [RHS<=2]` | #19261, #19740, #20794 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19200 `Ca <- (Al<=0.8, Ba<=1, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #20450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19201 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #21423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20444 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19202, #19236 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19207 `Ca <- (ID<=11, K<=1.3, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19215, #19216, #19217, #19290, #19665, #20985, #20994, #20997, #20999, #21007, #21017, #21081, #21085, #21179 | sbilanciata × 10; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20888 `Ca <- (Al<=1.3, ID<=12, K<=0.1, Na<=0.1) [RHS<=2]` | #19208, #19616, #19661, #20991 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21059 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #19209, #20126, #20987 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19214 `Ca <- (ID<=15, K<=0.6, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #19210, #19221 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19211, #19617, #19623, #20547, #20633, #20814, #20879, #20912, #20993, #21073 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20640 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #19212, #20639, #20652, #21006, #21078 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19213, #19223 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19226 `Ca <- (ID<=13, K<=1.1, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #19218, #19219, #19305, #21024, #21041, #21044, #21045 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19220 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.5, Type<=0) [RHS<=2]` | #19295, #20432 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19222 `Ca <- (ID<=10, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #19300 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21262 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #19224 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20411 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19225 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19227 `Ca <- (ID<=15, K<=1.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=2]` | #21043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21026 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1.3, Na<=0.5) [RHS<=2]` | #19228, #21025 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19232, #19255, #19258, #19259, #19260, #21306 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19233 `Ca <- (Al<=0.8, Ba<=0, ID<=9, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=2]` | #21394 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20468 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Na<=1.4, Si<=0.2) [RHS<=2]` | #19234 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19237 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19241, #19242, #19244, #19245, #19247 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19453 `Ca <- (Ba<=1, Mg<=0, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19238, #20449, #20783, #21197, #21198, #21199, #21200, #21284 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19239 `Ca <- (Al<=0.3, Ba<=0, ID<=14, Mg<=0.9, Na<=1.5, Si<=1.3) [RHS<=2]` | #19243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20798 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19240, #19256 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20460 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #19246, #20461 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19248, #19250, #19252, #19253, #19254, #20453, #20456, #20457, #20785 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20810 `Ca <- (Al<=0.3, Ba<=0, ID<=10, Mg<=0.8, Na<=1) [RHS<=2]` | #19249 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20459 `Ca <- (Ba<=0, ID<=14, Mg<=0.7, Na<=0.4, Si<=1.4) [RHS<=2]` | #19251, #20799, #20800 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20458 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.4, Si<=1.4) [RHS<=2]` | #19257, #20454, #20463, #20465, #21295 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20396 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=1.1) [RHS<=2]` | #19262, #21505 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20355 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #19264, #19265, #19571, #19572, #19576, #19768, #19775, #19817, #19876, #19878, #19916, #19917, #19918, #19930, #19931, #19940, #19994, #20358, #20362, #20364, #20403, #20841, #20984, #21158, #21159, #21458, #21491 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #20111 `Ca <- (Ba<=0, Fe<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #19269 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19282 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #19271, #19272, #19564, #19565, #19566, #19569, #19581, #19657, #19828, #19882, #20374, #20383, #20821, #20823, #20824, #20829, #20830, #20904, #20905 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 2 | #20385 `Ca <- (Al<=0.8, K<=0, Mg<=1.4, Si<=0.1) [RHS<=2]` | #19273, #19274, #19568, #19773, #21540 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19658 `Ca <- (Al<=0.1, Ba<=1, K<=0, Na<=0.7, Si<=0.5) [RHS<=2]` | #19275 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21509 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #19276, #19277, #20544 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #19280, #20496, #21512 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21056 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #19284, #19614, #20501, #21418, #21560 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21414 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.4) [RHS<=2]` | #19285, #19444, #19706, #21419, #21424, #21559, #21563 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20170 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1, Type<=0) [RHS<=2]` | #19286 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19309 `Ca <- (ID<=14, K<=0.5, Mg<=0.8, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #19287, #19288, #19291, #19293, #19308 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19292 `Ca <- (ID<=15, K<=0.8, Mg<=0.7, Na<=1.5, Si<=1.2, Type<=0) [RHS<=2]` | #19289, #19294, #19297, #19299, #19310 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19296 `Ca <- (ID<=12, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.9, Type<=0) [RHS<=2]` | #19298, #19301, #19302, #19303, #19307 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20650 `Ca <- (ID<=7, K<=0.4, Mg<=1.3, Na<=1) [RHS<=2]` | #19304, #20429 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19694 `Ca <- (Al<=1.3, ID<=14, K<=1.1, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19306, #19695, #20628, #20629 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19320 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19316, #19318, #19319 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21165 `Ca <- (Al<=0.7, ID<=12, Mg<=1.3, Na<=0.2, Type<=0) [RHS<=2]` | #19317, #20780, #20913 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19324 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #19577, #19578, #19594, #19595, #20479, #20836 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20391 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #19326, #20534, #20837, #21259 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19328 `Ca <- (Al<=0.5, K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19570, #19574, #20356, #20357, #20844, #20909, #21323, #21490 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19332 `Ca <- (ID<=15, K<=1.3, Mg<=0, Si<=0.1) [RHS<=2]` | #19337, #19729, #19829, #20388, #21557 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19336 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #19726, #19728, #20239, #20417, #20631, #20852, #21173, #21329, #21524 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20854 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19340 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19384, #19821, #19823, #19863, #20009, #20077, #20089, #20857 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20379 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #19341, #19343, #19353, #19358, #19468, #19485, #19550, #19590, #19767, #19774, #19789, #19877, #19883, #19884, #19928, #19929, #19939, #20128, #20158, #20227, #20288, #20289, #20405, #20554, #20556, #20567, #20622, #20627, #20732, #20746, #20747, #20748, #20774, #20840, #20861, #20865, #20875, #20876, #20907, #20962, #20969, #20970, #20971, #20972, #20980, #21147, #21151, #21152, #21361, #21392, #21426, #21498, #21525, #21552, #21553, #21554 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=Ca, soglia 2 | #19344 `Ca <- (Al<=0.6, Ba<=1, K<=0.4, Mg<=1, Si<=0.1) [RHS<=2]` | #19377, #19383, #19387, #20079, #20860 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19345 `Ca <- (Al<=0, Ba<=1, K<=0.5, Mg<=1.4, Si<=1.1) [RHS<=2]` | #19346, #19349, #19350, #19354, #19357, #19796, #19834, #19835, #19836, #19858, #19862, #19906, #19924, #19991, #19992, #21111, #21555 | a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #20100, #20866, #20873, #21243, #21244, #21257 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19351 `Ca <- (Al<=0.1, Ba<=0, K<=0.5, Mg<=0.8, Si<=1.4) [RHS<=2]` | #19348, #19352 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20067 `Ca <- (Al<=0.6, Ba<=1, K<=0.9, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #19363, #19373 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19813 `Ca <- (Al<=0.7, K<=0.4, Mg<=1.3, Na<=0.6, Si<=0.7) [RHS<=2]` | #19364, #19394, #19830, #19832, #20026 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20681 `Ca <- (Al<=0.5, Ba<=1, Mg<=0, Na<=1.5, Si<=0.7) [RHS<=2]` | #19365, #19366, #19367, #20068, #20069, #20070, #21182, #21195, #21196, #21249 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20099 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #19368, #19369, #19370, #19371, #19372 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #19374, #19375, #19497, #19509, #19546, #20035, #20059, #20106, #20107, #20585, #20596 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20008 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=2]` | #19378, #20062, #20088, #20856 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19379, #19885, #20196, #20209 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19820 `Ca <- (Al<=1.1, K<=0.8, Mg<=0.9, Na<=1.2, Si<=0.2) [RHS<=2]` | #19380, #19819, #20204, #20222, #20223, #20226, #20286 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20071 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #19381, #19391 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19769 `Ca <- (Al<=0.5, K<=0.8, Mg<=1.4, Na<=1.3, Si<=0.2) [RHS<=2]` | #19382, #20200, #20224, #21189 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20219 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.3, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #19385, #21215 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19386, #19771, #19780, #19782, #20012, #20025, #20212, #21191, #21221, #21528 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20687 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19388, #19389, #20090, #20091, #20092 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20594 `Ca <- (Ba<=1, K<=0.9, Mg<=0.4, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #19390 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21527 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #19392, #19827, #20031, #20065, #20284 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21184 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.7, Na<=1.5, Si<=0.7, Type<=3) [RHS<=2]` | #19393, #20052 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19847 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #20296, #20298, #20312 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19472 `Ca <- (Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.4, Type<=0) [RHS<=2]` | #19396, #20597, #21255, #21256 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21267 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19397, #19407, #19408, #21269 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19400 `Ca <- (Al<=1.1, ID<=15, K<=0, Na<=1.4, Si<=0.8) [RHS<=2]` | #19692, #21004 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #19401, #19448, #20850, #20942, #21408 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20487 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #19406 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19410 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #19412, #20436 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20893 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #19411 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19413, #19423, #19440 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #19414 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19649 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19417, #20890 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19421 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #19426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21471 `Ca <- (Al<=0.4, ID<=14, K<=0.1, Na<=0.8, Type<=1) [RHS<=2]` | #19422, #21465 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19424 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #20180, #20438 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20839 `Ca <- (Ba<=1, ID<=14, K<=0.1, Na<=0) [RHS<=2]` | #19425, #20473, #20787, #20889, #20954, #20958, #21042, #21086 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19427 `Ca <- (Al<=1.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=2]` | #20174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21400 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=2]` | #19431 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19432 `Ca <- (Al<=0.1, ID<=9, K<=1.5, Na<=0.5, Si<=0.5) [RHS<=2]` | #20441 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19438, #19447, #20175, #20897 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21018 `Ca <- (Al<=0.2, ID<=10, K<=0.4, Mg<=1.5, Na<=1) [RHS<=2]` | #19439, #21022 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21055 `Ca <- (Al<=0.1, ID<=3, Si<=1.4) [RHS<=2]` | #19441, #19650, #20500, #20891, #21390, #21412, #21416 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19445 `Ca <- (Al<=1.1, ID<=7, K<=0, Na<=1.4, Si<=1) [RHS<=2]` | #20943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19446 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #21470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19449 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19486, #19941, #19979, #20120, #20160 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19450 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=0) [RHS<=2]` | #19474, #20339 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21355 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19470, #19942, #19943, #19944, #20325, #21357, #21427, #21546 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21062 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19452, #19478, #19921, #19960, #19961, #20130, #20150 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19454 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #21225, #21226, #21242, #21253 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #19455, #20184, #20581 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19456 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #19496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19457, #19462, #19534, #20334, #20336, #20575, #20701, #20727, #20765, #20920, #21201, #21222, #21339 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #19458 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.1, Type<=2) [RHS<=2]` | #19499, #19521, #20022, #20103, #20709, #21203 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19459 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.4, Type<=1) [RHS<=2]` | #19500, #19522, #20023, #20583, #21204 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19460 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.6, Si<=0.2, Type<=0) [RHS<=2]` | #19484, #19976 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19461 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19476, #19477, #19479, #20338, #21251, #21252, #21254 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19463, #19510, #19757, #20695 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19467 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.1, Type<=3) [RHS<=2]` | #20578, #20579 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19469 `Ca <- (Ba<=0, Mg<=0, Na<=1.5, Si<=1, Type<=2) [RHS<=2]` | #19506, #20019, #20045 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21354 `Ca <- (Al<=0.8, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #20322, #21425 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19473, #20335, #20929, #21071 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19475 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.4, Type<=0) [RHS<=2]` | #19980, #20146 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19480, #19554, #19562, #19890, #20259, #20919, #21114, #21236, #21450 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #20922 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #19481, #20593, #21342 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19487, #19508, #19542, #19547, #20737, #20739 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19483 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.5, Si<=1, Type<=0) [RHS<=2]` | #20328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19548 `Ca <- (Ba<=0, K<=0.9, Mg<=0.6, Na<=1, Si<=0.7) [RHS<=2]` | #19488, #19491, #19507, #19513, #19525, #19526, #19532, #19557, #20021, #20034, #20044, #20060, #20078, #20085, #20087, #20105, #20591, #20706, #20707, #20741, #20743, #20744, #20756, #21223, #21233, #21235 | sbilanciata × 14; condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #20564 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.3) [RHS<=2]` | #19490, #19527, #19528, #19529, #19530, #19553, #19563, #20720, #20722, #20728, #20749, #20762, #20925 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #21327 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Type<=4) [RHS<=2]` | #19492, #19515, #19996, #20341, #20407, #20582, #20688, #20927, #21144, #21457, #21475 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19495 `Ca <- (Ba<=1, K<=0.4, Mg<=1.5, Na<=0.2, Si<=1.1) [RHS<=2]` | #19812, #19900, #20217 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #19498, #19520, #19531, #19543, #20020, #20086, #20558, #20703, #20738, #20757, #21234 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19501 `Ca <- (Ba<=1, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=2]` | #19792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19886 `Ca <- (Al<=0.7, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19887 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20557 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #19504, #19807, #21149, #21488 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20408 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #19505 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19511 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19793, #20299, #20580 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19516, #19533, #19551, #20563, #20726, #20755 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20921 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #19517, #20924, #21341 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19519 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=1.4, Si<=1.4) [RHS<=2]` | #19556, #19561, #20587, #20592 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20702 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #19535, #19536, #20097, #20926 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #19537, #20051, #20084, #20096, #20101, #20102, #20109, #20867, #21335, #21432, #21445, #21447 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #19538 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=1.1, Si<=1.1) [RHS<=2]` | #20588 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19540 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #21435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #20032, #20736, #20740 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19552 `Ca <- (Ba<=1, K<=1, Mg<=0.7, Na<=0.1, Si<=1.1) [RHS<=2]` | #19982, #20576 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19555 `Ca <- (Ba<=1, K<=1.3, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #19791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19558 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=0.4, Si<=1.5) [RHS<=2]` | #20700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20549 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.6) [RHS<=2]` | #19560, #20413, #20562 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20828 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0) [RHS<=2]` | #19579, #19584, #20831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19580 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #19583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20834 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #19588 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20835 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #19589 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19592 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=1, Type<=2) [RHS<=2]` | #19597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19599 `Ca <- (Al<=0.4, K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #19600, #19601, #20139, #20319 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19605 `Ca <- (Ba<=0, ID<=14, Mg<=0.7, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19603, #19604, #19613 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19606 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.5, Si<=1.4, Type<=0) [RHS<=2]` | #19610, #19612, #20390 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19607 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19608, #19609 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #19752, #19999, #20659, #20986, #20988, #21097, #21310 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #20455, #20784, #21087 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #20998 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20452, #20790 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21171 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #21011, #21161 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #19721 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19638 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #21167 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #21029, #21168 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19640 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #21032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #19647, #21031, #21038, #21169, #21172 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19644 `Ca <- (Al<=0.8, ID<=6, Mg<=1.3, Na<=0.2) [RHS<=2]` | #21040 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21155 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #19645, #20642 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19651 `Ca <- (Al<=0.5, ID<=2, Mg<=1, Na<=1.3) [RHS<=2]` | #20898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20820, #20894 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19653 `Ca <- (ID<=15, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #21522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19747 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #19654, #19746 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21054 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #19655, #20422, #20933, #21413, #21558 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20935 `Ca <- (ID<=2, K<=0, Si<=1.1, Type<=0) [RHS<=2]` | #19656 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20661 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #19662, #19997, #20186, #20194 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19664 `Ca <- (Al<=0.5, ID<=15, K<=1.5, Mg<=1, Na<=1.5, Si<=1.1) [RHS<=2]` | #19670, #19678, #19681, #19685 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21001 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=2]` | #19666, #19667, #20437, #20781, #21000 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21002 `Ca <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.3, Na<=1) [RHS<=2]` | #19668, #19676, #19682, #19691, #19693, #19697, #19698 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19708 `Ca <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.4, Si<=0.2) [RHS<=2]` | #19669, #19672, #19674 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19671, #20428, #20435 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19701 `Ca <- (Al<=1, ID<=15, K<=0.8, Mg<=0.6, Na<=1.4, Si<=1.5) [RHS<=2]` | #19677, #19679, #19684, #19689, #19699, #19702, #19703 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19687 `Ca <- (Al<=0.8, ID<=13, K<=0.5, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19683, #19686 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21034 `Ca <- (Al<=0.7, ID<=10, K<=0.4, Mg<=1.3, Na<=1) [RHS<=2]` | #19688 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20995 `Ca <- (Al<=0.7, ID<=15, K<=1.1, Mg<=0.3, Na<=1) [RHS<=2]` | #19696, #19700 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19704, #20425 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19705, #19709, #19710 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19711 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21407 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #19713, #21389 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21388 `Ca <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=1.3) [RHS<=2]` | #19734, #21386 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19738 `Ca <- (Al<=0.4, Ba<=0, ID<=15, K<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #19739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20114 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=1.4, Si<=0.4) [RHS<=2]` | #19741, #20779 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21391 `Ca <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1.1) [RHS<=2]` | #19742, #20116 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21050 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #19743, #20494, #20934 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20660 `Ca <- (Al<=0.6, Ba<=2, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=2]` | #19753, #19755 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #20001 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19758 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #20000 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19811 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=0.6, Si<=1.4) [RHS<=2]` | #19759, #19891, #20075, #20260, #21119, #21125 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19760 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.3, Si<=1.1) [RHS<=2]` | #19763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19761 `Ca <- (Al<=1.2, K<=0, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #19866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20371 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19770, #19803, #20221, #20236, #21190 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19772, #19788, #20232, #20233, #20234, #21192, #21529 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19783 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19861, #19873, #19874, #20010, #20011, #20066, #20201, #20202, #20205, #20291, #20292, #20293, #20300, #20301, #20964, #21526, #21534 | condizione ridondante × 11; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19778 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.3, Na<=1.3, Si<=0.3) [RHS<=2]` | #21193, #21205 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19779, #19784, #19860, #19864, #20024, #20203, #20211, #21206, #21533, #21535, #21549 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19781 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19824, #19856, #19859, #19867, #20302, #21530 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19785 `Ca <- (Al<=0.3, K<=0.4, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #20213, #21532, #21550 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20384 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20370, #21207, #21359 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #19794, #19971, #21315 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19797 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19875, #20691 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19798 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #20692, #20758 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19800 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #20694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19802 `Ca <- (Al<=1.1, K<=1.3, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #20230, #21220 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19809 `Ca <- (Al<=1.3, K<=1.1, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #19808, #20218, #20656 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19838 `Ca <- (Al<=0.6, K<=1, Mg<=0.5, Na<=0.6, Si<=1.4) [RHS<=2]` | #19810, #20303 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19814 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=2]` | #20039, #20198, #20258 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19815 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #20047, #20197, #20273 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19818 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.3, Na<=0.4, Si<=1.3) [RHS<=2]` | #19895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21536 `Ca <- (Al<=0.8, K<=1.3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=2]` | #19822, #20290, #21187 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19826, #20018 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19831 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.6, Si<=0.7) [RHS<=2]` | #20038, #20042 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19833 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #20255 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19837 `Ca <- (Al<=0.5, K<=1, Mg<=0.9, Na<=0.2, Si<=1.5) [RHS<=2]` | #21245 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19848 `Ca <- (Al<=0.5, K<=1, Mg<=0.9, Na<=0.3, Si<=1.2) [RHS<=2]` | #19839, #21246 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19850 `Ca <- (Al<=0.8, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.1) [RHS<=2]` | #19840, #19841, #19849, #19894, #20015, #20206, #20297 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19843 `Ca <- (Al<=0.6, K<=1, Mg<=0.6, Na<=0.3, Si<=1.3) [RHS<=2]` | #20295 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20215 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19851 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.6, Si<=1.4) [RHS<=2]` | #19852, #19853, #19903, #19904, #19927, #19966, #20306, #21186 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19854 `Ca <- (Al<=0.7, K<=1, Mg<=0.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #20207, #20208, #20210 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19857 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #20220, #20267, #21216, #21230 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19868 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #20073 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20074 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871, #20378 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19872 `Ca <- (Al<=0.9, K<=1, Mg<=1.5, Na<=0.4, Si<=0.4) [RHS<=2]` | #20046, #20276 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19880 `Ca <- (Al<=0.6, K<=0.5, Mg<=0.9, Na<=0.1, Si<=1.5) [RHS<=2]` | #19905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20522 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19888, #20216, #21208 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19889 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.1, Na<=0.6, Si<=1.5) [RHS<=2]` | #21118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19892 `Ca <- (Al<=1.1, K<=1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #20228, #20229, #21188 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19898 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=2]` | #19896, #19897, #19901, #20093, #20270, #20304 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #20016, #20017, #20305 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21485 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=1.5) [RHS<=2]` | #19909, #21494 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19912 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=1.5, Si<=0.1) [RHS<=2]` | #19968, #19969, #19970, #20321 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21369 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=2]` | #19913, #19937, #19995 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19922 `Ca <- (Al<=0.5, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #19926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20518 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19932, #19978 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19935 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=1.2, Type<=4) [RHS<=2]` | #19955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19946 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.3, Si<=1.1, Type<=0) [RHS<=2]` | #19948, #20248, #20249, #21124 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19953, #19959, #20241, #20246, #20251, #21185 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21326 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #19949 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19950 `Ca <- (Al<=0.5, Mg<=0.5, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #19952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19956 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #21108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19957 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #20250 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19958 `Ca <- (Al<=0.2, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #20237, #20256, #20257, #20308, #21107 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19962 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #19977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19963 `Ca <- (Al<=0.2, Mg<=0.8, Na<=0.4, Si<=1.5, Type<=0) [RHS<=2]` | #20307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19975 `Ca <- (Al<=0.6, Mg<=1.3, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19973, #19974 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21150 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20513 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19998, #21098, #21133 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20002 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=2]` | #21214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20007 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.7) [RHS<=2]` | #20013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20014 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #20061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20033 `Ca <- (Al<=0.6, Ba<=0, K<=0.4, Mg<=0.5, Na<=1.3, Si<=1.5) [RHS<=2]` | #20028, #20036 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20029 `Ca <- (Al<=0.2, Ba<=1, K<=1.5, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=2]` | #20076, #21211, #21250 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20030 `Ca <- (Al<=0.5, Ba<=1, K<=1.1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #20863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #20037 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20041 `Ca <- (Al<=0.3, Ba<=0, K<=0.1, Mg<=1.5, Na<=1.1, Si<=1.5) [RHS<=2]` | #20043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20049 `Ca <- (Al<=0.4, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.3, Si<=1.4) [RHS<=2]` | #20050, #20072 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20714 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #20053 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20056 `Ca <- (Al<=0.6, Ba<=0, K<=1.5, Mg<=0.6, Na<=0.3, Si<=1.3) [RHS<=2]` | #20057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20983 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #20064, #20862, #20870, #20874 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #20081, #20082, #21440 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20677 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1) [RHS<=2]` | #20094, #20595, #20673, #20704, #21241 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20098 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=2]` | #20108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20110 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #20448, #21422, #21562 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20400 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #20112, #20393 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20118 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.4, Type<=0) [RHS<=2]` | #20573 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21366 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20323, #20324, #20621, #20625, #20626, #20851, #21356, #21428, #21523, #21539, #21545, #21547, #21551 | condizione ridondante × 11; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20124 `Ca <- (K<=1.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #20122, #20125, #20140, #20148, #20149, #20187, #20189, #20190, #20191, #20263, #20314, #20315, #20316, #20317, #20318, #20574, #21127 | condizione ridondante × 11; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20135 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.3, Si<=0.6, Type<=0) [RHS<=2]` | #20131, #20142, #20144 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20132 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #20134, #20137, #20193 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20133 `Ca <- (K<=0.1, Mg<=1.5, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #20161, #20280, #20282, #21130 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20147 `Ca <- (K<=0.5, Mg<=0.5, Na<=1, Si<=1.5, Type<=0) [RHS<=2]` | #20138, #20162, #20243, #20309, #20310, #20311 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20141 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #20179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20143 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #20145, #20155, #20156, #20254, #20264, #20265, #20266 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20151 `Ca <- (K<=0.8, Mg<=0.6, Na<=1, Si<=1.3, Type<=0) [RHS<=2]` | #20159, #20244, #20589 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20152 `Ca <- (K<=1.1, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #20154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20153 `Ca <- (K<=1.1, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #20157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21067 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #20163, #20313, #21066, #21126, #21139 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20165 `Ca <- (ID<=12, K<=0.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #20164, #20167, #20169 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20166 `Ca <- (ID<=12, K<=1.3, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20172, #20530 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20171 `Ca <- (ID<=15, K<=0.2, Na<=0.2, Si<=0.3, Type<=0) [RHS<=2]` | #20416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #20173, #20609, #20940 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20849 `Ca <- (K<=0, Na<=1.4, Si<=0.5, Type<=0) [RHS<=2]` | #20176 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21265 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=1.5) [RHS<=2]` | #20177, #20637, #20645 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21264 `Ca <- (ID<=6, K<=0, Na<=1.4, Si<=1) [RHS<=2]` | #20178, #20947, #20961 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20982 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Si<=0.1, Type<=1) [RHS<=2]` | #20225, #20235 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21100 `Ca <- (Al<=1.3, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #20238, #21332 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21110 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20240, #20242, #20281 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21109 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #20245, #20247, #20277 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20278 `Ca <- (Al<=0.6, K<=0.5, Mg<=0.7, Na<=1.3, Si<=1.3, Type<=0) [RHS<=2]` | #20252, #20253, #20279 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21102 `Ca <- (Al<=0.9, K<=0.2, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #20261, #20262, #21101, #21106 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #20268, #20350, #21344, #21437 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20512 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20269, #20506, #21104, #21105, #21232, #21452 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20274 `Ca <- (Al<=1.1, K<=1, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=4) [RHS<=2]` | #20271, #20272, #20275 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20285 `Ca <- (Al<=1.2, K<=1.2, Mg<=0.6, Na<=1, Si<=0.3, Type<=1) [RHS<=2]` | #20283, #20287 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20916 `Ca <- (Ba<=1, K<=1.5, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #20326, #21072, #21194 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21313 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #20327, #20917, #21060, #21136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #21349, #21350, #21443 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20331 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.3, Na<=1, Type<=4) [RHS<=2]` | #21438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #20333, #20662 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #20340, #20514, #21318, #21448 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20344, #20754, #21132, #21449 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21455 `Ca <- (Al<=0.4, Ba<=1, K<=1.5, Mg<=0, Na<=0.9) [RHS<=2]` | #20346, #20782 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21456 `Ca <- (Al<=0.2, Ba<=1, K<=1.5, Mg<=0.1, Na<=0.9) [RHS<=2]` | #20347, #20670, #20672 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20348 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20361 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #20375, #20973, #21258, #21367 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20838 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.1) [RHS<=2]` | #20369, #20474 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20380 `Ca <- (Al<=0, K<=0.3, Mg<=1.4, Si<=1.1) [RHS<=2]` | #20389, #20978, #21358, #21556 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #21083 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #20418, #20420, #20421, #20426, #20427, #20430, #20431, #20433 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20423 `Ca <- (ID<=10, K<=1.2, Mg<=1.5, Na<=1.4, Si<=0.3) [RHS<=2]` | #20424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21381 `Ca <- (Al<=0.8, ID<=5, Mg<=1.5, Si<=0.2) [RHS<=2]` | #20447 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20451 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Na<=1.4, Si<=0.2) [RHS<=2]` | #21289 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21095 `Ca <- (Ba<=0, ID<=15, K<=1.5, Mg<=0.4, Na<=0.3) [RHS<=2]` | #20462, #20469, #20475, #20812, #20817, #20818, #21088, #21096 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #21301 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20477 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #21541 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20483 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #21282, #21507 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20486, #21266, #21396 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #21514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20497 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #21281, #21513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20503 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #21431 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #21319, #21486 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #20509, #21434 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #21103, #21113, #21338, #21441 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20529 `Ca <- (Al<=0.8, ID<=8, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20531 `Ca <- (Al<=0.8, ID<=12, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #20535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20845 `Ca <- (K<=0, Na<=0.1, Si<=1, Type<=0) [RHS<=2]` | #20537, #20539, #20886, #21277 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20878 `Ca <- (Al<=1.3, ID<=15, K<=0, Na<=0.1) [RHS<=2]` | #20538 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20542 `Ca <- (Ba<=1, ID<=12, Na<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #20949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20548 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #20696, #20698 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20768 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #20551, #20674, #20689, #20705, #20752, #20776, #21217, #21218, #21219 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20584 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=1, Si<=1.5, Type<=1) [RHS<=2]` | #20586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20957 `Ca <- (Ba<=1, ID<=13, K<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #20606 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20950 `Ca <- (Ba<=0, ID<=10, K<=0.1, Na<=0.7, Si<=1) [RHS<=2]` | #20607, #20944, #20945, #20946 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20956 `Ca <- (Ba<=0, ID<=10, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=2]` | #20608, #20955, #21178, #21290, #21309 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #20683, #20760 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20630 `Ca <- (ID<=9, K<=1.3, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20951 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20641 `Ca <- (ID<=7, K<=1.1, Mg<=1.3, Na<=0.4) [RHS<=2]` | #20651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20646 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #20649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20648 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #21033 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20664 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #20713, #20725, #20742, #21180, #21231 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21429 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #20668, #20753 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #20671, #20708, #20723, #20724 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679, #21480 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20680 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #20682, #20693, #20699, #20759 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20974 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=2]` | #20684, #20979 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20685 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.4) [RHS<=2]` | #21436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20750 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #20686, #21209 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #20711, #21229 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #20730, #20733, #20734, #20745, #20966 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20763 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.3) [RHS<=2]` | #21202, #21340, #21345 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #20965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20778 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #21504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20788 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20795, #21076 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20791 `Ca <- (Al<=0.5, Ba<=0, ID<=14, Mg<=1.3, Na<=0.3) [RHS<=2]` | #20796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20813 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20797, #21092 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20806 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20804, #20811 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20855 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Si<=0.7, Type<=2) [RHS<=2]` | #20858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20859 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=1.4, Si<=0.3, Type<=2) [RHS<=2]` | #20868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20963 `Ca <- (Al<=0.1, Ba<=1, Mg<=1.3, Si<=1, Type<=1) [RHS<=2]` | #20871, #20872 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20880 `Ca <- (Al<=0.9, ID<=15, K<=0, Na<=0.2) [RHS<=2]` | #20959 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20892 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.3) [RHS<=2]` | #21385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20923 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=2]` | #21112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20939 `Ca <- (Al<=0.1, Ba<=0, ID<=4, Si<=0.5) [RHS<=2]` | #21417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20952 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #21462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20975 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #20976, #20977 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20981 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #21224 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21009 `Ca <- (Al<=0.8, ID<=15, K<=1.1, Mg<=0.1, Na<=1) [RHS<=2]` | #21008, #21010 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21012 `Ca <- (Al<=0.7, ID<=15, K<=1.1, Mg<=0.6, Na<=0.5) [RHS<=2]` | #21023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21014 `Ca <- (Al<=0.5, ID<=15, K<=0.5, Mg<=0.8, Na<=0.5) [RHS<=2]` | #21015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21019 `Ca <- (Al<=0.2, ID<=15, K<=1.5, Mg<=1.5, Na<=0.3) [RHS<=2]` | #21166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21027 `Ca <- (Al<=0.7, ID<=9, K<=0.5, Mg<=0.8, Na<=1) [RHS<=2]` | #21030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21035 `Ca <- (Al<=1.3, ID<=10, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #21094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21404 `Ca <- (Al<=0.1, ID<=6, K<=0.1, Si<=0.8) [RHS<=2]` | #21039 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21057 `Ca <- (Al<=0.1, ID<=2, Si<=1.5) [RHS<=2]` | #21397 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21068 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #21061, #21122, #21138 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #21063, #21128 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #21070, #21123, #21137 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21079 `Ca <- (Ba<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=2]` | #21287 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21080 `Ca <- (Ba<=1, ID<=15, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #21084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21082 `Ca <- (Ba<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.6) [RHS<=2]` | #21093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21090 `Ca <- (Ba<=1, ID<=15, K<=0.4, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21089, #21302 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21099 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #21121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21115 `Ca <- (Al<=1.3, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #21336, #21433 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21120 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #21140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21146 `Ca <- (K<=1.3, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #21476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21163 `Ca <- (Al<=0.5, ID<=13, Mg<=0.8, Na<=0.5, Type<=0) [RHS<=2]` | #21164, #21170 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21183 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=0.9, Si<=0.8, Type<=3) [RHS<=2]` | #21213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21210 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #21240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21212 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #21248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21227 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #21228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21237 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.7, Na<=0.2, Si<=1.3, Type<=3) [RHS<=2]` | #21238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21261 `Ca <- (ID<=12, K<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #21274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21272 `Ca <- (ID<=15, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=2]` | #21273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21292 `Ca <- (Ba<=1, ID<=15, K<=0.9, Mg<=0.6, Na<=1.4, Si<=1.4) [RHS<=2]` | #21285, #21293 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21298 `Ca <- (Ba<=1, ID<=10, K<=0.4, Mg<=1.3, Na<=1.4, Si<=1.5) [RHS<=2]` | #21286, #21297 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21294 `Ca <- (Ba<=1, ID<=15, K<=0.5, Mg<=0.9, Na<=1.4, Si<=1.3) [RHS<=2]` | #21288, #21296, #21299, #21300 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21303 `Ca <- (Ba<=1, ID<=11, K<=0, Mg<=1.5, Na<=1.4, Si<=1.5) [RHS<=2]` | #21308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21304 `Ca <- (Ba<=0, ID<=14, K<=1.5, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #21305, #21307 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21324 `Ca <- (Al<=0, Mg<=1, Na<=1.5, Type<=0) [RHS<=2]` | #21365, #21538 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21333 `Ca <- (Al<=1.2, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=2]` | #21337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21439 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #21343 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21451 `Ca <- (Al<=0.5, Ba<=0, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #21346 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21364, #21544, #21548 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21380 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.1) [RHS<=2]` | #21409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21420 `Ca <- (Ba<=1, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=2]` | #21561 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21421 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21477 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=2]` | #21500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21517 `Ca <- (Al<=0.8, ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23207, #23222, #23560 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #21744, #22072, #23075, #23197, #23221, #23244, #23518, #23519, #23551 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #21573 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #21839 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #21840, #22130, #23415 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21841, #22131 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21577 `Ca <- (Al<=0.1, ID<=4, Mg<=1.5, Na<=0.4, Si<=0.9) [RHS<=1]` | #21596, #21957 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21579 `Ca <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #22065, #23048, #23280, #23360 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21580 `Ca <- (Al<=0.5, ID<=13, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #22213 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21581 `Ca <- (Al<=0.4, ID<=13, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #22132 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21582 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #21843 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21583 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #21613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21584 `Ca <- (Al<=0.5, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21708, #22242 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21586 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #23494 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21587 `Ca <- (Al<=0.2, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #21628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21591 `Ca <- (Al<=0.8, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #22969, #22991, #23031 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21592 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #21593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22097 `Ca <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=1]` | #21594, #21597, #21598, #21599, #21603, #21605, #22551, #22552, #23127, #23559, #23618 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23484 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #21600, #21817, #22076, #22085, #22973, #22998, #23010, #23062, #23070, #23087, #23172, #23188, #23603 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #21604 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22868 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23296 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #21607, #21906, #21907, #21910, #21911, #21927, #21929, #21931, #21932, #21934, #21940, #22045, #22134, #22135, #22137, #22240, #22254, #22257, #22599, #22633, #22736, #22816, #22817, #22818, #23302, #23478, #23590, #23640, #23641, #23703, #23842, #23843, #23872 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21611 `Ca <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.1, Si<=1.5) [RHS<=1]` | #22987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22105 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #21612, #23045, #23095, #23097, #23429, #23444, #23488 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21614 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21849 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21615 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #22187, #22190 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21617 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #22194 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21618 `Ca <- (Al<=0.6, ID<=11, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=1]` | #22180, #22215 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22985 `Ca <- (ID<=10, K<=1.3, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21619, #21625 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21620 `Ca <- (Al<=0.6, ID<=7, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #22241 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21621 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22243 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21622 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #22981, #22990 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21624 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #23091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23105 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21630, #21632, #21635, #21637, #22290, #22343, #22371, #23491, #23701 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23697 `Ca <- (Al<=0.1, ID<=3, K<=1.3, Si<=0.9) [RHS<=1]` | #21631, #21916, #21945, #22267 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23110 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21634, #22261, #22352, #23586 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23711 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #21639, #21922, #21946, #23716, #23719 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23362 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #21642, #21670, #21923, #21955, #21958, #22004, #22127, #22140, #22265, #22296, #22595, #22721, #23314, #23379, #23726 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21643 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #21707, #22962, #22963, #23623 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21651 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21653 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21655 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=1.1) [RHS<=1]` | #21656, #21657, #21661, #21662, #21665, #21667, #23366, #23367, #23368, #23370 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21658 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21764, #21768, #22274 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21660 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #21675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21664 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1]` | #21685, #21715 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21668 `Ca <- (Al<=0.2, Ba<=0, ID<=4, Mg<=1.5, Si<=0.4) [RHS<=1]` | #23038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21672 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=1.3, Si<=0.8) [RHS<=1]` | #21673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21678 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #21794, #22726, #23268, #23356, #23688 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23382 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #21679, #21689, #22725, #22778, #23273, #23286, #23385 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21680 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21681, #21748, #23084 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21763, #21770 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21683 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21740, #21741, #21747, #21760, #22069, #23371, #23376, #23691 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21684 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #21774 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21686 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1]` | #21712, #23375 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23168 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #21690, #21697, #21704, #21705, #22967, #23184, #23452, #23453, #23460, #23464, #23592 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #21706, #21966, #21967, #21968, #22110, #22112, #22284, #22341, #22366, #22367, #22368, #23026, #23187, #23364, #23428, #23443, #23447, #23465, #23574, #23723, #23730, #23731, #23880, #23881 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #21694 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=1, Type<=0) [RHS<=1]` | #22995, #23431 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22997 `Ca <- (ID<=9, K<=0.3, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #21695, #21814, #21819, #21831, #22957 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #21801 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23175 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #21698, #21699, #22983, #22999, #23176, #23177 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21700 `Ca <- (ID<=5, K<=1.3, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #23436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21701 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #21827 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22107 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #23181, #23489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21703 `Ca <- (ID<=3, K<=1.1, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1]` | #23446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23057 `Ca <- (Ba<=1, ID<=13, Mg<=0.7, Na<=0.2, Si<=0.2) [RHS<=1]` | #21709 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21717 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #21719, #23652 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21718, #21722, #21724, #21725, #21726, #21727, #21728, #21729, #21730, #21781, #23646, #23647, #23677 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #23066 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #21721, #21750 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21773 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #21723, #21779 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21739 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #21731, #21752 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23185 `Ca <- (ID<=2, K<=1.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21736 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23082 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=1]` | #21737, #21738 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21742 `Ca <- (Al<=0.6, Ba<=0, ID<=8, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #21771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23081 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #21743, #21756, #21776 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23122 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #21745, #21791, #23124, #23283 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23077 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21749 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21751 `Ca <- (Al<=1.5, Ba<=1, ID<=15, Mg<=0, Na<=0.2, Si<=0.3) [RHS<=1]` | #22062, #22959 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23078 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #21753 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21754, #23655 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23080 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #21755, #21778, #23656, #23659, #23666 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21759 `Ca <- (Al<=0.5, Ba<=0, ID<=3, Mg<=0.2, Na<=1.5, Si<=1.5) [RHS<=1]` | #21777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21762 `Ca <- (Al<=0.5, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7, Si<=0.3) [RHS<=1]` | #21765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21769 `Ca <- (Al<=0.6, Ba<=0, ID<=11, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #23516, #23672 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21772 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.5, Si<=0.5) [RHS<=1]` | #21775, #23664, #23667, #23669, #23670 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #21785, #21873, #21969, #22023, #22040, #22041, #22047, #22048, #22055, #22380, #22381, #22382, #22389, #22391, #22425, #22450, #22487, #22489, #22505, #22536, #22602, #22722, #22853, #22854, #22894, #22949, #23147, #23290, #23292, #23293, #23813, #23825, #23858, #23871 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23123 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #21790 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21795 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #21796, #22100, #23064, #23173 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22970 `Ca <- (ID<=3, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=1]` | #21800, #22114, #22128 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22972 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=1]` | #21802, #22293 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22994 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.1, Si<=0.6) [RHS<=1]` | #21803, #22184, #22996 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21804, #21836 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21805 `Ca <- (ID<=5, K<=1.1, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21825, #21829, #22958, #23164 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21807, #21808, #21816, #22216, #23152 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21810 `Ca <- (ID<=11, K<=0.5, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #21812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21811 `Ca <- (ID<=15, K<=0.5, Mg<=1, Na<=1.1, Si<=0.4, Type<=0) [RHS<=1]` | #21813, #21818, #21823 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21815 `Ca <- (ID<=15, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #21822, #21830, #21834, #22225, #23161, #23162, #23163 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22977 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21821, #22219, #22221 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23003 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #21824, #22978 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21832 `Ca <- (ID<=15, K<=1.2, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21835 `Ca <- (ID<=15, K<=1.3, Mg<=1, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #21844, #22093, #22174 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22980 `Ca <- (ID<=9, K<=1.3, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=1]` | #21846, #21847 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21848 `Ca <- (Al<=0.7, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #22188 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21853 `Ca <- (Al<=0.2, ID<=12, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=1]` | #22255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21857 `Ca <- (ID<=8, K<=1.3, Mg<=0, Si<=0.1) [RHS<=1]` | #21858, #22259, #22260, #22264, #22307, #22485, #22934 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21862 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #21864, #22319, #22323, #22724, #22971, #23799 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #21863, #22332, #22470, #22511, #22965, #23169, #23267, #23679, #23684 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #21869 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #23503 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23477 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #21870, #21893, #22392, #22394, #22396, #22397, #22604, #23316, #23317, #23480, #23810 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #23312 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22935 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #21875, #21887, #22393, #22430, #22502, #22513, #22522, #23814, #23859 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #21882 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=1.4) [RHS<=1]` | #23344 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22609, #22610 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21885 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.5) [RHS<=1]` | #22607, #22634, #23324, #23326, #23333, #23737, #23738 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21889 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22462 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #21890, #22005 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21891 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #21892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22913 `Ca <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #21898, #22017, #22440, #22465, #22525, #22529, #22539, #22560, #22568, #22569, #22570, #22572, #22588, #22745, #22746, #22747, #22748, #22749, #22750, #22914, #22915, #22951, #23202, #23247, #23264, #23266, #23402, #23636, #23637, #23638, #23732, #23777, #23792, #23833, #23849, #23850, #23864, #23866 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 1 | #22456 `Ca <- (Al<=0.3, K<=1, Mg<=0.7, Na<=1.4, Si<=0.1) [RHS<=1]` | #21899, #22009, #22439, #22474, #22509, #22535, #22706, #22850, #22889, #23861, #23869, #23870 | sbilanciata × 7; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21901 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=1, Si<=0.3) [RHS<=1]` | #22710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23700 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #21905, #21908, #21919, #21961, #21963, #22117, #22129, #22249, #22266, #22321, #22716, #23035, #23492, #23671, #23714 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21909 `Ca <- (Al<=0.3, ID<=15, K<=0, Na<=0.2, Si<=1.5) [RHS<=1]` | #22044, #22053, #22136, #22744, #22770, #22795, #22897, #23037 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21915 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.4, Si<=0.9) [RHS<=1]` | #21959, #22143, #23036 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21918 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=1]` | #21921, #22256 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21920 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #21960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23728 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #21938, #22330 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23365 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #21941, #22773, #23576, #23720 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #21944, #22278 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21962, #22291 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21964 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23713 `Ca <- (Al<=0.8, ID<=1, K<=0.3, Si<=0.9) [RHS<=1]` | #21965, #23053, #23690 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22398 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #21971, #22594, #22638, #23313, #23315, #23812 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23213 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=1]` | #21973, #21975, #23539 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23215 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #21974, #22711, #23533, #23553 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22642 `Ca <- (Al<=0.7, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22691 `Ca <- (Al<=1.1, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.8, Si<=0.4) [RHS<=1]` | #21978, #22002, #22616, #22643 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22650 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21979 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22651 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #21980 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22704 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #21983, #22676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22678 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #21984, #22697 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23747 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #21985, #21986, #22664, #22668, #22689 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #21988 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22660 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.6) [RHS<=1]` | #21989 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22682 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.5) [RHS<=1]` | #21990 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22628 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=1]` | #21994, #21996, #22713 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23473 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #21998, #23475 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22623 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Na<=1.5, Si<=1.4) [RHS<=1]` | #21999, #22000, #22630, #22631, #23330, #23331, #23332 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22006, #22428, #22540, #22779, #22886, #22904, #23819 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22720 `Ca <- (Al<=0.1, Ba<=1, K<=0.9, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22007, #22008, #22718, #23319, #23327 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22015, #23554 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23454 `Ca <- (K<=0.1, Mg<=1.4, Na<=0, Type<=0) [RHS<=1]` | #22018, #22756, #22757, #22762 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22923 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #22019, #22027, #22036, #22039, #22372, #22379, #22496, #22556, #22557, #22582, #22769, #22849, #22855, #22860, #22867, #22869, #22928, #23204, #23308, #23355, #23745, #23781, #23782 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22579 `Ca <- (Al<=0.7, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22020, #22765 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22042 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #22436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22921 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #22051, #23294 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23288 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #22052, #22378, #22383 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22925 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #22060 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22063 `Ca <- (Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23602, #23606, #23615 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22064 `Ca <- (Ba<=0, ID<=4, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23282 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #22067, #23051, #23359 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22068 `Ca <- (Ba<=1, ID<=15, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22955 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22073 `Ca <- (Ba<=0, ID<=9, Mg<=1.3, Na<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #22077, #23598 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23065 `Ca <- (Ba<=1, ID<=3, Mg<=0.9, Na<=0.1, Si<=1.5) [RHS<=1]` | #22074 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22078 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22081, #22084, #22088, #23685 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #23686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22080 `Ca <- (Ba<=0, ID<=6, Mg<=0.6, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22087, #23687 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22082 `Ca <- (Ba<=0, ID<=10, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #22083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22086 `Ca <- (Ba<=0, ID<=9, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #23595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22096 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22098 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22108, #23445, #23487 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22103 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #23186, #23442, #23456, #23457 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22106 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23134, #23285, #23803 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23575 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #22113, #22370, #23882 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22115 `Ca <- (ID<=5, K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23875 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22116 `Ca <- (ID<=5, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22118 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22119, #22126 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22359, #22360, #22361, #22362, #22363, #23873, #23874 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22121 `Ca <- (ID<=10, K<=1.3, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22122, #22124 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22133 `Ca <- (Al<=0.5, ID<=15, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22138 `Ca <- (Al<=1.5, ID<=8, K<=0, Mg<=1.5, Na<=0.7, Si<=1.5) [RHS<=1]` | #22244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22276 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=1]` | #22142, #22277, #22279, #22280 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22146 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #22160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22148 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=1.2, Na<=0.5, Si<=0.9) [RHS<=1]` | #22147, #22150, #22251, #22252, #22253 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22154 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.9, Na<=0.7, Si<=1.3) [RHS<=1]` | #22153, #22155, #22157, #22158 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23748 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0, Na<=0.2) [RHS<=1]` | #22161, #22164, #22234, #23156 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22163 `Ca <- (Al<=0.5, ID<=15, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #22237, #22239 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22169 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #22166, #22217 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22984 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #22171, #23022 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22177 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22222 `Ca <- (Al<=0.5, ID<=9, K<=1.3, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #22178, #22238 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22760 `Ca <- (K<=0.3, Mg<=0, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #22181, #23159 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22182 `Ca <- (Al<=1.5, ID<=8, K<=0.3, Mg<=1, Na<=0.3, Si<=0.9) [RHS<=1]` | #22227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23183 `Ca <- (ID<=4, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #22183, #22200, #23008 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23005 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #22195 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22992 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #22196, #22976 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23029 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #22197, #22198 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22205 `Ca <- (Al<=0.5, ID<=3, K<=1.3, Mg<=0.2, Na<=1.5, Si<=1.5) [RHS<=1]` | #22210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22207 `Ca <- (Al<=0.4, ID<=10, K<=1.3, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=1]` | #22956, #23644 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22208 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=1, Na<=1.5, Si<=0.4) [RHS<=1]` | #22228, #22230 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22318 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #22209, #22316, #23505 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22982 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #22218, #23021 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22224 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #23154, #23155 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22226 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #22233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #22229, #23304 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22231 `Ca <- (Al<=0.3, ID<=6, K<=1.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23441 `Ca <- (Al<=0.3, ID<=3, K<=0.5, Mg<=0.4, Na<=1) [RHS<=1]` | #22235 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22236 `Ca <- (Al<=0.5, ID<=5, K<=1.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #23587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22311 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #22245, #23158 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22273 `Ca <- (Al<=0.2, ID<=13, K<=1.3, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22246, #22292, #22309, #22348 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22310 `Ca <- (Al<=0.5, ID<=15, K<=0.2, Mg<=1, Si<=0.2) [RHS<=1]` | #22247, #22248, #22328, #22329, #22365 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22250 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22269 `Ca <- (Al<=0.1, ID<=9, K<=1.3, Mg<=0.9, Si<=1.1) [RHS<=1]` | #22270, #22271, #22272, #22299, #22300, #22302, #22304, #22333, #22336, #22337 | a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Ca, soglia 1 | #22281 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=1.2, Si<=0.9) [RHS<=1]` | #22298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22301 `Ca <- (Al<=0.2, ID<=8, K<=1.3, Mg<=1.3, Si<=0.4) [RHS<=1]` | #22331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22303 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.5, Si<=0.1) [RHS<=1]` | #22322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22312 `Ca <- (Al<=0.7, ID<=4, K<=1.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #23014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22324 `Ca <- (Al<=0.5, ID<=2, K<=1.3, Mg<=0.2, Si<=0.4) [RHS<=1]` | #22966 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #22325, #23023, #23025, #23170 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22345 `Ca <- (Al<=0.1, Ba<=1, ID<=11, K<=0, Si<=1.2) [RHS<=1]` | #23490 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23497 `Ca <- (Al<=0.1, Ba<=1, ID<=15, K<=0.4, Mg<=0.7, Si<=1.5) [RHS<=1]` | #22350, #22353, #22355, #22357, #22358, #23498, #23499, #23501 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22351 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Mg<=1.3, Si<=0.8, Type<=0) [RHS<=1]` | #23502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22354 `Ca <- (Al<=0.1, ID<=13, K<=1.3, Mg<=0.9, Si<=1.1, Type<=0) [RHS<=1]` | #23496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22364 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #23157, #23678 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23432 `Ca <- (Al<=0.3, ID<=2, K<=0.5, Mg<=0.3, Na<=1.5) [RHS<=1]` | #22369, #23434 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22373 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22461, #22493 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23198 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.2) [RHS<=1]` | #22375, #22454, #23541 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22384 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #22385, #22593, #22596, #22600 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23101 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #22388, #22412, #22497, #22632, #22662, #23630, #23744 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22404, #22517, #22832 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555, #23220 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22409, #22438, #22481, #22512, #22840, #22851, #22890, #22891, #23862 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #22414 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22415 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #22416, #22575 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22418 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #22419, #22790 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22421 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #22789 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22423 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #22427, #22618, #22791 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22429 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #22424, #22514 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22426 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #22508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22434 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22447, #22566, #22587, #22827 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22435 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22445, #22446, #22449, #22492, #22626, #22636, #22825, #22826, #22829 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22437 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.6, Si<=0.1) [RHS<=1]` | #23565 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22715, #22828, #23346 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22880, #23547 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22526, #22574, #22723, #22907 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22486 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #22466, #22510, #22699, #23857 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22475 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22469, #23235 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22471 `Ca <- (Al<=0.7, K<=0.4, Mg<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #22476, #23196 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23546 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22473 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22484 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22478, #23238 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #23234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22480, #22717, #23245 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22491 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22498 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22501 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #22887, #23562 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22531 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #22503, #22532, #22537, #23254, #23563 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22516 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #23243, #23251 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22534 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=1.3, Si<=0.1) [RHS<=1]` | #22888 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22538 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=1.5, Si<=0.1) [RHS<=1]` | #22906 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22543, #22565, #22567, #22577, #22589 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22546 `Ca <- (Al<=0.1, Mg<=1.4, Na<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #23851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22550 `Ca <- (Al<=0.8, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22554 `Ca <- (Al<=0.8, Mg<=1, Na<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #22733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22558 `Ca <- (Al<=0.8, Mg<=1.3, Na<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #22751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22576 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #22898 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22580 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #22859 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22606 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.5, Na<=1.5, Si<=1.5) [RHS<=1]` | #22701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22608 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #22639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22613 `Ca <- (Al<=1.2, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=1]` | #22649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22619 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #22646, #22695 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22620 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #22622, #22653, #22663, #22670, #22673 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #22629 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Na<=0.3, Si<=1.5) [RHS<=1]` | #23508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23248 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.4, Si<=0.7) [RHS<=1]` | #22645, #23191, #23223 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22648 `Ca <- (Al<=1.3, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.4, Si<=0.4) [RHS<=1]` | #22698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23794 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22657, #23227, #23543 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22666 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.5, Si<=0.3) [RHS<=1]` | #23335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22674 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23749 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22684, #23471 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22688 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=1]` | #23337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22709 `Ca <- (Al<=0.3, Ba<=1, K<=1.3, Mg<=0.2, Na<=1.5, Si<=0.3) [RHS<=1]` | #23334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22712 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #23320, #23345 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23208 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.5, Si<=1.5) [RHS<=1]` | #22719, #23210, #23400 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22727 `Ca <- (K<=0, Mg<=1.1, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22730, #22743, #22903 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22738 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22728, #22729, #22768, #22872, #22876, #22895, #22896 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22732 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22754 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #22739, #22764 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22742 `Ca <- (K<=0.1, Mg<=0.4, Na<=1.3, Si<=1.3, Type<=0) [RHS<=1]` | #22900 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22912 `Ca <- (K<=0.1, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #22752, #22856 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22858, #22911 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22755 `Ca <- (K<=1.3, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22870 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22763 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #22875 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22766 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22771, #22772, #22873, #22877, #22899, #22901, #22902 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23572 `Ca <- (ID<=2, K<=0, Na<=1.4, Si<=1.5) [RHS<=1]` | #22774 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22841 `Ca <- (Al<=0.3, K<=0.3, Mg<=1, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #22784, #22846 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22866 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22785, #22793, #22844 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22831 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22786, #22811, #22830, #22843, #22861, #22885 | sbilanciata × 6 |
| RHS=Ca, soglia 1 | #22820 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #22787, #22847 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22788, #22864 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22845 `Ca <- (Al<=0.4, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22794, #22871, #22882, #22892 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23826 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22796, #22797, #22799, #22800, #22801, #22804, #22805, #22806, #22807, #22808, #22838, #23835, #23837, #23841, #23844, #23855 | condizione ridondante × 11; sbilanciata × 5 |
| RHS=Ca, soglia 1 | #23836 `Ca <- (Al<=0, K<=1.3, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22798 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23840 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #22802 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23846 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #22809, #23832 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22813 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=0.4, Si<=0.9, Type<=0) [RHS<=1]` | #22814, #22815 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23834 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #22819, #22821, #22852, #22857, #23848 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22865 `Ca <- (Al<=0.3, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22842, #23153 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23863 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22884, #23865 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #23867 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22917 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22918, #23397, #23407, #23524, #23525, #23527, #23528, #23530, #23542, #23567 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22961 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=0.9) [RHS<=1]` | #22932, #23621, #23624, #23798 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22974 `Ca <- (ID<=10, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22986, #23030 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22979 `Ca <- (ID<=7, K<=0, Mg<=1.5, Na<=1.3, Si<=1.5) [RHS<=1]` | #23018, #23610 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22988 `Ca <- (ID<=3, K<=1.2, Mg<=0, Na<=1.5, Si<=1) [RHS<=1]` | #22989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23000 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #23020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23002 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.1, Si<=0.1) [RHS<=1]` | #23016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23004 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23028 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #23006, #23013 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23007 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=1]` | #23012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #23011, #23024, #23435 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23793 `Ca <- (Al<=0.4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #23043 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23050 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #23060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23052 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #23608 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23577 `Ca <- (ID<=1, K<=1.3, Na<=0.2, Si<=0.9) [RHS<=1]` | #23068, #23800 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23083 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #23607, #23654, #23657 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23086 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=1.1, Si<=0.2) [RHS<=1]` | #23609 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23178 `Ca <- (ID<=3, K<=1.3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #23089, #23582, #23585, #23693 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23093 `Ca <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=1]` | #23458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23111 `Ca <- (Al<=0.3, ID<=15, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #23114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23120 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #23753 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23148 `Ca <- (Al<=0.8, Fe<=0, ID<=1, K<=0.4, Si<=0.9) [RHS<=1]` | #23149, #23876, #23879 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #23190 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23193 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #23230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23194 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=1]` | #23392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23261 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #23199, #23209, #23212, #23536 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23263 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #23200, #23206, #23540, #23549 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23211 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Na<=0.8, Si<=0.1) [RHS<=1]` | #23216, #23217, #23232, #23548 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23262 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #23214 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #23218, #23246, #23412 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23219 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.7, Si<=0.3) [RHS<=1]` | #23318, #23537 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23226 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #23228, #23229, #23544 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23278 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1]` | #23279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23325 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1, Si<=0.8, Type<=3) [RHS<=1]` | #23347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23328 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #23329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23349 `Ca <- (Al<=0.5, Ba<=0, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=1]` | #23660 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23692 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #23372, #23373 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23384 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #23500, #23702, #23709, #23729 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23773 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #23394 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23401 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23404 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #23405, #23406, #23411 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23408 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=1]` | #23534, #23555 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23409 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23535, #23550 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23420 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23581 `Ca <- (ID<=1, K<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #23462, #23463, #23694 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23474 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #23632, #23752, #23755 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23506 `Ca <- (Al<=0.5, Ba<=1, ID<=15, K<=0.2, Mg<=1, Si<=0.3) [RHS<=1]` | #23507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23517 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #23552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23531 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.7, Type<=0) [RHS<=1]` | #23532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23538 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #23566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23593 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=1]` | #23596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23594 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #23597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23611 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23614 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23736 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23627 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23742 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=1) [RHS<=1]` | #23629 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23759 `Ca <- (Al<=0.1, Ba<=1, K<=1.3, Mg<=0.2, Na<=0.3) [RHS<=1]` | #23633, #23760 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23653 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8) [RHS<=1]` | #23642, #23662 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23650 `Ca <- (Al<=1.5, Ba<=1, ID<=15, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #23673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23661 `Ca <- (Al<=0.5, Ba<=0, ID<=10, K<=0.2, Mg<=1, Na<=1.5, Si<=0.6) [RHS<=1]` | #23665, #23675, #23676 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23764 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #23770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23809 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #23829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23845 `Ca <- (Al<=0.1, K<=0.4, Mg<=1.1, Si<=0.9, Type<=0) [RHS<=1]` | #23823, #23856 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23828 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23852 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #23854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24104 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #23890, #24028, #24037 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24083 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #23894, #23930, #23952, #23953, #24400, #24489 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #23900 `Ca <- (Al<=0.8, ID<=10, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0]` | #24413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24447 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #24135, #24142, #24211, #24212, #24214, #24217, #24225, #24226, #24228, #24235, #24452 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24140 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0]` | #24147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24221 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #24141, #24227 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24149 `Ca <- (Al<=0.4, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #24150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24352 `Ca <- (Ba<=0, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #24353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24404 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #24412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24428 `Ca <- (ID<=1, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24504 `Ba <- (Ca<=15) [RHS<=3]` | #24502, #24503, #24505, #24506, #24507, #24508, #24510 | sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24546, #24564 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24514 `Ba <- (Al<=0.5, Na<=1, Si<=0) [RHS<=2]` | #24658, #24758 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24951 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #24515, #24730 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24516 `Ba <- (Al<=0, Na<=1.3, Si<=0.7) [RHS<=2]` | #24643, #24704 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24548, #24598, #24642, #24856 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24941 `Ba <- (Ca<=4, Na<=0, Si<=1.4) [RHS<=2]` | #24518, #24624 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24893 `Ba <- (Al<=0.1, K<=0.6, Na<=1.4) [RHS<=2]` | #24523, #24530, #24531, #24533, #24534, #24898 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24524, #24525, #24529, #24678, #24740, #24843, #24848, #24870, #24885, #24887 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24603 `Ba <- (K<=1.1, Na<=0.2, Type<=4) [RHS<=2]` | #24532, #24601, #24820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24891, #24954 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24689 `Ba <- (Al<=0.4, K<=1.3, Mg<=1.3, Na<=0.6) [RHS<=2]` | #24538, #24615 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24932 `Ba <- (Al<=0.1, Ca<=4, Type<=0) [RHS<=2]` | #24540, #24637 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24541 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #24899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24547 `Ba <- (Al<=0, Si<=1.5, Type<=1) [RHS<=2]` | #24542, #24636, #24930, #24933 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24732 `Ba <- (Al<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #24543, #24680, #24739, #24857, #24909 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24544, #24640, #24641, #24902, #24905, #24918 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24692 `Ba <- (Al<=1.2, K<=1.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24549, #24561, #24613, #24693, #24696, #24833, #24906, #24907 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24834 `Ba <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.5) [RHS<=2]` | #24550, #24614, #24679, #24875, #24876, #24879 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24551, #24681, #24781 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24552, #24677, #24716, #24830, #24873, #24878, #24880, #24881 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24605, #24669, #24688, #24694, #24717, #24825, #24865, #24913 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24724 `Ba <- (Ca<=0, Si<=1.3) [RHS<=2]` | #24554, #24563, #24942, #24946 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24556 `Ba <- (Ca<=1, K<=0.8, Na<=1, Si<=0.3) [RHS<=2]` | #24672, #24718 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24557, #24558, #24628, #24654, #24783, #24849, #24947 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24559, #24867, #24917 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648, #24752 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24566 `Ba <- (Al<=0.3, K<=0.8, Na<=1.4, Si<=1.5, Type<=3) [RHS<=2]` | #24582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24847 `Ba <- (Al<=0.2, Ca<=1, K<=0.7, Si<=1.5) [RHS<=2]` | #24567, #24579, #24612, #24701, #24705, #24745, #24746, #24792, #24861, #24903, #24929, #24935 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24578 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.7, Type<=4) [RHS<=2]` | #24568, #24589 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24921 `Ba <- (K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=2]` | #24569, #24647, #24703, #24769, #24799, #24828, #24831, #24882, #24959 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24860 `Ba <- (Al<=0.5, Ca<=2, Si<=1.5, Type<=3) [RHS<=2]` | #24570, #24661 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24571 `Ba <- (Al<=0.5, K<=1.3, Na<=1, Si<=0.5, Type<=3) [RHS<=2]` | #24670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24581 `Ba <- (Al<=0.5, K<=0.8, Na<=1.4, Si<=1.5, Type<=3) [RHS<=2]` | #24572, #24584, #24585, #24791, #24794 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24731 `Ba <- (Al<=0.1, Mg<=0.7, Na<=1) [RHS<=2]` | #24573, #24635, #24712, #24790, #24908, #24911 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24775 `Ba <- (K<=1.2, Na<=0.6, Si<=1.4, Type<=4) [RHS<=2]` | #24574, #24587, #24595, #24780 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24590, #24607, #24646, #24664, #24826, #24874 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24577, #24592, #24700, #24715, #24770, #24772, #24855, #24915 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24793, #24795, #24796 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24695 `Ba <- (Al<=1.3, K<=1.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24586, #24779, #24835, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24766 `Ba <- (K<=1.3, Na<=0.9, Si<=1.5, Type<=3) [RHS<=2]` | #24588, #24675, #24714, #24776 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24759 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #24591, #24596, #24597, #24600, #24665, #24668, #24707, #24709, #24757, #24762, #24854, #24859 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24593 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #24666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24667, #24676 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24920 `Ba <- (K<=0.8, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24599, #24610, #24638, #24673, #24760, #24782, #24798 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24602 `Ba <- (K<=1.3, Na<=0.1, Type<=4) [RHS<=2]` | #24774 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24807 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #24606, #24787, #24808, #24817 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24800 `Ba <- (K<=0.3, Si<=1.5, Type<=4) [RHS<=2]` | #24608, #24773 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24609, #24771, #24777 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24786 `Ba <- (Ca<=4, Mg<=1.5, Na<=0.1) [RHS<=2]` | #24611, #24728 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24846 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.5) [RHS<=2]` | #24616, #24674, #24741, #24748 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24649, #24671, #24742 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24620 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #24650, #24761 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24754 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #24622, #24662, #24751, #24753 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24626 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #24872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24819 `Ba <- (Al<=0.1, Ca<=1, Mg<=1.5) [RHS<=2]` | #24627, #24690, #24691, #24706, #24789, #24837, #24868, #24886, #24897, #24910, #24934, #24958 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24836 `Ba <- (K<=1, Mg<=1.3, Na<=1, Si<=1.5) [RHS<=2]` | #24629, #24630, #24631, #24683, #24698, #24710, #24711, #24765, #24829, #24864 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24632 `Ba <- (Ca<=1, ID<=15, Si<=1.5) [RHS<=2]` | #24736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24639, #24645, #24656, #24801, #24832, #24853, #24862, #24916, #24945 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24644, #24725, #24803 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24863, #24937 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24657 `Ba <- (K<=0.6, Na<=1.5, Si<=0.5) [RHS<=2]` | #24827, #24948 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24722 `Ba <- (Na<=0, Si<=1.5, Type<=4) [RHS<=2]` | #24659, #24866, #24938 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24660 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #24901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24928 `Ba <- (Al<=0.2, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #24682, #24904 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24697, #24824, #24912 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24768 `Ba <- (K<=0.7, Na<=1.5, Si<=0.6, Type<=4) [RHS<=2]` | #24702, #24708 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24713 `Ba <- (Al<=1.3, Ca<=2, ID<=15, Si<=1.5) [RHS<=2]` | #24923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24729, #24738, #24749, #24750, #24844, #24884, #24894, #24926 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24892 `Ba <- (Al<=0.2, K<=0.9, Na<=0.4) [RHS<=2]` | #24763, #24842 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24767 `Ba <- (K<=0.7, Na<=1.4, Si<=1.5, Type<=4) [RHS<=2]` | #24784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24852 `Ba <- (Ca<=3, ID<=15, K<=0.1) [RHS<=2]` | #24785, #24818, #24840, #24924 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24821, #24845, #24895 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24943 `Ba <- (ID<=15, Na<=1.5, Si<=1.5) [RHS<=2]` | #24811, #24812 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24900 `Ba <- (Al<=0.4, K<=0.1, Na<=1.5) [RHS<=2]` | #24889, #24890 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24961 `Ba <- (Al<=0.7, ID<=15, Na<=0) [RHS<=1]` | #25920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24962 `Ba <- (Al<=0.8, ID<=4, Na<=0.1) [RHS<=1]` | #24975, #25113, #25114, #25489 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25713, #25740, #25802 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25816 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #25084, #25226, #25232 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24967, #24997, #25023, #25076, #25077, #25082, #25085, #25125, #25126, #25127, #25516, #25517, #25600, #25603, #25636, #25720, #25725, #25726, #25728, #25788 | condizione ridondante × 20 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25254 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25468, #25476, #25569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #24971, #25239, #25483, #25881 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25111 `Ba <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24972, #24991, #24996, #25069, #25118, #25245, #25264, #25292, #25423, #25479, #25487, #25694, #25699, #25887 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Ba, soglia 1 | #24973 `Ba <- (Al<=0.4, ID<=15, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #25141 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25488 `Ba <- (Al<=0.8, ID<=6, Na<=0.4, Si<=1.4) [RHS<=1]` | #24974, #25115, #25116, #25248, #25250, #25491, #25888 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #24978 `Ba <- (Al<=0.7, ID<=15, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #24976, #25294, #25716 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #24977, #25147, #25486 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24979, #24980, #25715 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #25374, #25734, #25911 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24982 `Ba <- (Al<=0.7, Na<=0.1, Si<=0.4) [RHS<=1]` | #25015 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25377 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #24983, #25605, #25915 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25375 `Ba <- (K<=0.9, Na<=0.6, Si<=0) [RHS<=1]` | #24986, #25275, #25288, #25289, #25314, #25331, #25376, #25576, #25577, #25606, #25607, #25683, #25836, #25913 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24988 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #25572 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25490 `Ba <- (Al<=0.5, ID<=11, Na<=0.2, Si<=1.4) [RHS<=1]` | #24990, #25068, #25117, #25244, #25249, #25262, #25291, #25493, #25700, #25776 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25696 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24993 `Ba <- (Ca<=1, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25543, #25692 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24994 `Ba <- (Ca<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=1]` | #25135 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25741 `Ba <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #24995 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25184 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #24998, #25001, #25002, #25120, #25223, #25361, #25563, #25594, #25765, #25767, #25771, #25773, #25822, #25844, #25856 | condizione ridondante × 13; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #24999, #25000, #25033, #25036, #25057, #25123, #25196, #25198, #25212, #25218, #25220, #25224, #25317, #25318, #25319, #25332, #25339, #25340, #25350, #25351, #25352, #25353, #25355, #25356, #25360, #25362, #25363, #25364, #25380, #25381, #25382, #25383, #25384, #25385, #25386, #25387, #25388, #25390, #25391, #25408, #25413, #25414, #25429, #25431, #25434, #25436, #25441, #25449, #25451, #25518, #25519, #25520, #25522, #25526, #25562, #25623, #25637, #25638, #25639, #25640, #25642, #25643, #25647, #25648, #25653, #25654, #25663, #25668, #25732, #25766, #25778, #25779, #25783, #25789, #25790, #25791 | condizione ridondante × 73; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25003, #25071, #25421, #25455, #25456, #25457, #25460, #25540, #25541, #25557, #25619, #25620, #25681, #25797, #25860, #25861, #25862, #25865 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25858 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.5) [RHS<=1]` | #25004, #25369, #25513, #25863, #25884 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25545 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #25006, #25565, #25566, #25688, #25885 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25530 `Ba <- (Ca<=2, ID<=11, K<=1.3, Na<=0.5, Si<=1.5) [RHS<=1]` | #25007, #25008, #25009, #25060, #25134, #25422, #25690, #25693, #25697, #25698 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25105 `Ba <- (Al<=0.4, ID<=15, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25420, #25687, #25691, #25695 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25593 `Ba <- (Al<=0.1, Ca<=0, Na<=1.3) [RHS<=1]` | #25013, #25014, #25195, #25204, #25205, #25207, #25208, #25270, #25271, #25336, #25337, #25342, #25348, #25349, #25439, #25440, #25499, #25561, #25633, #25634, #25723, #25758, #25759, #25764, #25785, #25823, #25846, #25859 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25174 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25017 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #25777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25019, #25020, #25083, #25817, #25820, #25832, #25926 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25185 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #25022, #25024, #25096, #25733, #25774, #25825, #25827 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25133, #25686, #25804 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25026 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #25158, #25428, #25853 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25027 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25426, #25427 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25050 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #25028, #25161, #25527, #25795, #25897 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25315 `Ba <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=1]` | #25030, #25444 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25635 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25044, #25088, #25124, #25168, #25180, #25462, #25525, #25581, #25661, #25786, #25903, #25939, #25940 | condizione ridondante × 14 |
| RHS=Ba, soglia 1 | #25034 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #25178 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25321 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=1.5) [RHS<=1]` | #25035, #25042, #25043, #25122, #25320, #25448, #25703, #25814 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038, #25121, #25847 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25039, #25041, #25142, #25143, #25144, #25274, #25279, #25282, #25284, #25285, #25290, #25302, #25309, #25466, #25604, #25609, #25927, #25929, #25931, #25932, #25933, #25941, #25943 | condizione ridondante × 23 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25040, #25227, #25461, #25833 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25621 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #25047, #25173, #25454, #25546, #25729 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25225, #25889 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25051 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #25052, #25176, #25335, #25432, #25523, #25574, #25810 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25054 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25086, #25091, #25092, #25160, #25162, #25524, #25583, #25793 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25055 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #25575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25324, #25753, #25918, #25938 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25102 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #25059, #25103, #25233, #25258, #25470, #25492, #25567, #25689, #25775, #25807, #25879, #25880 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25478 `Ba <- (Al<=0.4, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #25061, #25063 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25062, #25475 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25871 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.5) [RHS<=1]` | #25064, #25502 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25873 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.5) [RHS<=1]` | #25065, #25066, #25067, #25128, #25872 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25070, #25152, #25261, #25505, #25531, #25869, #25870 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25072 `Ba <- (Ca<=2, K<=1.3, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25280, #25286, #25287, #25304, #25305, #25306, #25930, #25935, #25936, #25937 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073, #25188, #25190, #25584 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25229, #25230, #25928 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25087, #25093, #25166, #25571 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25582 `Ba <- (Al<=0.9, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25078, #25081, #25354, #25587, #25589 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25080, #25283, #25313, #25625, #25724, #25730, #25818 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25326 `Ba <- (Al<=0.4, K<=0.3, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25089, #25090, #25169, #25172, #25192, #25418, #25433, #25464, #25585, #25904 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25253, #25467 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25099 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #25234, #25471, #25877 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25100 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #25473, #25878 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25257 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.5) [RHS<=1]` | #25101, #25469, #25494, #25496 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25484 `Ba <- (Al<=0.2, ID<=15, Na<=0.3, Si<=1.4) [RHS<=1]` | #25106, #25240, #25613 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25107 `Ba <- (Al<=0.4, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25109 `Ba <- (Al<=0.1, ID<=11, Mg<=1.5, Na<=0.5) [RHS<=1]` | #25110, #25482, #25615 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25112 `Ba <- (Al<=0.8, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25886 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25159 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25685 `Ba <- (Ca<=2, ID<=10, K<=1.3, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25130, #25131, #25132, #25138, #25139, #25140 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25809 `Ba <- (ID<=9, K<=0.6, Na<=0.8, Si<=1.5) [RHS<=1]` | #25136, #25424 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25425 `Ba <- (ID<=9, K<=1.2, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #25137 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25146 `Ba <- (Al<=0.4, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #25801 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25150 `Ba <- (Al<=0.1, ID<=4, Na<=1.5, Type<=0) [RHS<=1]` | #25497, #25612 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25151, #25498, #25610, #25924 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25296 `Ba <- (Ca<=0, ID<=15, Si<=0.5) [RHS<=1]` | #25153, #25237, #25238, #25266, #25267, #25507, #25508, #25798, #25841, #25866, #25925 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25154, #25876 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25268 `Ba <- (Ca<=1, ID<=13, Na<=0.8, Si<=0.4) [RHS<=1]` | #25155, #25246, #25256, #25501 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25156, #25514, #25805 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25739 `Ba <- (Ca<=1, ID<=15, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #25157 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25165 `Ba <- (Al<=1.3, K<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=1]` | #25177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25167 `Ba <- (Al<=0.7, K<=1.3, Mg<=0.7, Na<=1.2, Si<=0.1) [RHS<=1]` | #25902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25175 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #25308 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25898 `Ba <- (Al<=0.6, Ca<=3, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #25181, #25183, #25901 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25452, #25826 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25586 `Ba <- (Al<=1.2, K<=1.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25189, #25417 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25191 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25300 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25792 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #25193, #25357, #25358, #25365, #25419, #25675 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25194 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.5) [RHS<=1]` | #25762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25595 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #25197, #25209, #25347, #25389, #25392, #25437, #25641, #25644, #25646, #25768, #25813 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #25893 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #25199, #25200, #25334, #25406 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25895 `Ba <- (Ca<=0, Na<=1, Si<=0.1) [RHS<=1]` | #25201, #25402, #25404, #25438 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25203 `Ba <- (Al<=0.4, Ca<=0, Na<=1.1, Si<=0.8) [RHS<=1]` | #25397, #25410, #25665 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25206 `Ba <- (Al<=0.2, Ca<=0, Na<=1.3, Si<=0.9) [RHS<=1]` | #25210, #25211, #25343, #25344, #25345, #25346, #25393, #25407, #25409, #25435, #25450, #25645, #25662, #25664, #25672, #25673, #25769 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #25894 `Ba <- (Ca<=0, Na<=0.8, Si<=0.3) [RHS<=1]` | #25213, #25215, #25398, #25401, #25655, #25657, #25670, #25671, #25794 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25848 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #25214, #25333, #25338, #25341, #25394, #25395, #25396, #25399, #25400, #25403, #25405, #25411, #25412, #25415, #25430, #25521, #25649, #25650, #25651, #25652, #25656, #25658, #25659, #25660, #25666, #25667, #25669, #25674 | condizione ridondante × 28 |
| RHS=Ba, soglia 1 | #25597 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #25219, #25221, #25222, #25359, #25564, #25731, #25770, #25772, #25780, #25892 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25231 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25259 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.5) [RHS<=1]` | #25235, #25252, #25371, #25373, #25504, #25570, #25629 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25236, #25251 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25241 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=1.5) [RHS<=1]` | #25679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25242 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Na<=0.5, Si<=1.5) [RHS<=1]` | #25680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25485 `Ba <- (Al<=0.2, ID<=15, Na<=0.5, Si<=0.5) [RHS<=1]` | #25243, #25882 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25247, #25370, #25372 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25474, #25480, #25568 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25263 `Ba <- (Ca<=2, ID<=13, Na<=0.5, Si<=0.3) [RHS<=1]` | #25532 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25297 `Ba <- (Ca<=0, ID<=5, Si<=1.5) [RHS<=1]` | #25265, #25509 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25272 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25281, #25311, #25828 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25942 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25276 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #25316, #25322, #25325, #25736, #25737, #25912, #25914 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25278 `Ba <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25303, #25934 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25803 `Ba <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25295 `Ba <- (Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #25558, #25704 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25328 `Ba <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.5) [RHS<=1]` | #25445, #25834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25330 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25677 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #25366, #25459, #25528, #25799, #25867 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25458, #25854, #25857 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25368 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25378 `Ba <- (K<=0, Na<=1.5, Si<=0) [RHS<=1]` | #25552, #25684, #25917 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25379 `Ba <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #25608, #25738 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25446, #25631, #25763, #25845 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25553 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #25463, #25588, #25761 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25465 `Ba <- (Al<=1.3, K<=0, Si<=0.1, Type<=4) [RHS<=1]` | #25573, #25752 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25705 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #25500 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25503, #25852 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25510, #25874 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25515 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #25839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25537, #25539, #25556, #25922, #25923 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25538 `Ba <- (Ca<=2, ID<=15, K<=0.7, Na<=0.1) [RHS<=1]` | #25617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25618 `Ba <- (Al<=1.3, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #25542, #25616, #25678 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #25544 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25555 `Ba <- (ID<=10, K<=1.3, Mg<=1.5, Na<=0.1) [RHS<=1]` | #25806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25743 `Ba <- (ID<=10, K<=1.3, Na<=0) [RHS<=1]` | #25611 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25622 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #25812 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25627 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #25702 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25701 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25796 `Ba <- (Ca<=3, ID<=8, K<=0.1) [RHS<=1]` | #25717, #25749 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25808 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25837 `Ba <- (Ca<=2, ID<=2, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25838 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #25851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25868 `Ba <- (Al<=0.7, ID<=10, K<=1.3, Si<=0.8) [RHS<=1]` | #25875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25944 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #26131, #26207 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #25948 `Ba <- (Al<=0.3, ID<=13, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #26054, #26057 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25949 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25950 `Ba <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #25951, #25967, #26178 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #25952 `Ba <- (Al<=0.3, ID<=5, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=0]` | #26034, #26105 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25953 `Ba <- (Al<=0.2, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #26032, #26106, #26231 | sbilanciata × 3 |
| RHS=Ba, soglia 0 | #25955 `Ba <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0]` | #26217 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25956 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #26090, #26137, #26211 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25958 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #26098, #26192, #26214 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25962 `Ba <- (ID<=2, K<=1.3, Si<=0) [RHS<=0]` | #26123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25963 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #25988, #25989, #26003, #26017, #26132, #26154, #26228, #26234, #26235, #26236, #26255 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #25965, #25997, #26002, #26019, #26031, #26042, #26043, #26046, #26047, #26050, #26069, #26080, #26149, #26176, #26181, #26271 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26071 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #25966, #26010, #26117, #26118, #26130 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25973 `Ba <- (Al<=0.2, K<=0.3, Na<=0.8, Si<=0) [RHS<=0]` | #25976, #26091, #26150, #26212 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #25974 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #26216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25975 `Ba <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #26072, #26076, #26096, #26133, #26196, #26197, #26206, #26210 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #25979 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #26048, #26049, #26081, #26128, #26145, #26267 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018, #26041, #26107, #26167 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #26004 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #26260, #26269 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26023 `Ba <- (Al<=0, ID<=9, K<=1.3, Mg<=0.6, Na<=0.8) [RHS<=0]` | #26065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26026 `Ba <- (Al<=0.2, ID<=8, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #26027, #26059, #26099, #26157 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #26028 `Ba <- (Al<=0.3, ID<=6, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #26060, #26102, #26158 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26029 `Ba <- (Al<=0.3, ID<=9, K<=1.5, Na<=0.5, Si<=0.1) [RHS<=0]` | #26103, #26232 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26040 `Ba <- (Al<=0.2, ID<=15, K<=1.3, Na<=0.6, Si<=0.1) [RHS<=0]` | #26030, #26100 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26179 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.8) [RHS<=0]` | #26033, #26062 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26051 `Ba <- (Al<=0.3, ID<=3, Mg<=1.5, Na<=0) [RHS<=0]` | #26241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26152 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #26052, #26074, #26208, #26229 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26061 `Ba <- (Al<=0.5, ID<=2, K<=1.3, Mg<=0.2, Si<=0.1) [RHS<=0]` | #26055, #26058, #26159 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26068 `Ba <- (Al<=0.1, ID<=15, K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=0]` | #26101, #26160 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #26121, #26254 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26183 `Ba <- (Al<=0.3, ID<=2, K<=1.3, Si<=0.1) [RHS<=0]` | #26264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26244 `Ba <- (Al<=0.3, ID<=15, Na<=0.3, Si<=0) [RHS<=0]` | #26248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26250 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #26251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #26275 `Fe <- (Ca<=15) [RHS<=1]` | #26273, #26274, #26276, #26277, #26278, #26279, #26281 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26469, #26470, #26577 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26476 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #26284, #26341, #26423 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285, #26342, #26424 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522, #26604 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26287 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #26609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26289 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #26288, #26442 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26290 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #26294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26291 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #26330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26292 `Fe <- (Al<=0.5, Na<=0.8, Si<=0.2) [RHS<=0]` | #26315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #26293, #26588 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26326 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #26295, #26314, #26331, #26449 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #26296, #26587 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26298 `Fe <- (Mg<=0.1, Na<=1.5) [RHS<=0]` | #26537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26379 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26300, #26317, #26328, #26415, #26593 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26301 `Fe <- (Mg<=1.5, Si<=0.4, Type<=0) [RHS<=0]` | #26563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26308 `Fe <- (Al<=0.2, Na<=1.2, Type<=2) [RHS<=0]` | #26302, #26303, #26309, #26310, #26335, #26406, #26418, #26419, #26615 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #26391 `Fe <- (ID<=7, Mg<=1.5, Type<=0) [RHS<=0]` | #26304, #26305, #26496 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26500 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #26311, #26498, #26613 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26312 `Fe <- (ID<=15, K<=0.7, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26313, #26352 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #26318, #26319, #26323, #26344, #26374, #26540, #26586, #26595 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26320 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #26385 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26321 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #26504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26363, #26434, #26465, #26519, #26584 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26327 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #26332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26446 `Fe <- (Al<=0.2, Mg<=1.4, Na<=1.5) [RHS<=0]` | #26329, #26414, #26417, #26447, #26466, #26523, #26528, #26558, #26561 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26334 `Fe <- (Al<=0.7, Mg<=1.5, Si<=0) [RHS<=0]` | #26440, #26570 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26444 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #26336, #26387, #26473, #26483, #26567 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26337 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26515 `Fe <- (ID<=9, Mg<=1.5, Na<=0.8) [RHS<=0]` | #26338, #26460, #26461 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26392 `Fe <- (Al<=0.2, ID<=13, Mg<=1.5) [RHS<=0]` | #26339 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26513 `Fe <- (ID<=9, Mg<=0.5, Na<=1.2) [RHS<=0]` | #26340, #26512, #26516 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26474 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #26343, #26404, #26436, #26539 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26345, #26361, #26362, #26364, #26548, #26575 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #26556 `Fe <- (Ca<=1, ID<=9, Si<=1.5, Type<=0) [RHS<=0]` | #26346, #26367, #26471 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26347, #26459, #26518, #26546, #26551, #26553, #26555, #26557, #26581, #26614 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26502 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #26348, #26368, #26370, #26451, #26547 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26350 `Fe <- (Al<=0.5, ID<=9, Si<=0.7, Type<=0) [RHS<=0]` | #26428, #26582 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26578 `Fe <- (Al<=0.5, ID<=15, K<=0.7, Si<=0.4) [RHS<=0]` | #26351, #26427 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26353 `Fe <- (Al<=0.5, Ca<=1, Na<=1.5, Si<=0.4) [RHS<=0]` | #26356, #26531, #26589, #26592 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26441 `Fe <- (Na<=0, Si<=1.5, Type<=1) [RHS<=0]` | #26359, #26360, #26405 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26612 `Fe <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=0]` | #26365, #26549 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550, #26554, #26610 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26455 `Fe <- (ID<=13, K<=0.3, Si<=0.1) [RHS<=0]` | #26372, #26490 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26572 `Fe <- (K<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26373, #26376, #26386, #26505, #26506, #26507, #26560, #26565, #26568, #26590 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26377 `Fe <- (Al<=0.5, Na<=1.5, Si<=0.4, Type<=2) [RHS<=0]` | #26420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26378, #26541 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26422 `Fe <- (Al<=0.2, ID<=13, K<=0.6) [RHS<=0]` | #26381, #26421, #26573 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26416 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.5) [RHS<=0]` | #26388, #26390, #26525, #26532 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26450 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #26389, #26463, #26597 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26393 `Fe <- (Al<=0.4, ID<=6, Mg<=1.5) [RHS<=0]` | #26435 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26395 `Fe <- (Al<=0.3, ID<=9, Mg<=1.5) [RHS<=0]` | #26430, #26583 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26396 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #26426, #26536 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26398, #26464 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26520 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26412, #26495 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26429 `Fe <- (Al<=0.4, ID<=9, Na<=1.5, Si<=0.5) [RHS<=0]` | #26431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26542 `Fe <- (Ca<=1, ID<=5, K<=0.7) [RHS<=0]` | #26432, #26544, #26603 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26511 `Fe <- (ID<=4, Mg<=0.7, Na<=1.5) [RHS<=0]` | #26433, #26605 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26497 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #26437, #26527 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26509 `Fe <- (Al<=0, Mg<=1.5) [RHS<=0]` | #26445, #26616 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26448 `Fe <- (Al<=0.4, K<=0, Si<=1.5) [RHS<=0]` | #26559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26462, #26552, #26580 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26458 `Fe <- (ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26579 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26481, #26566, #26571 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26503 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26486 `Fe <- (Al<=0.2, ID<=15, Si<=0.5) [RHS<=0]` | #26576 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26501 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #26517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26510 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #26574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533, #26569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26564, #26591 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26543 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #26545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #26621 `Type <- (Ca<=15) [RHS<=6]` | #26619, #26620, #26622, #26623, #26624, #26625, #26626 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #26639 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26628, #26630, #26637, #26640, #26642, #26643, #26645 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Type, soglia 5 | #26629 `Type <- (Al<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26635, #26638 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636, #26646 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26674 `Type <- (Al<=0.5, ID<=15, Na<=0.3) [RHS<=2]` | #26675, #26768 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 2 | #26676 `Type <- (Al<=0.5, Ca<=0, ID<=15) [RHS<=2]` | #26767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26764 `Type <- (ID<=14, Mg<=1.3) [RHS<=2]` | #26726, #26765 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26939 `Type <- (Ca<=2, ID<=3, Mg<=1.5) [RHS<=1]` | #26774, #26775, #26898, #26961, #26963, #26995 | sbilanciata × 6 |
| RHS=Type, soglia 1 | #26776 `Type <- (Al<=1.5, ID<=7, Na<=0.5) [RHS<=1]` | #26965, #26981, #27007, #27099 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26777 `Type <- (Al<=1.5, ID<=8, Na<=0.3) [RHS<=1]` | #26966, #26982, #27089 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #26778 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #26972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27048 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #26779, #26964, #26980, #27071, #27088 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26968 `Type <- (ID<=3, K<=1, Na<=0.8) [RHS<=1]` | #26780, #26957, #26971, #26983, #27006, #27098 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #26784, #26871, #27060, #27082 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26785 `Type <- (Al<=0.1, ID<=6, Na<=1.5) [RHS<=1]` | #26787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26942 `Type <- (ID<=15, Mg<=1, Si<=1.5) [RHS<=1]` | #26789, #26790, #26832, #26837, #26844, #26855, #26858, #26880, #26881, #26920, #26929, #26935, #26947, #26948, #26949, #27016 | condizione ridondante × 10; sbilanciata × 6 |
| RHS=Type, soglia 1 | #27020 `Type <- (Al<=0.5, Ca<=2, ID<=15, Mg<=1.5, Si<=0.4) [RHS<=1]` | #26791, #26792, #26805 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27027 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Si<=0.6) [RHS<=1]` | #26793, #26926, #26987, #27105 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26794 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26795 `Type <- (Al<=0.7, ID<=15, Mg<=1.4, Na<=0.8, Si<=0.9) [RHS<=1]` | #26796, #26802 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26804 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #26797, #26850, #26885, #26912, #27050 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26913 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #26798, #26883, #26922, #26923 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27000 `Type <- (Ca<=1, ID<=9, Na<=0.5, Si<=1.5) [RHS<=1]` | #26800, #26808 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27030 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26803, #26932, #27021 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27072 `Type <- (Ca<=2, ID<=7, Na<=0.5) [RHS<=1]` | #26806, #26812, #26859 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26807 `Type <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26823, #26834, #26854, #26934 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #26809 `Type <- (Ca<=2, ID<=15, Mg<=1.1, Na<=0.5) [RHS<=1]` | #26811, #26927 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26851 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #26814, #26848, #26852, #26937, #26938, #26959, #27024, #27056, #27076 | condizione ridondante × 9 |
| RHS=Type, soglia 1 | #26930 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #26816, #26821 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26822 `Type <- (ID<=13, Mg<=1.5, Na<=0.2, Si<=1.4) [RHS<=1]` | #26817, #26856, #26931 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26900 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #26818, #26840, #26905, #26944, #26997, #27003, #27005, #27029, #27040, #27079, #27081, #27092, #27093, #27102 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Type, soglia 1 | #27094 `Type <- (ID<=9, Na<=0.6, Si<=0.2) [RHS<=1]` | #26819, #26897, #27034 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26924 `Type <- (Al<=1.5, ID<=8, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26820, #26830, #26853, #27085 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26824, #26836, #26857, #26936 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26826 `Type <- (ID<=14, K<=0.1, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26827, #26828, #26876, #26877, #26882, #27045 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26829, #26835, #26862, #26863, #26865, #26866, #26879, #26970 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27090 `Type <- (ID<=9, Na<=0.1, Si<=0.8) [RHS<=1]` | #26831, #27004 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26833 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26943 `Type <- (ID<=3, Mg<=1.5, Si<=1.4) [RHS<=1]` | #26838, #26845, #26899, #26921, #27018, #27033 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26843, #26911, #26954, #27015 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26847, #26989 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26861 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #26888, #26895, #27038 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26992 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.5, Si<=1.5) [RHS<=1]` | #26872, #26993 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26873 `Type <- (Al<=0.4, Ca<=1, ID<=15, K<=0.1, Na<=0.5) [RHS<=1]` | #26892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26914 `Type <- (Fe<=0, ID<=14, K<=0.1, Mg<=1.4) [RHS<=1]` | #26874, #26907, #26908, #26915, #26917, #26918, #27023, #27025, #27066, #27069, #27070 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26878 `Type <- (ID<=15, K<=0, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26896, #27031 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26889 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #26890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26893 `Type <- (Al<=0.4, ID<=10, K<=0.1, Na<=1.4, Si<=0.4) [RHS<=1]` | #26894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26901 `Type <- (Al<=1, ID<=7, Si<=0.1) [RHS<=1]` | #26902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26904 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #27084 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26925, #27063, #27064, #27083, #27104 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #27026 `Type <- (Al<=0.7, ID<=15, Mg<=1.3, Si<=1.5) [RHS<=1]` | #26933, #27012 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26950 `Type <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.4, Na<=1.5) [RHS<=1]` | #27011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26975, #26988, #26991 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26996 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #27080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #27067 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #27103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27036 `Type <- (Al<=0.1, ID<=13, K<=0, Si<=1.2) [RHS<=1]` | #27037, #27039, #27043, #27054 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #27075 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27087 `Type <- (Al<=0.5, ID<=9, Na<=1.5, Si<=0.4) [RHS<=1]` | #27108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27106 `Type <- (Al<=0.4, Ca<=2, ID<=13, Si<=0.4) [RHS<=1]` | #27109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27157, #27197, #27278, #27325, #27410, #27430, #27436 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27316 `Type <- (ID<=1, K<=1.3, Na<=0.7) [RHS<=0]` | #27114, #27158, #27256, #27279, #27431 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27165, #27317, #27412 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27181 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #27117, #27318, #27416 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27119 `Type <- (Al<=1.5, ID<=2, Na<=0.2) [RHS<=0]` | #27159, #27257, #27281, #27326, #27415, #27441 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27146 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #27120, #27123, #27176, #27227, #27229, #27230, #27239, #27241, #27242, #27244, #27304, #27348, #27385 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27280 `Type <- (ID<=2, Mg<=0, Na<=0.7) [RHS<=0]` | #27127, #27132, #27133, #27140, #27141, #27147, #27148, #27160, #27268, #27269, #27276, #27428 | condizione ridondante × 12 |
| RHS=Type, soglia 0 | #27131 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27139, #27156, #27271, #27272, #27273 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #27134 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27142, #27189, #27311, #27346 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27313 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #27152, #27253, #27336, #27402, #27423 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27335 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #27199, #27201, #27254, #27255, #27306, #27322, #27399, #27409, #27425, #27426, #27427, #27429 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27209 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #27353, #27411 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27320 `Type <- (ID<=2, K<=1.3, Na<=0.2) [RHS<=0]` | #27270, #27274, #27391, #27392 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27419 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #27297 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27315 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #27437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27438 `Type <- (Ca<=1, ID<=3, Na<=0.2) [RHS<=0]` | #27321 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27414 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #27338, #27434 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 24501 | `Ba <- (Mg<=1.5) [RHS<=3]` | 1339 |
| 24510 | `Ba <- (Type<=15) [RHS<=3]` | 2352 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 63.84%; il minimo è 63.84%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 14009 regole riduce il termine quadratico di circa **3.8 volte** ((27445/14009)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 8000 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_3/soglia_15/rfd_potate_glass_107_3_soglia_15.csv`
