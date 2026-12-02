# Potatura semantica delle RFD — glass_22_2, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_22_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 16275 |
| RFD rimosse | 11170 |
| Riduzione | 40.7% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 16275 |
| Cluster con più di una RFD | 2343 |
| Cluster da una sola RFD | 13932 |
| RFD con donor set vuoto (non fuse) | 12724 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.84x |

## Lettura del risultato

La riduzione è 40.7% (11170 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2343 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 14 regole; rappresentante scelta: #24865 `Ba <- (Ca<=2, Na<=0.6, Si<=1.5, Type<=4) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 24553 | `Ba <- (Ca<=2, Mg<=1.5, Na<=0.6, Si<=1.5) [RHS<=2]` | 4 | 188 | 0.8093 | 0.0513 | sbilanciata (somma distanze 0.8093 contro 0.6611) |
| 24717 | `Ba <- (Ca<=2, K<=1.3, Na<=0.6, Si<=1.5, Type<=4) [RHS<=2]` | 5 | 195 | 0.6617 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 24865 | `Ba <- (Ca<=2, Na<=0.6, Si<=1.5, Type<=4) [RHS<=2]` | 4 | 196 | 0.6611 | 0.0000 | **rappresentante** |

La regola #24717 ha 5 attributi LHS contro 4 di #24865, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 71 regole; rappresentante scelta: #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 19632 | `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | 4 | 10 | 3.8091 | 0.0000 | **rappresentante** |
| 19634 | `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=0.5) [RHS<=2]` | 4 | 10 | 3.8091 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 19635 | `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | 4 | 9 | 6.2455 | 0.1000 | sbilanciata (somma distanze 6.2455 contro 3.8091) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #19632 ha la somma di distanze minima (3.8091). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #19635 (6.2455). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #349 `Na <- (Al<=1, ID<=1, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #12, #14 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #325 `Na <- (Ca<=0, ID<=7, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #13, #45, #47, #48, #49, #50, #142, #143, #144, #154, #155, #156, #171, #179, #181, #202, #246, #260, #262, #263, #271, #275, #279, #280, #281, #282, #283, #287, #288, #289, #326 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #310 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #145 `Na <- (Ca<=0, ID<=7, Si<=0.1) [RHS<=1.5]` | #18, #30, #31, #82, #93, #95, #122, #150, #180, #182, #184, #186, #193, #194, #198, #205, #206, #207, #215, #225, #229, #234, #251, #255, #296, #299, #306, #313, #314, #315, #316, #317, #324, #333, #359, #362, #365, #366, #367, #368 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #238 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Type<=0) [RHS<=1.5]` | #19, #20, #21, #29, #37, #57, #63, #64, #69, #70, #72, #74, #77, #78, #79, #80, #84, #86, #90, #117, #118, #119, #120, #125, #126, #127, #128, #129, #187, #190, #192, #240 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #212 `Na <- (Al<=0, K<=0, Si<=1.4, Type<=1) [RHS<=1.5]` | #22, #32, #33, #38, #237, #239, #297, #312, #321, #369, #374, #380 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1.5 | #23 `Na <- (Al<=0, Ca<=4, K<=0.2, Mg<=1.5, Type<=1) [RHS<=1.5]` | #34, #379, #381 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #24 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #108, #110, #377 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #87 `Na <- (Ca<=2, K<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.5]` | #25, #231 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #26 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #375, #376 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #233 `Na <- (Ca<=0, Mg<=0.3, Si<=0.6, Type<=0) [RHS<=1.5]` | #27, #59, #65, #66, #67, #76, #97, #195, #311, #360 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #28, #196, #197, #382 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #216 `Na <- (Ca<=0, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #35, #58, #60, #81, #91, #92, #107, #116, #189, #191, #208, #210, #232, #235, #303 | condizione ridondante × 15 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #36, #88, #89, #147, #308 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #44 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8, Type<=0) [RHS<=1.5]` | #39, #43, #138, #140 | sbilanciata × 4 |
| RHS=Na, soglia 1.5 | #40 `Na <- (Ca<=2, ID<=15, K<=0.4, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.5]` | #136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #137, #264, #266 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #199 `Na <- (Ca<=1, ID<=15, Mg<=1.3, Si<=0.5, Type<=0) [RHS<=1.5]` | #42 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #141 `Na <- (Al<=0.9, Ca<=1, ID<=9, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.5]` | #51 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #104, #373 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #220 `Na <- (ID<=1, K<=0.1, Si<=1) [RHS<=1.5]` | #53, #105, #352 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #222 `Na <- (ID<=1, K<=0, Si<=1.1) [RHS<=1.5]` | #55, #83, #300 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #56 `Na <- (Al<=0.4, Ca<=0, Mg<=0.7, Si<=1, Type<=1) [RHS<=1.5]` | #62, #75, #85, #109, #121, #123, #124, #130, #188, #302 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #68 `Na <- (Al<=0.3, Ca<=2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #115 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #322 `Na <- (Al<=0.4, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.5]` | #71, #114 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #94, #96, #98, #364 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #372 `Na <- (ID<=15, Mg<=1.3, Si<=0.2, Type<=0) [RHS<=1.5]` | #100, #102, #265, #267 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #292 `Na <- (ID<=7, Mg<=1.5, Si<=0.1) [RHS<=1.5]` | #101, #166, #334, #340 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #370 `Na <- (Al<=1, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #103, #131, #358 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #209 `Na <- (Al<=0.7, Ca<=0, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #106, #301, #304, #305, #307, #309, #361 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #295 `Na <- (Fe<=0, ID<=7, Mg<=1.5, Si<=0.2) [RHS<=1.5]` | #132, #149, #227 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #133, #135, #152, #159, #162, #277 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #139, #272, #274 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #151 `Na <- (Al<=0.4, Ca<=1, ID<=5, Mg<=1.5, Si<=0.9) [RHS<=1.5]` | #172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #338 `Na <- (Al<=0.4, ID<=7, Mg<=1.5, Si<=0.2) [RHS<=1.5]` | #158 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #341 `Na <- (Al<=0.3, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #160, #161 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #177, #204, #245, #247, #249, #250 | condizione ridondante × 7 |
| RHS=Na, soglia 1.5 | #165 `Na <- (Al<=0.7, Ca<=2, ID<=13, Mg<=0.3, Si<=0.6) [RHS<=1.5]` | #164, #170 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #169, #347 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #173, #178, #256, #258, #259, #273, #286 | condizione ridondante × 7 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #276 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #175, #253 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #176, #203, #257 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #183 `Na <- (Al<=1.2, Ca<=1, ID<=15, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #200, #248, #252, #254 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #185 `Na <- (ID<=8, Si<=0.1, Type<=0) [RHS<=1.5]` | #214, #218, #241, #242, #243, #291, #353, #356, #357 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #217 `Na <- (Al<=0.3, K<=0, Si<=0) [RHS<=1.5]` | #298 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #224 `Na <- (Al<=0.9, Ca<=1, Fe<=0, ID<=5, Mg<=1.5, Si<=0.9) [RHS<=1.5]` | #228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #278 `Na <- (Al<=0.4, Ca<=1, ID<=15, K<=0.5, Mg<=0.7, Si<=0.7) [RHS<=1.5]` | #269, #270 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #339 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #508 `Na <- (Ca<=0, ID<=15, K<=0.2, Mg<=0.2) [RHS<=1.4]` | #384, #387, #388, #389, #390, #391, #392, #394, #395, #399, #401, #403, #412, #413, #416, #417, #419, #420, #423, #424, #428, #435, #438, #450, #452, #457, #462, #478, #482, #484, #489, #491, #497, #498, #500, #501, #502, #504, #509, #594, #609, #615, #616, #620, #638, #639, #640, #650, #651, #652, #655, #659, #677, #678, #679 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #432, #553, #610, #661, #674 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #472 `Na <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1.4]` | #386, #400, #404, #406, #425, #426, #431, #458, #459, #467, #469, #499, #503, #505, #506, #521, #522, #557, #565, #571, #583, #590, #591, #592, #593, #595, #602, #623, #630, #637, #646, #647, #648, #649, #656, #657, #658, #660, #668, #669, #676 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #421 `Na <- (Al<=0, Si<=0.5, Type<=0) [RHS<=1.4]` | #393, #396, #418, #422, #471, #473, #526, #548, #549, #556, #564, #598, #599, #621, #625, #626, #627, #628, #629, #636, #642, #653, #654, #681, #682, #683, #684, #686 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #397 `Na <- (Al<=0.2, Ca<=3, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #398, #483, #541, #551 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #405 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0, Type<=3) [RHS<=1.4]` | #692, #693 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #407 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #622 `Na <- (Al<=0.8, Ca<=2, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #408, #415, #561 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #488 `Na <- (Al<=0.9, Ca<=1, ID<=15, K<=0.3, Mg<=1.5, Si<=0.7) [RHS<=1.4]` | #409, #411, #477, #496 | sbilanciata × 4 |
| RHS=Na, soglia 1.4 | #414 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #611 `Na <- (Ca<=1, K<=0, Mg<=0) [RHS<=1.4]` | #429, #430, #445, #463, #507, #510, #573, #670 | condizione ridondante × 8 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #433, #434, #437, #470 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #644 `Na <- (Al<=0.8, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.4]` | #436, #490, #544, #558, #645 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #439, #475, #481 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #495 `Na <- (Al<=0.5, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #440, #476 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #474 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #442, #494 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #455, #460, #555 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.4 | #446 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.4]` | #448, #449, #451, #453 | sbilanciata × 4 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #447, #563, #612 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #461 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #454, #542, #554 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #464 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Si<=1, Type<=0) [RHS<=1.4]` | #465, #466, #515, #517, #536 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #600 `Na <- (Al<=0, Mg<=0.4, Si<=0.5, Type<=1) [RHS<=1.4]` | #468 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #479, #540, #547, #568, #617, #618, #634, #635, #680 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #543 `Na <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1.4]` | #485, #545, #569 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #511 `Na <- (Ca<=0, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #580, #662 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #514 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.8, Type<=1) [RHS<=1.4]` | #512, #513 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #516 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=1, Type<=1) [RHS<=1.4]` | #539 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #524 `Na <- (Ca<=2, K<=0, Si<=0.1, Type<=3) [RHS<=1.4]` | #559, #663, #664 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #584 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=1) [RHS<=1.4]` | #528, #614 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #531 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #533, #574, #576, #578, #579, #582 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #550 `Na <- (Al<=0.8, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #560 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=0.6) [RHS<=1.4]` | #624 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #613 `Na <- (Ca<=2, ID<=11, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.4]` | #562 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #671 `Na <- (Ca<=2, K<=0, Si<=0) [RHS<=1.4]` | #567, #588 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #570 `Na <- (Al<=0, Ca<=5, Si<=0.4, Type<=1) [RHS<=1.4]` | #601, #665 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #572 `Na <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #605, #608 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #575 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #689, #700 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #619 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #666 `Na <- (Al<=0, Ca<=5, K<=0.4, Si<=0.5, Type<=1) [RHS<=1.4]` | #694, #702 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #699 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #688 `Na <- (Al<=0.2, K<=0, Mg<=0.7, Si<=1, Type<=0) [RHS<=1.4]` | #697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #690 `Na <- (Al<=0.8, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=1.4]` | #696, #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #704 `Na <- (Ca<=0, Mg<=0, Si<=0.1) [RHS<=1.3]` | #708, #709, #716, #731, #746, #756, #769, #772, #791, #810, #846, #854, #857, #861, #864, #865, #866, #871, #872, #884, #898, #900, #906, #910, #944, #948, #964, #965, #972, #973, #974, #982, #983, #986, #997, #998, #1000, #1001, #1003 | condizione ridondante × 39 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730, #834 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #707 `Na <- (ID<=8, Si<=0) [RHS<=1.3]` | #732, #797, #996 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #733 `Na <- (Al<=0, Si<=0.3, Type<=1) [RHS<=1.3]` | #711, #712, #713, #727, #728, #734, #735, #860, #873, #891, #896, #914, #918, #919, #923, #931, #933, #934, #981, #987, #994, #1008, #1021, #1032, #1033, #1034 | condizione ridondante × 26 |
| RHS=Na, soglia 1.3 | #729 `Na <- (Al<=0.1, Ca<=0, ID<=15, K<=0.1, Si<=1.1) [RHS<=1.3]` | #714, #715, #717, #740, #751, #767, #768, #771, #773, #777, #781, #940 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #719 `Na <- (Ca<=2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #720, #750 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #739 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=1.5, Si<=0.8) [RHS<=1.3]` | #721, #722 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #723 `Na <- (Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #922 `Na <- (Ca<=1, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #724, #753 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #839 `Na <- (Al<=0.7, ID<=15, K<=0.2, Mg<=1.4, Si<=0.3) [RHS<=1.3]` | #726, #785, #800, #837, #870 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #736 `Na <- (Ca<=1, ID<=8, K<=0, Mg<=1.5, Si<=0.9) [RHS<=1.3]` | #745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #836 `Na <- (Al<=0.7, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #738, #845 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #742 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=0.2, Si<=0.3) [RHS<=1.3]` | #848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #747 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #748, #754, #792, #795 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #757 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.3]` | #758, #760, #811 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #859 `Na <- (Al<=0.1, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1.3]` | #759, #762, #764, #789, #794, #805, #806, #879, #897, #958, #963, #985 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #920 `Na <- (Al<=0, Mg<=0.1, Si<=1, Type<=1) [RHS<=1.3]` | #761 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #763 `Na <- (Al<=0.4, Ca<=2, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.3]` | #809, #851, #941, #942, #943 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #770 `Na <- (Al<=0.9, Ca<=1, ID<=11, K<=0.2, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #945 `Na <- (Al<=0.5, Ca<=2, ID<=15, Mg<=0, Si<=0.8) [RHS<=1.3]` | #774, #888 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #776, #780 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #779, #825, #827, #835, #868, #869, #939, #953, #1004 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #858 `Na <- (Al<=0.1, Ca<=0, K<=0.4, Si<=0.2) [RHS<=1.3]` | #793, #804, #877, #880, #881, #908, #984 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #798 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=3) [RHS<=1.3]` | #853, #961, #968, #988 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #799 `Na <- (Ca<=4, K<=0, Si<=0, Type<=3) [RHS<=1.3]` | #856, #874, #909, #927, #930, #936, #962, #990, #991, #1017 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #801 `Na <- (ID<=8, K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #995 `Na <- (Al<=0, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.3]` | #802, #955, #1006, #1007, #1026, #1027 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #907 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #803, #807, #816, #876, #878, #887, #892, #893, #894, #899 | condizione ridondante × 10 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #813 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #814 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1010 `Na <- (Al<=0.2, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #820 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #822 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #824 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #867 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #828 `Na <- (Al<=0.2, ID<=8, K<=0, Mg<=1.5, Si<=0.9) [RHS<=1.3]` | #833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #830 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #829, #843 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #831 `Na <- (Al<=0.8, ID<=5, K<=0, Mg<=0.3, Si<=0.6) [RHS<=1.3]` | #850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #840 `Na <- (Al<=0.2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #842 `Na <- (Al<=0.7, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #954 `Na <- (Al<=0.8, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #847, #852, #938, #979, #980, #1005 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #903, #904, #959, #967, #969, #970, #1002, #1016, #1019 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #975 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.1) [RHS<=1.3]` | #863, #989 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #882, #889, #901 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #916 `Na <- (Al<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=1.3]` | #885, #937 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #886 `Na <- (Al<=0.7, Ca<=0, K<=0.3, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917, #956 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #925 `Na <- (Al<=0.1, K<=0, Mg<=1, Si<=0.7) [RHS<=1.3]` | #957, #971, #1023, #1024 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #928 `Na <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1.3]` | #1018 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #932 `Na <- (Al<=0.1, K<=0, Mg<=0, Si<=0.9) [RHS<=1.3]` | #1038 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #952 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.3) [RHS<=1.3]` | #946 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #950 `Na <- (Al<=0.5, ID<=15, Mg<=0, Si<=0.3) [RHS<=1.3]` | #1035 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #1011 `Na <- (Al<=0.1, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #1009, #1020, #1025 | sbilanciata × 3 |
| RHS=Na, soglia 1.3 | #1012 `Na <- (Al<=0.2, K<=0, Mg<=0, Si<=0.9, Type<=3) [RHS<=1.3]` | #1037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1015 `Na <- (Al<=0.7, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=1.3]` | #1029, #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1047 `Na <- (Al<=0, K<=0, Si<=0.4) [RHS<=1.2]` | #1042, #1049, #1050, #1051, #1052, #1053, #1056, #1057, #1058, #1066, #1067, #1068, #1109, #1121, #1154, #1155, #1160, #1163, #1167, #1179, #1189, #1190, #1192, #1206, #1220, #1221, #1237, #1238, #1239, #1242, #1271, #1274, #1284, #1289, #1292, #1296, #1297, #1316, #1317, #1327, #1328, #1329, #1333, #1334, #1336, #1340, #1342, #1347, #1348, #1349, #1350, #1351, #1355 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1301 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #1043, #1089, #1268 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1044 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #1083, #1230, #1265 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1134 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.5) [RHS<=1.2]` | #1045, #1080, #1081, #1132, #1145, #1232 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1046 `Na <- (Ba<=2, ID<=2, Mg<=0, Si<=0.4) [RHS<=1.2]` | #1082, #1187 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1122 `Na <- (Al<=0, ID<=3, Si<=1.5) [RHS<=1.2]` | #1048, #1054, #1055, #1092, #1095, #1096, #1097, #1103, #1108, #1112, #1113, #1114, #1115, #1116, #1133, #1135, #1137, #1139, #1150, #1151, #1158, #1161, #1171, #1172, #1175, #1177, #1193, #1194, #1196, #1203, #1204, #1216, #1217, #1226, #1227, #1247, #1250, #1251, #1252, #1256, #1263, #1264, #1278, #1279, #1280, #1281, #1282, #1283, #1286, #1287, #1288, #1290, #1291, #1300, #1302, #1305, #1309, #1314, #1323, #1324, #1326, #1346 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.2 | #1285 `Na <- (Al<=0.2, Ca<=3, ID<=3, K<=0) [RHS<=1.2]` | #1059, #1090, #1159, #1304 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1060 `Na <- (Al<=0.8, Ca<=3, ID<=3, K<=0, Mg<=0) [RHS<=1.2]` | #1147, #1149, #1165, #1166, #1174, #1214, #1248, #1258 | a parità di distanza, si tiene la prima nell'ordine del file × 6; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1061, #1065, #1070, #1071, #1130, #1131, #1146, #1225 | condizione ridondante × 8 |
| RHS=Na, soglia 1.2 | #1198 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #1062, #1063, #1094, #1125, #1126, #1205, #1207 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1257 `Na <- (Al<=1.1, Ca<=2, ID<=1, Mg<=1.5, Si<=0.7) [RHS<=1.2]` | #1069, #1106, #1245, #1344, #1356 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1072 `Na <- (ID<=3, K<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #1188, #1293 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1073 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1183, #1298 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1311 `Na <- (Al<=0.7, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.2]` | #1074, #1148, #1168, #1312 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1075, #1091, #1173, #1213, #1243, #1260, #1275, #1306, #1332, #1343 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1144, #1169, #1185, #1307 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1140 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #1079 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1085, #1088, #1118, #1119, #1330, #1331 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1086 `Na <- (Al<=0.1, Ca<=0, ID<=3, K<=0.1, Si<=1.1) [RHS<=1.2]` | #1102, #1129, #1253 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1087 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1093 `Na <- (Ca<=1, ID<=9, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #1124 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1098 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #1156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1182 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1099, #1254, #1261 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1104, #1105, #1157 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1107 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111, #1249, #1255, #1266 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1162 `Na <- (Al<=0.2, ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1127, #1128 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1199 `Na <- (K<=0, Mg<=0.5, Si<=0.1, Type<=0) [RHS<=1.2]` | #1136, #1208, #1235, #1353 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1181, #1318, #1320, #1338 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1143 `Na <- (Ca<=4, K<=0, Si<=0, Type<=1) [RHS<=1.2]` | #1200, #1201, #1210, #1215, #1236, #1241, #1319, #1322, #1337, #1354 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1170 `Na <- (Al<=1, ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #1262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1234, #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1276 `Na <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1191, #1345 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1202 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #1212, #1219, #1233, #1267 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1244 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1270 `Na <- (Al<=0.1, ID<=12, Mg<=0, Si<=1) [RHS<=1.2]` | #1240, #1272 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1335 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #1269, #1315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1357 `Na <- (ID<=15, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1409, #1410, #1423, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1359 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1449 `Na <- (Al<=0.3, ID<=11, K<=0.4, Si<=0.1) [RHS<=1.1]` | #1361 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1383 `Na <- (Ca<=0, ID<=1, Si<=0.2) [RHS<=1.1]` | #1362, #1370, #1372, #1384, #1386, #1387, #1394, #1399, #1400, #1404, #1405, #1412, #1416, #1417, #1418, #1419, #1424, #1428, #1450, #1452, #1453, #1466, #1467, #1468, #1476, #1487 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.1 | #1442 `Na <- (Al<=0.5, ID<=14, K<=0.1, Si<=0.1) [RHS<=1.1]` | #1363, #1421, #1422, #1459 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1364, #1407, #1425, #1469 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1377 `Na <- (Al<=0, K<=0, Si<=0.1) [RHS<=1.1]` | #1368, #1375, #1376, #1379, #1382, #1392, #1402, #1427, #1456, #1458, #1464, #1472 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1447 `Na <- (Al<=0.5, ID<=9, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1369, #1446, #1451 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #1371 `Na <- (Ca<=1, ID<=14, K<=0, Si<=0.1) [RHS<=1.1]` | #1411 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1374 `Na <- (ID<=5, Si<=0) [RHS<=1.1]` | #1380, #1385, #1391, #1393, #1397, #1398, #1426, #1430, #1431, #1435, #1445, #1465, #1474, #1478, #1480, #1482, #1483 | condizione ridondante × 17 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1429, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1463 `Na <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=1.1]` | #1432, #1441 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1433 `Na <- (K<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #1444 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1471 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1437, #1440, #1485, #1486 | condizione ridondante × 5 |
| RHS=Na, soglia 1.1 | #1443 `Na <- (Al<=0.8, ID<=1, K<=0, Si<=1.1) [RHS<=1.1]` | #1454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1490, #1500, #1518, #1520, #1535 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1 | #1509 `Na <- (K<=0, Mg<=0.7, Si<=0.1, Type<=0) [RHS<=1]` | #1491, #1497, #1501, #1522, #1531, #1533 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1 | #1505 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #1494, #1508, #1512, #1525, #1529, #1530, #1536, #1539, #1542, #1547 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1526 `Na <- (ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #1496, #1528 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1504 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #1498, #1510, #1516, #1519, #1523, #1532, #1543, #1544, #1545, #1546 | condizione ridondante × 10 |
| RHS=Na, soglia 1 | #1534 `Na <- (Al<=0.5, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1499, #1521 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1514 `Na <- (ID<=8, K<=0, Si<=0.1, Type<=0) [RHS<=1]` | #1538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1610 `Na <- (Al<=0.5, Ca<=0, ID<=2, Si<=0.1) [RHS<=0.9]` | #1548, #1549, #1551, #1552, #1554, #1567, #1581, #1582, #1587, #1599, #1600, #1601, #1602, #1604, #1606 | condizione ridondante × 15 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1557, #1558, #1564, #1611, #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1556 `Na <- (Al<=0.7, ID<=7, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1560, #1585 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1559, #1572, #1578, #1579, #1592, #1594, #1608 | condizione ridondante × 7 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1568, #1591 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1565 `Na <- (ID<=4, K<=0.2, Si<=0) [RHS<=0.9]` | #1588, #1589, #1595 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1597 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #1580 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1590 `Na <- (Al<=0.5, ID<=4, K<=0.3, Si<=0.1) [RHS<=0.9]` | #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1641 `Na <- (Al<=0.5, ID<=4, Mg<=0, Si<=0.1) [RHS<=0.8]` | #1614 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #1650 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #1619, #1621, #1631, #1646, #1651 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1640 `Na <- (ID<=2, K<=0.2, Mg<=0, Si<=0.1) [RHS<=0.8]` | #1625, #1637, #1648, #1656, #1657, #1661 | condizione ridondante × 6 |
| RHS=Na, soglia 0.8 | #1627 `Na <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.8]` | #1639, #1652, #1659 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1663 `Na <- (Al<=0.4, ID<=15, K<=0, Mg<=1.5, Si<=0) [RHS<=0.7]` | #1664, #1697 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.7 | #1685 `Na <- (Al<=0, Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #1666, #1671, #1674, #1675, #1684, #1687, #1696, #1699 | condizione ridondante × 8 |
| RHS=Na, soglia 0.7 | #1689 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #1670, #1679 | condizione ridondante × 2 |
| RHS=Na, soglia 0.7 | #1690 `Na <- (Al<=0, ID<=14, Si<=0.1) [RHS<=0.7]` | #1677, #1680 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #1719 `Na <- (Ca<=2, ID<=2, K<=0, Si<=0.1) [RHS<=0.6]` | #1700, #1701, #1715, #1718, #1722, #1726, #1727, #1730, #1733, #1735, #1740, #1744, #1746, #1753, #1759 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 0.6 | #1703 `Na <- (Al<=0.3, ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #1709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #1721 `Na <- (ID<=7, K<=0, Si<=0) [RHS<=0.6]` | #1704, #1708, #1712, #1734, #1745, #1747 | condizione ridondante × 6 |
| RHS=Na, soglia 0.6 | #1710 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.6]` | #1711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #1750 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #1723, #1736, #1738, #1743 | condizione ridondante × 4 |
| RHS=Na, soglia 0.6 | #1752 `Na <- (Al<=0.1, ID<=1, Si<=0.1) [RHS<=0.6]` | #1755 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #1756 `Na <- (Al<=0.1, ID<=15, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #1758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #1763 `Na <- (Al<=0.1, ID<=5, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0.5]` | #1760, #1761, #1767, #1772, #1773, #1774, #1776, #1777, #1779, #1785, #1789, #1790, #1791, #1795 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Na, soglia 0.5 | #1784 `Na <- (Al<=0, ID<=7, K<=0, Si<=0.1) [RHS<=0.5]` | #1762, #1764, #1768, #1770, #1775, #1778, #1781, #1793, #1794, #1796 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #1766 `Na <- (Al<=0.1, ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=0.5]` | #1769 | condizione ridondante × 1 |
| RHS=Na, soglia 0.3 | #1822 `Na <- (Al<=0, ID<=1, Si<=0.1) [RHS<=0.3]` | #1808, #1809, #1810, #1812, #1813, #1815, #1818 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1826, #1940, #1942, #2071, #2103, #2113 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1829, #1915, #2039, #2052, #2069, #2127 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1946 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.5]` | #1830, #1947, #1957, #2031, #2077, #2078, #2083, #2090, #2096 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1973 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1835, #1999 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1855 `Mg <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1885, #1887, #1890, #1893, #1916, #1932, #1933, #1936, #1944, #2009 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2014 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #1860, #2016, #2070 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1869 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1924, #1934 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1899 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1958, #1966, #2118, #2136 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1918 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.5, Si<=1) [RHS<=1.5]` | #2063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1927, #1928, #1931, #1943, #2012, #2024, #2025, #2100, #2101, #2102, #2116 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.5 | #1929 `Mg <- (Al<=0.5, Ca<=1, ID<=3, Na<=0.5, Si<=1) [RHS<=1.5]` | #2064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1954 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.9, Si<=0.2) [RHS<=1.5]` | #1951, #1956, #1974, #1984, #1993, #2058 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2055 `Mg <- (Al<=0.6, Ca<=2, K<=0.1, Na<=0, Si<=0.8, Type<=2) [RHS<=1.5]` | #2056, #2108 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2148, #2177, #2178, #2252, #2261, #2279, #2284 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2167, #2168, #2188, #2244, #2280 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2222 `Mg <- (Al<=0.3, ID<=5, Na<=0.2, Si<=0.3) [RHS<=1.4]` | #2169 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2192 `Mg <- (Ca<=2, ID<=2, Na<=0.9, Si<=0.3) [RHS<=1.4]` | #2273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2216, #2274 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2407 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.3]` | #2303, #2306, #2575 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2330, #2396, #2455, #2482, #2485, #2536, #2615, #2621, #2623 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378, #2384, #2387, #2398 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2480 `Mg <- (Al<=0.5, Ca<=1, ID<=1, Na<=1.5) [RHS<=1.3]` | #2383, #2479, #2487, #2493, #2503, #2557, #2610, #2611, #2612 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2488 `Mg <- (Al<=0.3, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1.3]` | #2386, #2394, #2395, #2495 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2546 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2430 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=1.3]` | #2460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2644 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.3, Na<=0.7) [RHS<=1.2]` | #2634, #2645, #2659, #2661, #2662, #2686, #2689, #2690, #2691, #2720, #2723, #2727, #2734, #2735, #2736, #2744 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.1 | #2748 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, Na<=1.3, Si<=0.8, Type<=2) [RHS<=1.1]` | #2754, #2822, #2823, #2826, #2831, #2833, #2835 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2805, #2807, #2824, #2853, #2871 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2910, #2977, #2981, #2993, #2995, #3054, #3055, #3058, #3108, #3114 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3112 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1]` | #2996, #2997, #2998, #3001, #3004, #3005, #3009, #3010, #3061, #3070, #3071, #3072, #3073 | condizione ridondante × 13 |
| RHS=Mg, soglia 1 | #3017 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4) [RHS<=1]` | #3021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3243 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3150, #3169, #3171, #3175, #3228, #3233, #3236, #3237, #3238, #3240, #3244, #3311, #3314, #3320, #3385, #3386 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3154 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3155 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.8, Si<=0.4) [RHS<=0.9]` | #3222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3235, #3319 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3242 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3301 `Mg <- (Al<=0.1, Ca<=1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3391, #3394 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3305 `Mg <- (Al<=0.6, Ca<=1, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3459, #3460 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3497 `Mg <- (Ca<=1, ID<=1, Na<=0.7) [RHS<=0.9]` | #3324 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3507 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #3530, #3575, #3576, #3591, #3647, #3651, #3656, #3674, #3680, #3707, #3741, #3744 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 4 |
| RHS=Mg, soglia 0.8 | #3717 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #3743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3761, #3810, #3849, #3869, #3895 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3817, #3858, #3872, #3904 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3852 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3802, #3811, #3916 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #4225 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #4061 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4175 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4111, #4124, #4234 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4298 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4264, #4287, #4299 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4380 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4674, #4692, #4709, #4737, #4771, #4786, #4791, #4821 | condizione ridondante × 9 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4754, #4790, #4823, #4825 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4711 `Al <- (ID<=7, K<=1, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #4595, #4598, #4716, #4740, #4753, #4756 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4824 `Al <- (Ca<=1, ID<=14, Na<=0.7) [RHS<=1.5]` | #4596, #4675, #4783 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4621 `Al <- (ID<=7, K<=1.5, Mg<=1, Si<=1.5) [RHS<=1.5]` | #4597, #4622, #4697, #4797, #4798 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4599 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #4628, #4799 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4655 `Al <- (Ca<=3, ID<=2, Mg<=0.8) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4687, #4715, #4767, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4742 `Al <- (ID<=1, K<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4701, #4712, #4718, #4751, #4773, #4789 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4603, #4713, #4714 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4772 `Al <- (Ba<=1, Ca<=3, ID<=3) [RHS<=1.5]` | #4605, #4662, #4768, #4784 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4741 `Al <- (K<=0.4, Si<=1.5, Type<=0) [RHS<=1.5]` | #4606, #4680, #4734, #4761 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | #4610, #4641, #4676, #4678, #4694, #4699, #4727, #4759, #4774 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4611, #4619, #4632, #4633, #4635, #4670, #4671, #4704, #4725, #4776, #4779, #4794, #4800, #4808, #4809, #4815, #4828 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4623, #4682, #4683, #4720, #4726, #4730, #4814 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4615, #4667 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4688 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4627 `Al <- (Ba<=0, ID<=8, Si<=1) [RHS<=1.5]` | #4618 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4654 `Al <- (Ca<=3, ID<=6, Mg<=0.6) [RHS<=1.5]` | #4625, #4629, #4652, #4738 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4626 `Al <- (Ba<=0, Ca<=3, ID<=7, Mg<=1.5) [RHS<=1.5]` | #4695, #4752, #4755, #4816 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4707 `Al <- (Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #4631, #4702, #4703, #4705, #4812 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4796 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #4636, #4758, #4760, #4792, #4830 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4637, #4780 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4640 `Al <- (K<=0.4, Na<=1.5, Type<=0) [RHS<=1.5]` | #4677, #4719, #4729, #4732, #4736, #4747, #4748, #4807, #4813 | condizione ridondante × 9 |
| RHS=Al, soglia 1.5 | #4642 `Al <- (ID<=15, K<=0.5, Na<=1.5, Type<=0) [RHS<=1.5]` | #4661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4643, #4672, #4684, #4685, #4696, #4770 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4765 `Al <- (ID<=7, K<=1, Na<=0.7) [RHS<=1.5]` | #4648, #4650, #4659, #4686, #4724 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4717 `Al <- (Ca<=0, ID<=4) [RHS<=1.5]` | #4651, #4673, #4781, #4820 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4764 `Al <- (ID<=4, K<=1, Na<=1.5) [RHS<=1.5]` | #4657, #4690, #4721, #4785, #4788 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4658 `Al <- (Ba<=0, Ca<=5, ID<=8, Na<=0.7) [RHS<=1.5]` | #4722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4728 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4691 `Al <- (Ba<=0, ID<=8, K<=0.5, Si<=1.5) [RHS<=1.5]` | #4819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4743 `Al <- (Na<=0.2, Si<=0.1) [RHS<=1.5]` | #4700 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4710 `Al <- (ID<=7, K<=0.5, Si<=1.5) [RHS<=1.5]` | #4782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4766 `Al <- (ID<=7, K<=0.5, Na<=1.5) [RHS<=1.5]` | #4723 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4731 `Al <- (Ca<=5, Mg<=0.7, Na<=1.5, Type<=0) [RHS<=1.5]` | #4749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4735 `Al <- (Ca<=3, ID<=15, K<=1.5, Mg<=1.5, Type<=0) [RHS<=1.5]` | #4739, #4778 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4777 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1.5]` | #4817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4818 `Al <- (Ca<=1, Na<=0.4, Si<=0.1) [RHS<=1.5]` | #4795, #4810 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4910 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #4831, #4833 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4866 `Al <- (Ca<=0, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=1.4]` | #4832, #4876, #4911, #4916, #4930 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4938 `Al <- (ID<=13, Na<=0.2, Si<=1.4) [RHS<=1.4]` | #4836, #4885, #4893, #4920, #4929 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4840 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0.3, Type<=4) [RHS<=1.4]` | #4841, #4860, #4877 | sbilanciata × 3 |
| RHS=Al, soglia 1.4 | #4843 `Al <- (K<=0.1, Na<=0, Si<=1.2, Type<=4) [RHS<=1.4]` | #4947 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4845, #4847, #4859, #4905 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4856 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.8) [RHS<=1.4]` | #4846 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4854, #4882, #4912, #4942, #4943 | condizione ridondante × 6 |
| RHS=Al, soglia 1.4 | #4849 `Al <- (Ca<=3, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.4]` | #4880, #4881, #4917, #4919, #4946 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4864 `Al <- (Ca<=2, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4850, #4867, #4902, #4924, #4931 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4878, #4907, #4927 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4853, #4934, #4941 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4862 `Al <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0.1) [RHS<=1.4]` | #4925, #4932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4869 `Al <- (Na<=0, Si<=0.3) [RHS<=1.4]` | #4955 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4903, #4922 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944, #4945 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4895 `Al <- (ID<=15, K<=1.5, Na<=0) [RHS<=1.4]` | #4935, #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4936 `Al <- (Ca<=3, ID<=13, Na<=0.1) [RHS<=1.4]` | #4896, #4939 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4913, #4933 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4956, #4957, #4958, #4959, #4962, #5009, #5037, #5066, #5068, #5076, #5077, #5081 | condizione ridondante × 12 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4966, #4978, #4980, #4991, #4993, #5007, #5015, #5016, #5018, #5020, #5031, #5033, #5042, #5089 | condizione ridondante × 14 |
| RHS=Al, soglia 1.3 | #4977 `Al <- (Ca<=2, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.3]` | #4967, #4987, #4988, #4990, #5055, #5063, #5065, #5078, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #5021 `Al <- (ID<=4, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4971 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5012 `Al <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #4974, #5017, #5041, #5046, #5064, #5090 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.3 | #4975 `Al <- (Ba<=1, K<=0.9, Na<=0, Si<=1.1, Type<=4) [RHS<=1.3]` | #5088, #5092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5045 `Al <- (Ba<=1, K<=0.9, Na<=0, Type<=3) [RHS<=1.3]` | #4976, #4983 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4982 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.4) [RHS<=1.3]` | #4998, #5000, #5082 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5030, #5061 | condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #5026 `Al <- (Ca<=0, Na<=0.3, Type<=1) [RHS<=1.3]` | #4985, #4992, #5005, #5034, #5053, #5075 | condizione ridondante × 6 |
| RHS=Al, soglia 1.3 | #4986 `Al <- (Ca<=0, Mg<=1.5, Na<=0.2) [RHS<=1.3]` | #5027, #5056 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5008, #5050 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #5002, #5038, #5062, #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5024 `Al <- (Ca<=1, Na<=0.3, Type<=0) [RHS<=1.3]` | #5032 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5051, #5091 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5049 `Al <- (Ca<=1, ID<=15, Si<=0.6, Type<=1) [RHS<=1.3]` | #5057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5093 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #5117 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5131 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #5094, #5155 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5161, #5231, #5233, #5234 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5097 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5099 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5121, #5142, #5146, #5181, #5187 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5100, #5106, #5120, #5130, #5144, #5198 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5105, #5107, #5124, #5143, #5200 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5103, #5202 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5104 `Al <- (Ca<=0, Mg<=1.5, Na<=1.2, Si<=0.3) [RHS<=1.2]` | #5110, #5122, #5123, #5126, #5176, #5184, #5226, #5232 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5108 `Al <- (Ca<=1, Mg<=1.4, Na<=0.3, Si<=1.1) [RHS<=1.2]` | #5125 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5182, #5223, #5247 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5152 `Al <- (Ca<=0, ID<=15, Si<=0.6) [RHS<=1.2]` | #5111, #5178, #5242 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5205 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #5112, #5172 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5119, #5170, #5219, #5248 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5158 `Al <- (K<=0.5, Na<=0.2, Si<=0) [RHS<=1.2]` | #5116, #5135, #5159, #5173, #5221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5174 `Al <- (Na<=0.1, Si<=1.5, Type<=0) [RHS<=1.2]` | #5127, #5199, #5217 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5129, #5134, #5157, #5190, #5238, #5241 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5132 `Al <- (Ba<=1, Ca<=3, ID<=15, Na<=0) [RHS<=1.2]` | #5189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5133 `Al <- (Ba<=0, Ca<=3, ID<=15, Na<=0.2) [RHS<=1.2]` | #5191, #5239 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5153 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #5137, #5225, #5229 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5141 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5228 `Al <- (Ba<=0, Ca<=0, Na<=0.1, Si<=1.5) [RHS<=1.2]` | #5145, #5244, #5250 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5166, #5192, #5193, #5210 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5194, #5195, #5209 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5154, #5162, #5163, #5164, #5188, #5203, #5206, #5208 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5171 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.3, Type<=3) [RHS<=1.2]` | #5183 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5175, #5227 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5245 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #5246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397, #5511 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5513 `Al <- (ID<=9, Na<=0.2, Si<=1.4) [RHS<=1.1]` | #5253, #5267, #5398, #5401, #5403, #5465 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5325 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1) [RHS<=1.1]` | #5254, #5342, #5441 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5255 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5354, #5457 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5329 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=1) [RHS<=1.1]` | #5257, #5350, #5374, #5454, #5510 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5288, #5336, #5358, #5423, #5450 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5259 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #5286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5260 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #5287, #5299, #5362, #5365, #5378, #5394 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5261, #5275, #5405, #5444, #5482, #5485, #5490 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5315 `Al <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2) [RHS<=1.1]` | #5262, #5283, #5311, #5314, #5387, #5389, #5443, #5483 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5428 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #5263, #5269, #5276, #5281, #5388, #5406, #5424, #5494 | condizione ridondante × 8 |
| RHS=Al, soglia 1.1 | #5264 `Al <- (Ba<=0, Ca<=0, Na<=0.1, Type<=3) [RHS<=1.1]` | #5280, #5292, #5312, #5333, #5390 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5266 `Al <- (ID<=15, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5307, #5349 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5467, #5489 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5271 `Al <- (Ca<=0, Mg<=1.5, Na<=1.1, Si<=0.3) [RHS<=1.1]` | #5282, #5290, #5294, #5338, #5380, #5385, #5393, #5395, #5396, #5435, #5436, #5492, #5503, #5504, #5523 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 1.1 | #5384 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #5272, #5295, #5474, #5519, #5527 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5273, #5313, #5332, #5334, #5524 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5391, #5488, #5528 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5278, #5296, #5381, #5392, #5486, #5487, #5491, #5493 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5279, #5522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5293, #5346, #5379, #5422, #5461 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5347 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.1]` | #5297 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5298, #5348, #5359, #5420, #5429, #5445 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5301 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5425, #5426, #5447 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5375 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #5303, #5416, #5448, #5473, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5506 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5305 `Al <- (ID<=10, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5310 `Al <- (Ba<=0, Ca<=2, ID<=15, Na<=0.1) [RHS<=1.1]` | #5411, #5509 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5321, #5326, #5330, #5355, #5370, #5469 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5327 `Al <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #5320, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5331 `Al <- (Ca<=1, ID<=15, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5371, #5373, #5404, #5407, #5438, #5439, #5470 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5337, #5377, #5418, #5462, #5480, #5500 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5505 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5353 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5455, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5357 `Al <- (Ca<=2, K<=0.4, Na<=0, Si<=1.5, Type<=2) [RHS<=1.1]` | #5419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5363 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.5, Type<=3) [RHS<=1.1]` | #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5499 `Al <- (Mg<=0.7, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5409, #5417, #5432, #5449, #5478, #5481, #5502 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5508 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5410, #5442, #5456, #5459 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5413 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5415, #5517 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5452, #5453, #5475 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5530 `Al <- (Ba<=1, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5599, #5675, #5722, #5800, #5808, #5811, #5819, #5842, #5861 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5531 `Al <- (Ba<=1, ID<=3, Mg<=1.5, Si<=0.4) [RHS<=1]` | #5600, #5684, #5685, #5818, #5841, #5862 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5532 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5653, #5723, #5843 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5534, #5651, #5652, #5695, #5696, #5731, #5769, #5770, #5789, #5790, #5865 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5535 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5536 `Al <- (ID<=15, K<=0.5, Mg<=1.5, Na<=0.3, Type<=0) [RHS<=1]` | #5683 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5537 `Al <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5613, #5656, #5784, #5891, #5893 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5867 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.7) [RHS<=1]` | #5538, #5637, #5640, #5655, #5657, #5780, #5783, #5786 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5623 `Al <- (Ca<=0, ID<=15, Si<=0.4) [RHS<=1]` | #5539, #5596, #5607, #5611, #5624, #5638, #5820, #5846, #5847, #5883 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5751 `Al <- (ID<=15, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5594, #5619, #5665, #5673, #5674, #5680, #5681, #5682, #5690, #5691, #5760, #5761, #5797, #5798, #5801, #5825 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5620 `Al <- (Ba<=0, K<=0.4, Na<=0, Type<=2) [RHS<=1]` | #5542, #5666, #5668, #5735, #5736, #5737 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5777 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #5544, #5645, #5687, #5860 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5545 `Al <- (Ba<=1, K<=0.4, Na<=0, Si<=0.3) [RHS<=1]` | #5570, #5785 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5546, #5578, #5614, #5644, #5670, #5739, #5747, #5775, #5805, #5807, #5836, #5838, #5859, #5881 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5548, #5730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550, #5713, #5782 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5551, #5555, #5557, #5711, #5753 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5610 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #5552, #5593, #5679, #5754, #5759 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5717 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #5554, #5755, #5781, #5823, #5890 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5750, #5812 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5580, #5587, #5748, #5749, #5772 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5577 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5743 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #5561, #5590, #5741, #5746, #5774, #5831, #5833 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5771 `Al <- (Na<=0.1, Si<=0) [RHS<=1]` | #5566, #5839 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5573 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5615, #5826 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5701, #5829, #5849 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5588 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5705 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597, #5598, #5636, #5693, #5694, #5721, #5752, #5762 | condizione ridondante × 8 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5601, #5678, #5726, #5757, #5799, #5824 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5603 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.7) [RHS<=1]` | #5650, #5767, #5787, #5857 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5604, #5869, #5892 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5617, #5677, #5689, #5727, #5796 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5692, #5710 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5621 `Al <- (Ba<=0, K<=0.1, Na<=0, Type<=4) [RHS<=1]` | #5667, #5671, #5672, #5738, #5740 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5864 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5635, #5664 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5643 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5646 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #5654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5815 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #5647, #5658, #5863, #5871, #5872 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648, #5764, #5813 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5817 `Al <- (ID<=7, K<=0.7, Na<=0.3, Si<=1) [RHS<=1]` | #5649, #5720, #5791 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5659, #5768, #5788 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5874 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.4) [RHS<=1]` | #5661 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5779, #5803, #5828, #5851, #5853 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5712, #5718 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5725 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #5728, #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5765 `Al <- (Ba<=0, ID<=12, K<=0.4, Na<=0.3, Si<=1) [RHS<=1]` | #5766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #5934, #6053, #6075, #6149, #6326 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5895 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5935, #6055, #6061, #6077, #6151, #6327 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6010 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #5896, #5937, #6060, #6180, #6285, #6287, #6310, #6338, #6354 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6071 `Al <- (Ca<=1, ID<=9, K<=0.7, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6251 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6067 `Al <- (Ca<=1, ID<=11, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #5901, #6164 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6376 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6070 `Al <- (Ca<=1, ID<=15, K<=0.5, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #5903, #5916, #5988, #5989, #6096, #6231, #6300 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6026 `Al <- (Ca<=0, ID<=7, Si<=0.3) [RHS<=0.9]` | #5904, #5905, #5928, #6004, #6009, #6040, #6042, #6049, #6050, #6051, #6052, #6066, #6093, #6094, #6107, #6152, #6153, #6154, #6155, #6156, #6157, #6158, #6159, #6160, #6169, #6177, #6178, #6179, #6215, #6220, #6304, #6328, #6329, #6330, #6331, #6332, #6333, #6337 | condizione ridondante × 38 |
| RHS=Al, soglia 0.9 | #6385 `Al <- (ID<=9, Na<=0.1, Si<=1) [RHS<=0.9]` | #5906, #6126 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5907 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #6082, #6256, #6260, #6368 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #5909, #6125 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5991 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #5910, #5922, #5923, #6109, #6142, #6190, #6199, #6240, #6271, #6276, #6277, #6345, #6366, #6381 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.9 | #6131 `Al <- (ID<=10, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #5911, #6138 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6348, #6350 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6186 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #5914, #5915, #5987, #6236 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5917, #5929, #5931, #5990, #6184, #6232, #6233 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5920, #5946, #5956, #5957, #5980, #6100, #6194, #6297 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #5919 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #5951, #6114, #6292 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5921 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #6267, #6365 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6168 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #5932, #6234 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #5995, #5999, #6041, #6212, #6222, #6309, #6389 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5939, #6130, #6133, #6384 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5953 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #5981, #6039, #6359 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5954, #5994, #6038, #6102, #6263, #6296, #6322 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6265, #6341, #6383, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.9 | #5962 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #5964, #5983, #5984, #5986, #6014, #6312 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5963 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #5965, #5967, #5972, #5985, #6015, #6016, #6017, #6018, #6019, #6020, #6122, #6201, #6313, #6317, #6318 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #5966, #6349 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6000 `Al <- (Ca<=1, ID<=15, K<=0, Si<=0.3) [RHS<=0.9]` | #5978, #6045, #6223, #6294 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5997 `Al <- (ID<=10, K<=0.4, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #5998, #6187, #6225 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6266, #6269, #6342, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6274 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #6013, #6069, #6073, #6089, #6162, #6171, #6181, #6182, #6189, #6217, #6239, #6242, #6243, #6344 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6021, #6091, #6104 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023, #6105 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6150 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6048, #6112, #6166, #6244 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6054 `Al <- (ID<=7, K<=0.1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6303 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6057 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6056, #6301 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6058 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6076, #6174 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6064 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6059, #6175 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6062 `Al <- (ID<=7, K<=1.2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #6087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6063 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6083, #6084, #6172, #6173 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6065, #6134, #6143, #6250, #6259 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6068 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6074, #6165, #6258, #6367 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6072 `Al <- (Ca<=2, ID<=11, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6080, #6170, #6255, #6369, #6371 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6078 `Al <- (Ba<=0, ID<=9, Mg<=1.5, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6079 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6081, #6254 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6085 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6302 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6291 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6115 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6119, #6135, #6283 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6377 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #6124, #6284, #6286, #6388 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #6203 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6161 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #6370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6167 `Al <- (Ca<=1, ID<=12, Mg<=0.3, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #6188 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6208 `Al <- (ID<=8, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6185 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6241, #6343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6216 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #6219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6224 `Al <- (Ca<=1, ID<=8, K<=0.7, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #6311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6261 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6387 `Al <- (ID<=12, Mg<=0.3, Si<=0.1, Type<=0) [RHS<=0.9]` | #6372, #6373 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6425, #6531, #6552, #6654, #6663, #6706 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #6536 `Al <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6394, #6659 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6397 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6400, #6446, #6455, #6460, #6540, #6541, #6553, #6571, #6572, #6574, #6583, #6587, #6592, #6606, #6611, #6624, #6627, #6628, #6629, #6647, #6651, #6653, #6656, #6664 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6398 `Al <- (Ca<=0, ID<=15, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6591, #6593 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6402, #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6599 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6404, #6405, #6420, #6421, #6465, #6466, #6600 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6406, #6419, #6464, #6542, #6652, #6662 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6554 `Al <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6407, #6422, #6453, #6471, #6519, #6520, #6610, #6615 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6601 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6408, #6410, #6427, #6467, #6469, #6609, #6642 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6608 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6409, #6426, #6429, #6468, #6550, #6644 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6603 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6411, #6428, #6470 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6412 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #6447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6545, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6607 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6598 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6418, #6643 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6721 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #6424, #6544, #6728 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6457, #6493, #6497, #6498, #6515, #6518, #6667, #6695, #6697, #6702, #6714, #6719 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6473, #6477, #6502, #6503, #6504, #6585, #6617, #6672, #6678, #6693 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6479 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #6630, #6683 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6483, #6525, #6543, #6588, #6669, #6688, #6733, #6743 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6485 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6680, #6690, #6735 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6637, #6704 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6487 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6500, #6556, #6569, #6640, #6673, #6738 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6691, #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6521, #6522 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6528 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6546, #6555, #6614 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6533 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6534, #6535, #6551, #6705 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6577 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #6537, #6538, #6539, #6568, #6578, #6580, #6584, #6660, #6681 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6731 `Al <- (Ba<=1, ID<=15, Na<=0, Si<=1.1) [RHS<=0.8]` | #6549, #6657, #6737 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6582 `Al <- (ID<=9, K<=0.3, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #6576, #6679 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6579 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6605 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6586 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #6636, #6707 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6742 `Al <- (Ca<=2, ID<=15, Na<=0) [RHS<=0.8]` | #6616, #6639, #6677 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6776, #6782, #6892, #6916, #6920, #6946, #6986, #7102 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6805 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #6758, #6769, #6771, #6772, #6775, #6788, #6810, #6848, #6850, #6875, #6879, #6906, #6921, #6951, #6970, #6971, #6975, #6987, #6990, #6991, #7004, #7016, #7046, #7049, #7107 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #6759, #6760, #6767, #6773, #6811, #6812, #6815, #6922, #7042 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #7121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6843 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #6774, #6913, #6928, #6929, #6993, #7080, #7095, #7114, #7119, #7129 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #6790 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.1, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6789, #6792, #6873, #7061 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7047 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #6794, #6795, #6814, #6817, #6831, #6872, #7101 | condizione ridondante × 7 |
| RHS=Al, soglia 0.7 | #6888 `Al <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.2, Na<=0.7, Si<=0.1) [RHS<=0.7]` | #6796, #6889 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6910 `Al <- (ID<=10, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6797, #6819, #6820, #6832, #6876, #6877, #6878, #6942, #7001 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6816, #6883, #6885, #6927 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7072 `Al <- (ID<=10, K<=1.3, Na<=0, Si<=0.7) [RHS<=0.7]` | #6818, #6852, #6865, #6866, #6890, #6891, #6949, #6950, #6952, #6976, #6977, #6978, #7020, #7057 | condizione ridondante × 14 |
| RHS=Al, soglia 0.7 | #6822 `Al <- (Ba<=0, Ca<=1, ID<=15, Na<=0) [RHS<=0.7]` | #6833, #7127, #7128 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6824, #6900, #6965, #7018, #7076 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #6899, #7055, #7079, #7138 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7071, #7085, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7088, #7091, #7133 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6932, #7038, #7089, #7130 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #7090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6839 `Al <- (Ca<=0, ID<=15, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #6841, #6842, #6918, #6919, #6989, #6995, #6997, #7035 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6844 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #6944, #7026, #7082, #7086, #7132 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7073 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #6884 `Al <- (Ba<=0, Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #7100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907, #6937 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7074 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6894, #6898, #6915, #6963, #7031, #7077 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6926, #7006 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6908 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6934, #6999 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6939 `Al <- (Ba<=1, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6945 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #7099 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7037 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #6979, #7021, #7025 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6984 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #7023, #7103, #7143 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7008 `Al <- (Ba<=0, ID<=15, K<=0.4, Na<=0) [RHS<=0.7]` | #7032 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7027 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7159 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #7482, #7496, #7510, #7511, #7513, #7522 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7171 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #7176, #7208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7173, #7175, #7210, #7324 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7179 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #7249, #7253, #7256, #7383, #7388, #7554 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7354 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7185, #7187, #7356, #7452, #7479, #7481 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7490, #7495 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7194 `Al <- (Ca<=0, ID<=5, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #7196, #7197, #7200, #7238, #7268, #7428, #7429, #7433, #7450 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #7195 `Al <- (Ca<=2, ID<=15, Mg<=1.5, Na<=0, Si<=0.2) [RHS<=0.6]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7202 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #7462, #7483 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7257, #7258, #7261, #7274 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7220, #7473, #7506, #7526, #7527, #7550 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7374 `Al <- (Ba<=0, ID<=7, K<=0, Mg<=1.5, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #7235, #7375, #7401 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7237, #7377, #7381, #7406, #7539 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7382 `Al <- (Ba<=0, ID<=10, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #7239, #7371, #7402 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7372 `Al <- (Ba<=0, ID<=15, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #7240, #7243, #7404, #7410 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7308 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0, Na<=0.3) [RHS<=0.6]` | #7241, #7304, #7313, #7370, #7380, #7403, #7408, #7415, #7416, #7417, #7421, #7422, #7426, #7427, #7434, #7443, #7540, #7543 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7300 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7242, #7329, #7411, #7436, #7441 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7245 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.2, Si<=1) [RHS<=0.6]` | #7252, #7255, #7260, #7276, #7277, #7309 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.6 | #7279 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #7292, #7293, #7298, #7499 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7485 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7294, #7301, #7431, #7440 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7295, #7430 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7296 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7331 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7297 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4, Type<=0) [RHS<=0.6]` | #7303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7302 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #7330 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7307 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #7373 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7310 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #7432 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7315 `Al <- (Ba<=0, Ca<=1, ID<=6, Mg<=1.5, Na<=0) [RHS<=0.6]` | #7459, #7514 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7362, #7519 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7369 `Al <- (Ba<=0, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #7419, #7541 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7467 `Al <- (ID<=3, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7492, #7497 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7595, #7641, #7806 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7841 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7614 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #7840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7615 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #7823, #7844 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7618 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #7812, #7839 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7629 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.5]` | #7807, #7860, #7867 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7639 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.1) [RHS<=0.5]` | #7670, #7683, #7711, #7754, #7756, #7775, #7776, #7777, #7787, #7818, #7820 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7687 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #7702, #7706, #7707, #7710, #7712, #7720, #7763, #7773, #7786, #7833, #7876, #7880 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7842 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #7705, #7771 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7765 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0.1, Na<=1.4, Si<=0.3) [RHS<=0.5]` | #7779, #7783, #7887 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #7966 `Al <- (Ba<=0, ID<=9, K<=0, Mg<=0.1, Na<=0.1) [RHS<=0.4]` | #8011, #8013, #8022 | condizione ridondante × 3 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #8074 `Al <- (Ba<=0, ID<=1, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #8075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #8102 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #8132, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592, #8609 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8254, #8265, #8366, #8530, #8531, #8532, #8549, #8561, #8593, #8645, #8651, #8652, #8657 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8272 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8255, #8256, #8260, #8356, #8415, #8474, #8475, #8476, #8480, #8500, #8504, #8507, #8508, #8607 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8258, #8521, #8650 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8348 `Si <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.5]` | #8281, #8282, #8291, #8295, #8296, #8301, #8302, #8317, #8318, #8319, #8324, #8327, #8328, #8333, #8337, #8338, #8374, #8375, #8376, #8377, #8409, #8414, #8424, #8427, #8447, #8452, #8454, #8478, #8479, #8484, #8494, #8503, #8513, #8514, #8516, #8518, #8519, #8523, #8525, #8527, #8635, #8637, #8639, #8640, #8641, #8642 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8444, #8491, #8538, #8567, #8568, #8623 | condizione ridondante × 7 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8449, #8574, #8575, #8577, #8583 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8294 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.9) [RHS<=1.5]` | #8358, #8359 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8331 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8310, #8509 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8466, #8614 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8322, #8326, #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8354 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8367, #8368, #8369, #8386, #8388, #8390, #8395, #8396, #8397, #8402, #8403, #8404, #8448, #8459, #8496, #8528, #8533, #8534, #8552, #8560, #8563, #8582, #8584, #8588 | condizione ridondante × 24 |
| RHS=Si, soglia 1.5 | #8512 `Si <- (Ca<=1, K<=0.1, Mg<=0.7, Na<=0.6, Type<=1) [RHS<=1.5]` | #8357, #8417 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8425 `Si <- (Al<=0.2, K<=0.1, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8429, #8432, #8465, #8472, #8570, #8571, #8636 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8446 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.6) [RHS<=1.5]` | #8492, #8493, #8539, #8566, #8624, #8626, #8648 | condizione ridondante × 7 |
| RHS=Si, soglia 1.5 | #8485 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.1, Na<=1.2) [RHS<=1.5]` | #8522, #8535, #8536, #8542, #8585, #8587, #8625 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8660 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8661 `Si <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.3, Type<=3) [RHS<=1.4]` | #8670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664, #8764, #8841, #8851, #8872 | condizione ridondante × 6 |
| RHS=Si, soglia 1.4 | #8867 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.4]` | #8667, #8744, #8750, #8772, #8843, #8844, #8873, #8911 | condizione ridondante × 8 |
| RHS=Si, soglia 1.4 | #8668 `Si <- (Al<=0.3, Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8814, #8910, #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8741 `Si <- (Ca<=1, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #8671, #8731, #8776, #8808, #8809, #8826, #8827, #8890 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8696, #8707, #8708, #8726, #8730, #8742, #8773, #8780, #8812, #8813, #8822, #8836, #8837, #8845, #8861, #8901, #8903, #8904 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.4 | #8823 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=1.4]` | #8706 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8789 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #8729 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8743 `Si <- (Ca<=2, K<=0.1, Mg<=0.4, Na<=0.2) [RHS<=1.4]` | #8888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8782 `Si <- (Al<=0.1, K<=0.2, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8786, #8886 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8819 `Si <- (K<=0.1, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8887 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8891 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8902 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8802, #8906 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8936 `Si <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #8920, #8922, #8966, #9017, #9018, #9028, #9029, #9084, #9085, #9103, #9104, #9105, #9121, #9153, #9165, #9168, #9192, #9206, #9212, #9263, #9265, #9266 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8923, #8975, #9027, #9286 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8924 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8933 `Si <- (Ca<=1, ID<=15, Mg<=0.9, Na<=0.3) [RHS<=1.3]` | #8925, #9055, #9059, #9063, #9136, #9137, #9142, #9172, #9181, #9258 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8929, #9184 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9268 `Si <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1.3]` | #8930 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9110 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9267, #9291 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #8940, #8964, #8965, #8969, #9037, #9064, #9143, #9207 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8937 `Si <- (Ca<=2, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8939, #9020, #9113, #9115, #9116, #9170, #9202, #9208, #9316 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #8938 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9098 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #8955, #9002, #9140, #9141, #9163, #9174, #9178, #9189, #9190, #9204 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #8961, #9096, #9236, #9237, #9257 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #8967, #9032, #9194, #9196, #9199, #9225, #9227, #9271, #9308 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.3 | #9061 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #8968, #9309 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9024 `Si <- (Ca<=3, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9073, #9078, #9191, #9284 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9047 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9100 `Si <- (Ca<=1, ID<=3, K<=0.2, Na<=0.6) [RHS<=1.3]` | #9067, #9114, #9169, #9171, #9210, #9235, #9251, #9310 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9122 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9097, #9118, #9123, #9133, #9228, #9252 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9107 `Si <- (Al<=0.5, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9108, #9285 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9138 `Si <- (Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.3]` | #9182 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9437, #9643, #9730, #9770 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9329, #9335, #9361, #9428, #9458, #9541, #9548, #9599, #9629 | condizione ridondante × 9 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9465, #9470, #9499, #9699 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9334, #9340, #9438, #9441, #9468, #9514, #9576, #9613, #9696, #9737, #9747 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9337 `Si <- (Ca<=2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9403, #9512 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9338 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9339, #9401, #9404, #9410, #9417, #9418, #9425, #9442, #9449, #9505, #9508, #9513, #9516, #9526, #9528, #9530, #9557, #9577, #9578, #9579, #9580, #9583, #9584, #9590, #9591, #9614, #9616, #9617, #9630, #9631, #9635, #9636, #9640, #9658, #9659, #9704, #9708, #9755, #9763 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9495, #9677, #9679, #9692 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9358, #9664, #9685, #9686 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9359, #9624, #9626, #9706, #9753, #9757 | condizione ridondante × 6 |
| RHS=Si, soglia 1.2 | #9466 `Si <- (Al<=0.4, K<=0.3, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9382, #9471, #9479 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9726 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #9383, #9424 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9454 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9440, #9443, #9451, #9662 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9445 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9748 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9462, #9589, #9676, #9689, #9698, #9761 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9574 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9476 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9527 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9529, #9543, #9660 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9605 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9618, #9622 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9619 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #9623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785, #9788, #9875, #9877, #9879, #9884, #10030, #10032, #10035, #10037, #10041, #10084, #10085, #10086 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 7 |
| RHS=Si, soglia 1.1 | #9794 `Si <- (Ca<=1, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.1]` | #9796, #9863, #9865, #9874, #9893, #9923, #9931, #9934, #9938, #9940, #9948, #9949, #9980, #9985, #10016, #10025, #10044, #10071, #10082 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 1.1 | #9799 `Si <- (Ca<=1, ID<=15, Mg<=0.8, Na<=0.2) [RHS<=1.1]` | #9834, #9835, #9880, #9943, #9963, #9998, #10004, #10052 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9806 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9807, #9867, #9936, #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.1 | #10043 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #9886, #9929, #9987 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10013 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #10031 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10111 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #10239, #10399, #10404, #10415, #10559 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10433 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10124, #10141, #10157, #10158, #10162, #10170, #10178, #10248, #10379, #10383, #10389, #10437, #10439 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10126 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.1) [RHS<=1]` | #10173, #10510, #10531 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10129 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #10139, #10163, #10164, #10165, #10171, #10202, #10204, #10207, #10211, #10280, #10320, #10353, #10354, #10361, #10376, #10377, #10516, #10524, #10532 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 1 | #10176 `Si <- (ID<=3, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10325, #10334, #10462, #10484 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10359 `Si <- (Ba<=0, Ca<=1, ID<=15, Mg<=0.2, Na<=0.3) [RHS<=1]` | #10513, #10515, #10527 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10605, #10816 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10647, #10658 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10671 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10673, #10710, #10716, #10717, #10735, #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11064, #11116, #11181 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10918 `Si <- (ID<=15, K<=0, Mg<=0.2, Na<=0.1) [RHS<=0.8]` | #11221 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10959 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #11057 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11115, #11117, #11124, #11127, #11131, #11169 | condizione ridondante × 6 |
| RHS=K, soglia 1.5 | #11605 `K <- (Al<=0.8, ID<=4, Na<=0.4) [RHS<=1.5]` | #11607, #11623, #11628, #11638, #11639, #11640, #11649, #11658 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.5 | #11608 `K <- (Al<=1.1, Ca<=3, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=1.5]` | #11679, #11683 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.5 | #11609 `K <- (Al<=1.1, Ca<=3, Mg<=1.3, Na<=0.6, Type<=3) [RHS<=1.5]` | #11677, #11678 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.5 | #11613 `K <- (Ca<=3, ID<=2, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #11633, #11684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.5 | #11661 `K <- (Al<=0.3, Ca<=2, Na<=0.6, Type<=3) [RHS<=1.5]` | #11615 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11618 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620, #11621, #11647, #11655, #11657, #11663 | condizione ridondante × 7 |
| RHS=K, soglia 1.5 | #11667 `K <- (Al<=0.4, Ca<=7, Na<=0.1) [RHS<=1.5]` | #11625, #11664, #11665 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11629 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11635 `K <- (Al<=0.8, ID<=4, Na<=1.5, Type<=0) [RHS<=1.5]` | #11630 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11646 `K <- (Al<=0.5, ID<=4, Mg<=1.5) [RHS<=1.5]` | #11631, #11632 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11634 `K <- (Al<=0.5, ID<=4, Type<=0) [RHS<=1.5]` | #11644 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11636, #11637, #11641, #11673 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11650 `K <- (Al<=1.5, Ca<=2, ID<=10, Na<=0.6) [RHS<=1.5]` | #11652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11651 `K <- (Al<=1.4, Ca<=2, ID<=15, Na<=0.4) [RHS<=1.5]` | #11660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11687 `K <- (Ca<=2, ID<=15, Na<=0.2) [RHS<=1.5]` | #11688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11691, #11693, #11696, #11724, #11734, #11735, #11737, #11777, #11779, #11801, #11805, #11807, #11808, #11847, #11848, #11849, #11852, #11868, #11906, #11929, #11998, #12174 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11694, #11695, #11712, #11717, #11720, #11744, #11764, #11778, #11781, #11787, #11789, #11790, #11794, #11806, #11841, #11851, #11884, #11900, #11903, #11905, #11930, #11931, #11961, #11963, #11972, #11981, #11991, #11993, #12037, #12152, #12153, #12170, #12171, #12184, #12187 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11715 `K <- (Ca<=2, ID<=15, Mg<=1.4, Na<=1.5) [RHS<=1.4]` | #11697, #11698, #11786, #11830, #11954, #11960, #11970, #12010, #12044, #12046, #12050, #12057, #12116, #12172 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 1.4 | #11969 `K <- (Ca<=2, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=1.4]` | #11699, #11829, #12009, #12047, #12055 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11700 `K <- (Al<=0.5, Ca<=3, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=1.4]` | #11704, #12169 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11946 `K <- (Al<=0.6, Ca<=1, Na<=0.8, Type<=3) [RHS<=1.4]` | #11702, #12048, #12049 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11922 `K <- (Al<=0.4, Mg<=0.7, Na<=0.3) [RHS<=1.4]` | #11703, #11760, #11785, #11792, #11793, #11831, #11832, #11835, #11928, #11949, #11966, #12059, #12065, #12068, #12093, #12103, #12106, #12112, #12113, #12114, #12117, #12119, #12120, #12154, #12161, #12164 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11706 `K <- (Al<=0.4, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11708, #11866 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11714, #11754, #11761, #11853, #11971, #11973, #12074 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11721 `K <- (Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1.4]` | #11919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11722, #11731, #11751, #11753, #11881, #12076, #12084, #12085, #12086, #12127 | condizione ridondante × 10 |
| RHS=K, soglia 1.4 | #11967 `K <- (Ca<=4, Fe<=0, ID<=4, Na<=1.5, Si<=1.5) [RHS<=1.4]` | #11723 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12134 `K <- (Ba<=1, Ca<=2, Si<=1.4, Type<=0) [RHS<=1.4]` | #11725, #11888, #11889, #11936, #11937, #11986, #12016, #12017, #12018 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11728, #11999 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12011 `K <- (Ca<=2, Na<=0.4, Type<=0) [RHS<=1.4]` | #11730, #11942 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11732 `K <- (Ba<=1, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #12090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11733 `K <- (Ba<=1, Ca<=2, Mg<=1.4, Na<=0.7) [RHS<=1.4]` | #12089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11739 `K <- (Ca<=2, Mg<=1.5, Na<=0.8, Si<=1.5) [RHS<=1.4]` | #11742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #11746, #11747, #11769, #11770, #12150 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11749 `K <- (Ca<=2, Mg<=1.5, Na<=1.5, Si<=0.8) [RHS<=1.4]` | #11895, #12054 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11750 `K <- (Ca<=2, Mg<=0.4, Na<=1.5, Si<=1.2) [RHS<=1.4]` | #11891, #12052 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11896 `K <- (Al<=0.5, Ca<=2, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #11752, #12045 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12137 `K <- (Ca<=2, Na<=1.5, Si<=0.4) [RHS<=1.4]` | #11757, #12136 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11758 `K <- (Al<=1.5, Ca<=2, Si<=0.1) [RHS<=1.4]` | #12088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #12021 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11763 `K <- (Al<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #11767, #12081, #12159, #12160 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12024 `K <- (Ca<=3, Na<=0.1, Si<=1, Type<=3) [RHS<=1.4]` | #11771 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11878 `K <- (Ca<=2, ID<=15, Na<=0.9, Type<=0) [RHS<=1.4]` | #11773, #11885, #12008, #12023 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12028 `K <- (Ca<=2, Na<=0.9, Si<=1.1, Type<=2) [RHS<=1.4]` | #11774 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11859 `K <- (Ca<=2, ID<=15, Si<=0.4) [RHS<=1.4]` | #11775 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #12034 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11791 `K <- (Al<=0.9, ID<=15, Mg<=0.7, Na<=1.1) [RHS<=1.4]` | #12063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11795, #11796, #11798, #11799, #11870, #11871, #11872, #11874, #11876, #11880, #11890, #11980, #11990, #11992, #12083 | condizione ridondante × 15 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797, #11854, #11974, #11976, #12073, #12075, #12129, #12130 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11800 `K <- (Al<=0.7, ID<=3, Type<=0) [RHS<=1.4]` | #11809, #11810, #11867, #11869, #11882, #12000, #12123 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11804, #11842 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11812 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11815, #11816, #11824, #11887, #12071, #12072 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11819 `K <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=1.3) [RHS<=1.4]` | #11821, #11886 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11822 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=1.3) [RHS<=1.4]` | #11947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12173 `K <- (Al<=0.1, Si<=0.1) [RHS<=1.4]` | #11825, #11944, #11951 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12141 `K <- (Ca<=2, Na<=0.7, Si<=1) [RHS<=1.4]` | #11826 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11840 `K <- (Ca<=2, ID<=11, Na<=0.9, Si<=1.5) [RHS<=1.4]` | #11827, #11828, #11843, #11845, #11846, #12033 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12060 `K <- (Al<=0.4, Mg<=0.7, Na<=0.9, Type<=4) [RHS<=1.4]` | #11833 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11834 `K <- (Al<=1.5, Mg<=0.7, Na<=1.5, Si<=1.2, Type<=3) [RHS<=1.4]` | #12053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11862 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #12036 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11860 `K <- (Ca<=4, ID<=4, Si<=1.4) [RHS<=1.4]` | #12183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11861 `K <- (Ca<=5, ID<=2, Si<=1.4) [RHS<=1.4]` | #11983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11879 `K <- (Ca<=2, ID<=7, Na<=1.5, Type<=0) [RHS<=1.4]` | #11978 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11907 `K <- (Al<=0.6, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.4]` | #11997 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12181 `K <- (Ca<=2, ID<=5, Na<=0.6) [RHS<=1.4]` | #11908 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12002 `K <- (Al<=0.5, Ca<=2, ID<=4) [RHS<=1.4]` | #11911, #11938, #12124 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11915 `K <- (Na<=0.1, Si<=1.5, Type<=0) [RHS<=1.4]` | #11932, #11979, #12001, #12030, #12032, #12175, #12185 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.4 | #11989 `K <- (ID<=4, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #12126, #12132 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #12125 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12006 `K <- (Al<=1.4, Ba<=1, Ca<=2, ID<=12, Si<=1.4) [RHS<=1.4]` | #12007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #12064, #12067, #12069, #12099, #12105, #12144, #12156, #12163, #12165 | condizione ridondante × 9 |
| RHS=K, soglia 1.4 | #12135 `K <- (Ba<=1, Ca<=3, Si<=0.1, Type<=3) [RHS<=1.4]` | #12019, #12022 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12026 `K <- (Ca<=2, Na<=1.5, Si<=0.5, Type<=1) [RHS<=1.4]` | #12043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12115 `K <- (Mg<=0.7, Na<=1.5, Si<=1.2, Type<=2) [RHS<=1.4]` | #12051 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12058 `K <- (Al<=0.5, Mg<=1.3, Na<=0.2, Type<=5) [RHS<=1.4]` | #12143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12077 `K <- (Al<=0.5, Mg<=0.7, Si<=1.3, Type<=4) [RHS<=1.4]` | #12078, #12079, #12080 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12087 `K <- (Ca<=3, ID<=15, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #12118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12191 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12219 `K <- (Ba<=0, ID<=4, Si<=1.4) [RHS<=1.2]` | #12207, #12238 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12227, #12237, #12277 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12234, #12265 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12231 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12243, #12264, #12270 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12329 `K <- (Al<=0.5, Ba<=0, Ca<=2, Na<=1.5, Si<=1.3) [RHS<=1.1]` | #12281 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12428 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=0.6) [RHS<=1.1]` | #12282 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12421 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12286 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #12314, #12316, #12318 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12287 `K <- (Al<=1.5, Ba<=0, Si<=0.1) [RHS<=1.1]` | #12435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12289, #12437 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12418 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12298 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=5) [RHS<=1.1]` | #12339, #12411 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12300 `K <- (Ba<=0, Mg<=1.3, Na<=1.5, Si<=1.2, Type<=2) [RHS<=1.1]` | #12301, #12374, #12393, #12410 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12303 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1.2, Type<=5) [RHS<=1.1]` | #12338, #12391, #12392, #12394, #12397, #12398, #12414, #12416 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12308, #12351, #12383 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12311 `K <- (Al<=0.5, Ba<=0, Ca<=2, Mg<=1.5, Si<=1.5) [RHS<=1.1]` | #12312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12328, #12426 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12331, #12334, #12335 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12431 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.1]` | #12332 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12434 `K <- (Ba<=2, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.1]` | #12333, #12432 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12433 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.1]` | #12336 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12337 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.9, Type<=4) [RHS<=1.1]` | #12367, #12370, #12376, #12377, #12415, #12417 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12355 `K <- (Ba<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1.1]` | #12362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12359 `K <- (Ba<=0, Ca<=8, Mg<=1.3, Na<=1.5, Si<=0.4) [RHS<=1.1]` | #12360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12369 `K <- (Al<=1.5, Ba<=0, Mg<=1.3, Na<=1.5, Si<=1) [RHS<=1.1]` | #12361, #12395 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12365 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=1) [RHS<=1.1]` | #12364, #12384 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12389 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=5) [RHS<=1.1]` | #12390, #12399, #12412, #12413 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 1.1 | #12423 `K <- (Al<=1, Ba<=0, Na<=1, Si<=0.2) [RHS<=1.1]` | #12429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12462 `K <- (Ba<=0, ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1]` | #12456, #12463, #12478, #12479, #12480, #12522, #12620, #12689, #12698, #12699 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #12466 `K <- (Ca<=1, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=1]` | #12457, #12469, #12485, #12614, #12615, #12701 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12458 `K <- (Al<=1.5, Ba<=0, Ca<=2, Na<=1.5, Si<=0.7, Type<=3) [RHS<=1]` | #12461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12459 `K <- (Al<=0.5, Ba<=0, Ca<=2, Na<=1.5, Si<=1.3, Type<=3) [RHS<=1]` | #12460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12464 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Type<=0) [RHS<=1]` | #12467, #12506, #12521, #12533, #12534, #12586, #12622, #12715 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12507 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12474 `K <- (Ba<=1, Ca<=1, Na<=1.3, Type<=1) [RHS<=1]` | #12470 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12475, #12476, #12505, #12554, #12561, #12664, #12665, #12673, #12675, #12700, #12702, #12707, #12713, #12722 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12484 `K <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=1.2) [RHS<=1]` | #12553 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12487 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #12668, #12691 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12488 `K <- (Al<=1.5, Ca<=2, Si<=0) [RHS<=1]` | #12718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12493 `K <- (Ba<=0, Mg<=0.5, Na<=1.5, Si<=1.4, Type<=1) [RHS<=1]` | #12501, #12605, #12633 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12494 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.6, Type<=2) [RHS<=1]` | #12545, #12589, #12597, #12599, #12604, #12609, #12639, #12651, #12653, #12654, #12684 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12497, #12543, #12656, #12687, #12688 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1 | #12704 `K <- (Ca<=1, Si<=0.5, Type<=1) [RHS<=1]` | #12508, #12535 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12509 `K <- (Ba<=0, Ca<=2, Na<=0.3, Si<=0.7, Type<=3) [RHS<=1]` | #12510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12721 `K <- (Ba<=1, ID<=3, Na<=0.1, Si<=1.5) [RHS<=1]` | #12512, #12541 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12523 `K <- (Ba<=1, Ca<=1, ID<=15, Na<=1.3) [RHS<=1]` | #12513 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12514 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #12559, #12560 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12515 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=3) [RHS<=1]` | #12617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12516 `K <- (Ba<=1, Ca<=1, Na<=1.5, Si<=1.2, Type<=2) [RHS<=1]` | #12643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12518 `K <- (Ba<=1, Ca<=1, ID<=15, Si<=1.4) [RHS<=1]` | #12519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12520 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.5) [RHS<=1]` | #12679 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12524 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #12644 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12584 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1]` | #12525 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12526, #12624, #12625 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12529 `K <- (Al<=0.5, Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #12552 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12531 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=12, Na<=0.5, Si<=1.4) [RHS<=1]` | #12532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12671 `K <- (Ca<=1, Na<=0.9, Si<=1, Type<=4) [RHS<=1]` | #12537, #12538, #12555 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12696 `K <- (Ba<=1, Ca<=1, Na<=1.5, Si<=1) [RHS<=1]` | #12539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12546 `K <- (Al<=0.9, Ba<=0, Mg<=1.3, Na<=1.1, Type<=1) [RHS<=1]` | #12608, #12652 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12618 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12562, #12577, #12578, #12666, #12667, #12681 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12563, #12616, #12637 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12628 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12572 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #12712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12573 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #12703 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12587 `K <- (Al<=1.3, Ba<=0, Mg<=0.6, Na<=1.5, Si<=1) [RHS<=1]` | #12600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12588 `K <- (Al<=1.4, Ba<=0, Mg<=0.5, Na<=1.5, Si<=1) [RHS<=1]` | #12598, #12635 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12593 `K <- (Al<=1.5, Ba<=0, Mg<=0.3, Na<=1.5, Si<=1.2) [RHS<=1]` | #12596, #12606, #12607 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12619 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=1.2, Type<=3) [RHS<=1]` | #12623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12646 `K <- (Al<=1.5, Ba<=0, Ca<=2, ID<=15, Si<=1.1) [RHS<=1]` | #12640, #12650 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12677 `K <- (Ba<=0, Ca<=2, ID<=11, Na<=1.1, Si<=1.5) [RHS<=1]` | #12642, #12680 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12647, #12648, #12649, #12706 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12663 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12754 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12999 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=1.2) [RHS<=0.9]` | #12727, #12743, #12797, #12827, #12830, #12831, #12832, #13001 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12908 `K <- (Ca<=1, Mg<=1.2, Na<=0.7) [RHS<=0.9]` | #12728, #12749, #12755, #12783, #12784, #12904 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #12729 `K <- (Al<=0.5, Ba<=0, Ca<=2, Na<=1, Si<=1.5, Type<=3) [RHS<=0.9]` | #12731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12814 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #12734, #12806 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12736, #12919 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12738 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.9]` | #12741, #12769, #13009 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12739 `K <- (Ca<=1, ID<=15, Mg<=1.5, Na<=1) [RHS<=0.9]` | #12748, #12750, #12787, #12794, #12844, #12854, #12885, #12903, #12905, #12912, #12948, #12952, #12990, #13008 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #12742 `K <- (Al<=1.5, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #13006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12752, #12753, #12790, #12837, #12853, #12884, #12910, #12945, #12950, #12957, #13021 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12757 `K <- (Ca<=1, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12808, #12839, #12840 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12759 `K <- (Ca<=1, Mg<=1.5, Na<=0.8, Si<=1.5) [RHS<=0.9]` | #13015 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12855 `K <- (Al<=1.2, Ca<=1, ID<=15, Si<=0.4) [RHS<=0.9]` | #12760, #12762, #12826, #12859, #12882, #12955 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12764 `K <- (Ba<=0, Mg<=0.2, Na<=1.5, Si<=1, Type<=2) [RHS<=0.9]` | #12766, #12816, #12869, #12871, #12889, #12931 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12860 `K <- (Ba<=0, Mg<=0.5, Na<=1.5, Si<=0.2) [RHS<=0.9]` | #12767, #12867, #12868, #12873, #12892, #12893 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #12772 `K <- (Ba<=1, Ca<=1, Na<=1.5, Si<=0.9, Type<=2) [RHS<=0.9]` | #12963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12775 `K <- (Ba<=0, Ca<=2, Na<=1, Si<=1.5, Type<=0) [RHS<=0.9]` | #12846, #12847 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12776 `K <- (Ba<=1, Ca<=1, ID<=14, Si<=0.9) [RHS<=0.9]` | #12998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12961 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #12778, #12849, #12982 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12878 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12780 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12927 `K <- (Al<=0.7, Ba<=0, Ca<=2, ID<=15, Si<=0.9) [RHS<=0.9]` | #12791, #12928, #12930 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12924 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=15, Na<=0.8) [RHS<=0.9]` | #12792, #12964, #12965, #12969 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12793 `K <- (Ca<=1, ID<=15, Na<=1.5, Si<=0.4) [RHS<=0.9]` | #12841, #12944 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12795 `K <- (Ca<=1, ID<=13, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12799 `K <- (Al<=0.4, Ba<=1, Ca<=1, Na<=1.5, Si<=1) [RHS<=0.9]` | #12811, #12829, #13017 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12800 `K <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1.1, Si<=1.3) [RHS<=0.9]` | #12820, #12821, #12822, #12865, #12898, #12901, #12935, #12975, #12976 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #12946 `K <- (Ca<=1, Na<=0.8, Si<=1, Type<=4) [RHS<=0.9]` | #12801, #12813, #12834, #12835, #12843, #12845, #12993 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12951 `K <- (Ca<=1, Na<=1.5, Si<=0.4, Type<=4) [RHS<=0.9]` | #12803, #12992, #12997 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12807 `K <- (Al<=0.8, Ba<=2, Ca<=1, Na<=1.2, Si<=0.5) [RHS<=0.9]` | #12838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12995 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12810 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12812, #12842, #12994 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12984 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12824 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #13007 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12947 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #12836, #12996 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12956 `K <- (Al<=0.3, Ca<=1, Si<=1, Type<=4) [RHS<=0.9]` | #12848, #12981 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12876 `K <- (Al<=1.2, Ba<=0, Mg<=1.5, Na<=0.1, Si<=1) [RHS<=0.9]` | #12896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12887 `K <- (Ca<=1, ID<=15, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12888 `K <- (Ca<=1, ID<=15, Mg<=1.5, Na<=1.2, Si<=0.9) [RHS<=0.9]` | #12968, #12991 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #13002 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12909 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #13010 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12917 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=0.9, Type<=3) [RHS<=0.9]` | #12918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12922 `K <- (Al<=0.5, Ba<=0, Ca<=2, ID<=15, Na<=1) [RHS<=0.9]` | #12923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12925 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=14, Si<=1) [RHS<=0.9]` | #12926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12941, #12942 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12959 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #12958, #12980 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12962 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #12977, #12983 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13022 `K <- (Al<=0.8, ID<=3, Na<=0.2) [RHS<=0.8]` | #13023, #13072, #13092, #13094, #13162, #13238, #13407, #13573, #13581 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13087 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13047, #13048 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13050 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13027 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.3) [RHS<=0.8]` | #13051, #13115, #13116, #13230, #13253, #13259, #13271, #13298, #13355, #13356, #13496 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13029, #13030, #13053, #13054, #13064, #13065, #13066, #13085, #13105, #13107, #13135, #13137, #13151, #13152, #13153, #13154, #13156, #13194, #13331, #13493, #13524, #13525, #13554, #13557, #13559 | a parità di distanza, si tiene la prima nell'ordine del file × 13; condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #13031 `K <- (Ba<=0, ID<=15, Mg<=1.5, Si<=0.2) [RHS<=0.8]` | #13052, #13086, #13333 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13212, #13307, #13317, #13371 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13070 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.8]` | #13037, #13038, #13039, #13042 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13469 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.3, Type<=3) [RHS<=0.8]` | #13043 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13435 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=15, Na<=0.5) [RHS<=0.8]` | #13044, #13179, #13180, #13439, #13487, #13491 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13187 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=0.8) [RHS<=0.8]` | #13045, #13075, #13186, #13190, #13192 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13149 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13046, #13150 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13332 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13049, #13329, #13417 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13055, #13056, #13068, #13114, #13120, #13121, #13126, #13132, #13193, #13204, #13220, #13232, #13254, #13255, #13256, #13257, #13296, #13303, #13306, #13308, #13310, #13335, #13337, #13341, #13342, #13347, #13348, #13357, #13361, #13384, #13414, #13416, #13421, #13423, #13424, #13460, #13461, #13494, #13501, #13555, #13556, #13558, #13560, #13575 | condizione ridondante × 44 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13062, #13063, #13077, #13080, #13175, #13182, #13269, #13280, #13391, #13398, #13511, #13515, #13572 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13418, #13478 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13505 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.3) [RHS<=0.8]` | #13071, #13078, #13184 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13158 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.2) [RHS<=0.8]` | #13073 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13074, #13140, #13141, #13245 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13466 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #13082, #13226, #13270, #13397, #13429, #13578, #13579 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13093 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.5) [RHS<=0.8]` | #13574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13099 `K <- (Al<=1.2, Ca<=1, Mg<=0.5, Si<=0.9, Type<=1) [RHS<=0.8]` | #13101, #13102, #13227, #13229 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #13106 `K <- (Ba<=0, Ca<=2, ID<=7, Mg<=1.5) [RHS<=0.8]` | #13155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169, #13233, #13235, #13292, #13476, #13507 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13412 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13112 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #13340, #13425 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13471 `K <- (Ca<=1, Na<=0.5, Si<=1.5, Type<=4) [RHS<=0.8]` | #13139, #13517 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13239 `K <- (Ba<=0, Na<=0.7, Si<=0.1, Type<=3) [RHS<=0.8]` | #13142, #13402, #13411 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13145 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #13148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13146 `K <- (Ba<=0, Ca<=2, ID<=7, Si<=1.5) [RHS<=0.8]` | #13545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13157 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=1) [RHS<=0.8]` | #13433, #13434, #13437 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13160 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=1.4) [RHS<=0.8]` | #13436, #13450, #13483, #13544 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13161, #13548 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13583 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #13163 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13164 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #13438 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13168 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13236 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13172, #13387, #13536 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13440 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=11, Na<=0.8) [RHS<=0.8]` | #13177, #13178, #13484, #13485, #13490, #13492 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13481 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #13188 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13199 `K <- (Ca<=1, ID<=15, Si<=0.3) [RHS<=0.8]` | #13196, #13415 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13200 `K <- (Ca<=1, ID<=7, Si<=1.4) [RHS<=0.8]` | #13455, #13582 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13202 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=0.5, Type<=3) [RHS<=0.8]` | #13214, #13301, #13324, #13373 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #13244 `K <- (Ba<=0, Ca<=2, ID<=13, Na<=1, Type<=0) [RHS<=0.8]` | #13246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13247 `K <- (Ba<=0, Ca<=2, ID<=7, Type<=0) [RHS<=0.8]` | #13289, #13290 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13285 `K <- (Al<=1.1, Ca<=1, ID<=7, Si<=1.5) [RHS<=0.8]` | #13546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13286 `K <- (Al<=0.4, Ca<=1, ID<=13, Si<=1.1) [RHS<=0.8]` | #13550, #13552 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13345 `K <- (Ca<=1, ID<=15, Mg<=0.5, Na<=1.5, Si<=0.9) [RHS<=0.8]` | #13512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13400 `K <- (Al<=1.1, Ba<=0, Na<=0.1, Si<=1.5, Type<=3) [RHS<=0.8]` | #13409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13401 `K <- (Al<=1.2, Ba<=0, Na<=0.1, Si<=0.8, Type<=3) [RHS<=0.8]` | #13406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13542 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #13430 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13431 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Na<=1.1) [RHS<=0.8]` | #13449, #13468 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13452 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=13, Si<=0.9) [RHS<=0.8]` | #13453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13470, #13518 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13488 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1.4, Si<=0.8) [RHS<=0.8]` | #13489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13533 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #13534, #13565 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13538 `K <- (Ba<=2, Ca<=1, Si<=0.3) [RHS<=0.8]` | #13539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13585 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #13586, #13685, #14198 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13587 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13588, #13684, #14089 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13620 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.4) [RHS<=0.7]` | #13589, #13621, #13622, #13623, #13625, #13627, #13629, #13631, #13632, #13634, #13647, #13654, #13671, #13672, #13674, #13675, #13676, #13678, #13680, #13738, #13739, #13740, #13744, #13748, #13816, #13945, #13949, #13950, #13951, #13953, #13969, #13973, #13974, #13975, #13976, #13977, #13979, #13980, #14003, #14004, #14005, #14025, #14027, #14045, #14075, #14090, #14123, #14230, #14239, #14242, #14244, #14247, #14298, #14299 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=K, soglia 0.7 | #13745 `K <- (Ca<=1, ID<=15, Si<=0.1) [RHS<=0.7]` | #13593, #13624, #13737, #13835, #13839, #13886, #13960, #14243 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14254 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Na<=0.6) [RHS<=0.7]` | #13611, #13613, #13615, #14080, #14261 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13667 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.1, Type<=3) [RHS<=0.7]` | #13612 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13965 `K <- (Al<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13614, #13726, #13927, #13999, #14073, #14288 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13626, #13825, #13830, #13958, #14113, #14118 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13837 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13630 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13742, #13781, #13923, #14221, #14258 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13648, #13670, #13723, #13754, #13785, #13787, #13815, #13817, #13854, #13855, #13904, #13971, #13982, #13983, #14074, #14085, #14087, #14088, #14121, #14122, #14125, #14156, #14161, #14162, #14163, #14170, #14171, #14175, #14180, #14182, #14184, #14186, #14211, #14214, #14229, #14231, #14234, #14237, #14238, #14241, #14246, #14249, #14257, #14268 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13656 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #13650, #13651, #14050, #14255 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14117 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13658, #13766 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #14232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13838 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=0.7]` | #13665 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13681 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=1.4) [RHS<=0.7]` | #13682, #13968, #14086, #14119, #14279, #14281 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687, #13747, #13782, #14098, #14151 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13703, #13722, #13890, #13891, #13892 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13719, #13797, #13801, #13802, #13984, #13986 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14289 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.4) [RHS<=0.7]` | #13725 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13939 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=1.5) [RHS<=0.7]` | #13727, #13731, #13770, #13772, #14059, #14112 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13919 `K <- (Al<=0.1, Ba<=0, Na<=1.2, Si<=0.2) [RHS<=0.7]` | #13736, #14072 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13755 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.5, Type<=0) [RHS<=0.7]` | #14110, #14126 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14108 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #13768 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14023 `K <- (Ca<=1, Mg<=1.5, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13769, #13910, #14060, #14069, #14070, #14166, #14169 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13870 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #13779, #13907, #14155 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13841 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13909, #14160, #14164, #14165, #14177 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13858 `K <- (Al<=0.4, Ba<=0, Na<=0.8, Si<=0.2, Type<=3) [RHS<=0.7]` | #13862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13989 `K <- (Al<=0.6, Ba<=0, Si<=0.1, Type<=2) [RHS<=0.7]` | #13859 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13866 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #13884, #13913, #13934, #13935, #13938, #13988, #14278, #14290, #14291 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13877 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #13878, #13928, #14011 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13879 `K <- (Al<=0.5, Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #14286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13887 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13995, #14081, #14082, #14084, #14148, #14197, #14200, #14201, #14260, #14263, #14264, #14272 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13889 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #14079 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13900 `K <- (Ba<=0, Ca<=2, ID<=5, Si<=0.9, Type<=0) [RHS<=0.7]` | #13901, #14007 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13902 `K <- (Ba<=0, Ca<=2, ID<=4, Si<=1.4, Type<=0) [RHS<=0.7]` | #13903, #14124, #14153 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #14158 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=1.5, Si<=0.3) [RHS<=0.7]` | #13905, #13908 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13932 `K <- (Ba<=2, Ca<=1, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13906, #14015, #14019, #14275 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13931 `K <- (Al<=0.4, Ba<=0, Ca<=2, Fe<=0, Si<=0.3) [RHS<=0.7]` | #14265 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13933 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13937 `K <- (Ba<=2, Ca<=1, Si<=0.1) [RHS<=0.7]` | #13943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13967 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14114 `K <- (Al<=0.3, Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #14115, #14236 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14266 `K <- (Al<=0.7, Ba<=0, Ca<=2, Fe<=0, Si<=0.3, Type<=3) [RHS<=0.7]` | #14144 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14259 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=6, Si<=1.5) [RHS<=0.7]` | #14199 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14339 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14342, #14630, #14701, #14702, #14730, #14787, #15065, #15076 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14729, #15202 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14379 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14385, #14389, #14392, #14393, #14394, #14396, #14397, #14398, #14399, #14400, #14419, #14437, #14463, #14521, #14582, #14585, #14586, #14587, #14589, #14703, #15086, #15090, #15224 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #14380, #14382, #14384, #14386, #14388, #14390, #14395, #14401, #14402, #14403, #14411, #14412, #14416, #14441, #14447, #14460, #14464, #14523, #14534, #14581, #14636, #14637, #14712, #14717, #14737, #14738, #14814, #14821, #14823, #14825, #14826, #14835, #14888, #14889, #14927, #14928, #14929, #14934, #14935, #14939, #14972, #14974, #15011, #15040, #15081, #15082, #15083, #15084, #15087, #15088, #15098, #15106, #15107, #15180, #15181, #15182, #15184, #15187, #15190, #15252, #15287, #15386 | condizione ridondante × 59; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14383 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #14930, #15085, #15250, #15298 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14391 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14530 `K <- (Ba<=0, ID<=11, Si<=0) [RHS<=0.6]` | #14440, #14567, #14568, #14572, #14573, #14709, #14793, #14795, #14852, #15063, #15064, #15066, #15068, #15069, #15070, #15080, #15140, #15142, #15144, #15150, #15151, #15153, #15289, #15362 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14468 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #14446, #14469, #14591, #14602, #15126, #15160, #15161, #15167, #15365, #15378, #15385 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14457, #14697 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14467 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #14473, #14477, #14479, #14590, #14593, #14595, #14601, #14682, #14704, #14872, #15121, #15368, #15372 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14508, #14768, #14923 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14564 `K <- (Ba<=0, Ca<=4, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #14785, #15061, #15071 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14569, #14778 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15267 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #14609 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15333 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #14625, #14691, #15164, #15199, #15200 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14626 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #15155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #15204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14651, #14652, #14681, #14789, #15062, #15172, #15173, #15364 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14705 `K <- (Ba<=0, Fe<=0, ID<=4, Na<=0.2, Si<=1.5) [RHS<=0.6]` | #14689, #14706, #15120 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14731 `K <- (Al<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #14698, #14784 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14700 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14707 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14812 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14788 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14786 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15008 `K <- (Al<=1.1, Ba<=0, ID<=4, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #15105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15116 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=5, Na<=0.6) [RHS<=0.6]` | #15119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15453 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #15457, #15537, #15621, #15647, #15648 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 11 | #16481 `Ca <- (RI<=1.5) [RHS<=11]` | #16479, #16482, #16483, #16484 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16486, #16488, #16489 | sbilanciata × 3 |
| RHS=Ca, soglia 9 | #16491 `Ca <- (Al<=0.6) [RHS<=9]` | #16501 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16502, #16505 | condizione ridondante × 2 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16494, #16503, #16507 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #16497 `Ca <- (Mg<=1.5, Si<=1.5) [RHS<=9]` | #16496, #16499 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #16504 `Ca <- (Al<=1, Si<=1.5) [RHS<=9]` | #16506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16510, #16520, #16525, #16533 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16535 `Ca <- (K<=1.3, Si<=1) [RHS<=8]` | #16512, #16513, #16514, #16515, #16528, #16536 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16519 `Ca <- (Al<=1.5, Si<=1.5, Type<=4) [RHS<=8]` | #16524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16521, #16527, #16530, #16531 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16537 `Ca <- (Al<=0.6, Mg<=1.5) [RHS<=8]` | #16538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16539 `Ca <- (Al<=0.4, ID<=15, Na<=0.7) [RHS<=7]` | #16560 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16546, #16580, #16581, #16585, #16610, #16627 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 7 | #16542 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.5) [RHS<=7]` | #16561, #16602, #16611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16544, #16548, #16584, #16586, #16608, #16614, #16628 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #16551 `Ca <- (Ba<=0, K<=1, Si<=1.1) [RHS<=7]` | #16549, #16554, #16557 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16552 `Ca <- (Ba<=0, K<=1.5, Si<=0.7) [RHS<=7]` | #16556, #16572, #16578 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16558 `Ca <- (Al<=0.5, ID<=15, K<=0.5, Na<=0.7) [RHS<=7]` | #16559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16563 `Ca <- (ID<=6, Na<=1.1) [RHS<=7]` | #16564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16591 `Ca <- (K<=0.4, Na<=0.5, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16622 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #16570 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16574 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #16573, #16577 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16575 `Ca <- (ID<=13, K<=0.3) [RHS<=7]` | #16576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16609 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #16587, #16617, #16625 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16612 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16594 `Ca <- (ID<=13, K<=0.5, Na<=0.7) [RHS<=7]` | #16595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16596 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #16598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16618 `Ca <- (Al<=0.5, ID<=15, K<=0.2) [RHS<=7]` | #16620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16632 `Ca <- (Al<=0.7, Na<=1.5, Si<=0.5) [RHS<=6]` | #16633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16715, #16771, #16810 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16733 `Ca <- (Al<=0.2, Mg<=1.5, Type<=4) [RHS<=6]` | #16639, #16684, #16699 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16691 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #16640, #16757 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16718 `Ca <- (Al<=1.1, Mg<=1.5, Si<=0.1) [RHS<=6]` | #16641, #16642, #16647 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16720 `Ca <- (Al<=1, Mg<=1.5, Si<=0.2) [RHS<=6]` | #16645, #16648, #16678, #16716, #16812 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16651, #16654, #16695, #16721, #16722, #16726, #16732, #16734, #16744, #16762, #16764, #16782, #16788 | condizione ridondante × 13 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16653 `Ca <- (Al<=1.5, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=6]` | #16780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16776 `Ca <- (K<=1.2, Na<=0.6, Si<=1) [RHS<=6]` | #16656 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16659 `Ca <- (Al<=0.8, K<=1, Na<=1.2, Si<=1.1) [RHS<=6]` | #16657, #16658, #16661, #16723, #16741, #16750 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16774 `Ca <- (K<=0.5, Na<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16665, #16666, #16736, #16742 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16662, #16694, #16746, #16747, #16761, #16770 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16777 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #16663, #16667, #16772, #16775, #16778 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16664, #16753, #16773 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16671 `Ca <- (Al<=0.2, Ba<=0, Si<=1.1) [RHS<=6]` | #16766, #16793 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16784 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=1.5) [RHS<=6]` | #16672 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16749 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.1, Type<=0) [RHS<=6]` | #16673, #16745, #16748, #16794 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16808 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #16674, #16754 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16740 `Ca <- (Al<=1, Ba<=0, Na<=1.2, Si<=0.8) [RHS<=6]` | #16675, #16735, #16738, #16739 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16731 `Ca <- (ID<=15, K<=1, Na<=1, Si<=1.5) [RHS<=6]` | #16677, #16693, #16729 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16688 `Ca <- (ID<=3, K<=0.5) [RHS<=6]` | #16689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16725, #16783 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16802 `Ca <- (Al<=1, ID<=11, Na<=1.5, Si<=1.5) [RHS<=6]` | #16708 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16730 `Ca <- (ID<=15, K<=1.3, Na<=1, Si<=0.9) [RHS<=6]` | #16709, #16710, #16711 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16712 `Ca <- (Al<=1, ID<=15, K<=1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16714 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #16737, #16781 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16751, #16752, #16763 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16728 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16801 `Ca <- (Al<=0.1, Na<=0.4) [RHS<=6]` | #16756 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16767 `Ca <- (Al<=0.7, Ba<=1, K<=0.3, Si<=1.1) [RHS<=6]` | #16800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16768 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #16799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16769 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #16798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16787 `Ca <- (Al<=0.5, K<=0.1, Type<=0) [RHS<=6]` | #16796 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16803 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16814 `Ca <- (Al<=1.5, ID<=4, Na<=0.4) [RHS<=5]` | #17113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16817 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #16818, #17104, #17116 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16819 `Ca <- (Al<=0.1, ID<=10, Na<=1.5) [RHS<=5]` | #16990 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17119 `Ca <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=5]` | #16820, #17185 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16823 `Ca <- (Al<=0.3, Na<=0.1, Si<=1.5) [RHS<=5]` | #17153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16828 `Ca <- (Al<=0, Na<=1.5, Si<=1.4) [RHS<=5]` | #17148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #16830, #16831, #16832, #16853, #16917, #16932, #16943, #16992, #17019, #17041, #17076, #17079, #17137 | condizione ridondante × 14 |
| RHS=Ca, soglia 5 | #16834 `Ca <- (ID<=3, Si<=0.3) [RHS<=5]` | #16835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16842 `Ca <- (Mg<=1.5, Si<=1.4, Type<=1) [RHS<=5]` | #16836, #16871, #16883, #16884, #16901, #16905, #16907, #16908, #16910, #16999, #17000, #17002, #17013, #17014, #17017, #17056, #17068, #17092, #17094, #17098, #17107, #17143, #17160, #17168, #17198, #17199 | condizione ridondante × 24; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16904 `Ca <- (Al<=0.5, Mg<=1.5, Type<=1) [RHS<=5]` | #16837, #16872, #17001, #17015, #17016, #17075, #17096, #17097, #17196 | condizione ridondante × 9 |
| RHS=Ca, soglia 5 | #17093 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=5]` | #16838, #16911, #16926, #16954, #16955, #17105, #17144, #17146, #17163, #17165, #17169, #17175, #17176, #17197 | sbilanciata × 12; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16886 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #16843, #16870, #16906, #16909, #16924, #17106, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16844 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #17154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845, #16997 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16850, #16851, #16852, #16981, #17132, #17178 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #16854 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #16855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16856 `Ca <- (ID<=12, Na<=0.4, Si<=0.8, Type<=1) [RHS<=5]` | #16874, #16875, #16877, #16974, #16975, #16976, #16977, #17128, #17131 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #17127, #17179 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16860, #16862, #16969, #16972 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #16861, #17047 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16925 `Ca <- (Al<=0.9, K<=1, Mg<=1.5, Si<=0.6) [RHS<=5]` | #16869 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16873 `Ca <- (Al<=0.4, ID<=15, K<=0.5, Na<=1.5, Si<=1.5) [RHS<=5]` | #16978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17010 `Ca <- (ID<=15, K<=0.5, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #16986, #17087, #17089, #17187 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16962 `Ca <- (Al<=0.5, ID<=15, K<=0.1) [RHS<=5]` | #16878, #17055 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17050 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #16888, #17051 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16970 `Ca <- (Al<=0.4, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16890 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16967 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16892, #16971, #17049, #17052 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16895 `Ca <- (Al<=1.5, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=5]` | #17009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17173 `Ca <- (Al<=0.3, ID<=15, K<=1.3, Si<=0.6) [RHS<=5]` | #16896, #17171 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16898 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #17159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16899, #16930, #16946, #16994, #17156 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #16902, #17123 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16903 `Ca <- (Al<=0.1, Mg<=1.5, Type<=4) [RHS<=5]` | #16947, #16998 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17024 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #16912, #17133 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17021 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #16913, #17134 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17026 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #16914, #17023, #17032, #17135 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #17136 `Ca <- (Al<=0.3, Ba<=0, Na<=1.5, Si<=0.5) [RHS<=5]` | #16915, #17018 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17030 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #16920, #17140 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16929 `Ca <- (K<=1.2, Na<=0.6, Si<=0.2) [RHS<=5]` | #16921, #16923, #16993, #17031, #17033, #17077, #17141, #17142 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16927, #16958 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #17170 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16931, #16939, #16948, #16956, #16957, #16991, #17034, #17037, #17038, #17095, #17145, #17149 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17155 `Ca <- (Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=5]` | #16935, #17109 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #16995, #17080 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16941 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #16938, #16940, #17035, #17036, #17039, #17120 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17073 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #16944, #16945, #17070 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17062 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #16950, #17102 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16959 `Ca <- (Al<=0.6, ID<=4, K<=0.4) [RHS<=5]` | #16960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #17054 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16963 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #16966 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16985, #17118 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17191 `Ca <- (ID<=15, Na<=0.5, Si<=0.3) [RHS<=5]` | #16988 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17112 `Ca <- (Al<=0.3, K<=0, Mg<=1.5) [RHS<=5]` | #17008, #17040, #17043, #17151 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17011 `Ca <- (ID<=15, K<=0.4, Si<=0.3) [RHS<=5]` | #17086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #17172 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17022 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #17029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17027 `Ca <- (Al<=0.4, K<=0.4, Na<=0.9, Si<=1.4) [RHS<=5]` | #17042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17125 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.3) [RHS<=5]` | #17028, #17044, #17139 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17122 `Ca <- (K<=1.5, Mg<=0.7, Type<=0) [RHS<=5]` | #17053 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17061 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #17110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #17100 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #17071 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17082 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #17090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17117 `Ca <- (ID<=15, K<=0.1, Na<=0.7) [RHS<=5]` | #17129 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17182 `Ca <- (ID<=15, K<=1, Mg<=1.5, Type<=0) [RHS<=5]` | #17124, #17126, #17181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17157 `Ca <- (Mg<=0.4, Na<=0.4, Si<=1.2) [RHS<=5]` | #17167 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17201 `Ca <- (Al<=0.1, ID<=11, Na<=0.1) [RHS<=4]` | #17241, #17242, #17316, #17403, #17502 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17624 `Ca <- (Al<=1.5, ID<=1, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17203 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17205, #17439 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17476, #17592, #17596 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17212 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #17366, #17432, #17536 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17273, #17275, #17336, #17448, #17457, #17460, #17558, #17565, #17667 | condizione ridondante × 9 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17488, #17495, #17599, #17612 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17517 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #17216, #17238, #17284, #17332, #17356, #17368, #17369, #17371, #17475, #17478, #17480, #17486, #17512, #17534, #17557, #17560, #17591, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 22 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17217, #17254, #17417, #17422, #17471, #17548 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17575, #17606, #17645 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287, #17477, #17516 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17676 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #17223, #17675 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17224 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17225, #17359, #17613, #17674 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17582 `Ca <- (ID<=15, K<=0.3, Na<=1.5, Si<=0.3) [RHS<=4]` | #17226, #17269, #17272, #17401, #17635 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17404 `Ca <- (Al<=0.2, ID<=15, Na<=1.2, Si<=0.5) [RHS<=4]` | #17228, #17507, #17633 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17505 `Ca <- (Al<=0.3, ID<=6, K<=0.1, Na<=1.4) [RHS<=4]` | #17229, #17271 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17317 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #17230, #17259, #17394, #17395, #17520, #17626 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17231, #17260, #17396, #17503, #17632 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17232, #17233, #17234, #17236, #17240, #17262, #17263, #17265, #17266, #17267, #17268, #17397, #17398, #17399, #17400, #17583, #17584, #17585, #17658 | condizione ridondante × 14; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17235 `Ca <- (Al<=1, Ba<=0, ID<=14, Na<=1.3, Si<=0.1) [RHS<=4]` | #17264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17590 `Ca <- (ID<=15, K<=1.5, Na<=0.5, Si<=0.3) [RHS<=4]` | #17237, #17270, #17402 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17243, #17297, #17496, #17498, #17500 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17625 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17638 `Ca <- (Ba<=0, Mg<=1.5, Si<=1.4, Type<=2) [RHS<=4]` | #17246, #17278, #17335, #17342, #17445, #17447, #17459, #17461, #17464, #17467, #17468, #17529, #17531, #17666 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17247, #17249, #17456 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17338 `Ca <- (K<=0.8, Mg<=1.3, Si<=1.5, Type<=3) [RHS<=4]` | #17248, #17276, #17280, #17283, #17321, #17326, #17330, #17333, #17339, #17360, #17362, #17443, #17444, #17446, #17450, #17451, #17469, #17501, #17510, #17530, #17544, #17545, #17564, #17598, #17611, #17615, #17636, #17637, #17669, #17671, #17672 | condizione ridondante × 18; sbilanciata × 13 |
| RHS=Ca, soglia 4 | #17466 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #17250, #17532 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17556 `Ca <- (K<=1, Mg<=1.5, Na<=1, Si<=1.5) [RHS<=4]` | #17252, #17258, #17274, #17277, #17322, #17324, #17325, #17337, #17358, #17543, #17555, #17561, #17563, #17601, #17654, #17668 | condizione ridondante × 9; sbilanciata × 7 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17255, #17387, #17388, #17416, #17562, #17603, #17644, #17653 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17425 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #17256 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17559 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=4]` | #17257, #17327, #17424, #17652 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17261 `Ca <- (Al<=0.6, ID<=15, K<=0.4, Na<=1.4, Si<=0.5) [RHS<=4]` | #17329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17523 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17279, #17376, #17473, #17521, #17549 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17352 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #17286, #17299 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17301, #17302, #17392, #17492 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17345, #17354, #17355, #17493 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17304 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17291 `Ca <- (Al<=0.5, K<=0.4, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17293, #17305 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17487 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #17303, #17306 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17662 `Ca <- (ID<=15, Na<=0.2, Si<=0.5) [RHS<=4]` | #17308 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17309 `Ca <- (ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=4]` | #17656 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17310 `Ca <- (Al<=1.3, ID<=15, Mg<=1.5, Na<=1.3) [RHS<=4]` | #17453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17374 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #17314 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17427, #17602, #17620 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17617 `Ca <- (Mg<=1.2, Na<=1, Si<=0.5, Type<=2) [RHS<=4]` | #17323, #17328, #17619, #17621, #17649 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17640 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17384 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]` | #17341, #17361, #17380, #17382, #17462, #17553, #17605, #17641, #17642, #17646, #17655, #17670 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17600, #17643, #17647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17357 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.5, Si<=0.6) [RHS<=4]` | #17449, #17528 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17483 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17375, #17379, #17385, #17391, #17546, #17604 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #17537 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #17405 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17664 `Ca <- (ID<=12, Na<=0.4, Si<=0.5) [RHS<=4]` | #17411, #17663 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17622 `Ca <- (Mg<=1.5, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #17414, #17415, #17623, #17639 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17423, #17426, #17472 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17428 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=4]` | #17474 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17508, #17588, #17634 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17458 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #17527 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17465 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #17470 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17482 `Ca <- (Al<=0.2, K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17515 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17484 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #17485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17597 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #17514 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17580 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17586 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17587 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17578 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17579 `Ca <- (ID<=15, K<=0.3, Na<=1.1, Si<=1.4) [RHS<=4]` | #17581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17593 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #17673 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17682 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=1.5, Type<=0) [RHS<=3]` | #17730, #17741, #18381, #19069 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17965, #18930 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17684, #17685, #17777, #17975, #17986, #17989, #17990, #17992, #18292, #18473, #18503, #18705, #18759, #18859, #18861, #18862, #19104, #19111 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17988 `Ca <- (Al<=1.2, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=3]` | #17686, #18154, #18164, #18300, #18303, #18509 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17710 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #17687, #18480, #18753, #19110 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #17688, #17691, #17819, #17820, #18334, #18338, #18411, #18556, #18773, #18924 | condizione ridondante × 5; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17690, #17692, #17693, #17783, #17787, #17788, #18012, #18028, #18078, #18213, #18316, #18336, #18514, #18515, #18687, #18938, #18939, #18942, #18948, #18977, #19042, #19122 | condizione ridondante × 22 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #17694, #18269, #18353, #18415, #18730, #18943, #18996, #19086 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #17918 `Ca <- (Al<=0, Mg<=1.5, Si<=0.8) [RHS<=3]` | #17695, #17723, #17993, #18257, #18452, #18453, #18688, #18981, #19080, #19081, #19135, #19136 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18346 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17696, #17701, #18209, #18790 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17697 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #17808, #18216, #18276, #18344, #18410, #18546, #18742, #18780 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17699 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #18210, #18793 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #17702, #17703, #17721, #18567, #18951 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17705 `Ca <- (Ba<=1, ID<=5, Mg<=1.5, Si<=1.1) [RHS<=3]` | #18297, #18306, #18581, #18645, #18929 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #17707, #17775, #18957 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17708 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #17714, #18476, #18481, #18726, #18887, #18891, #19012 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #17711, #18589, #18858 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17713 `Ca <- (ID<=13, K<=1.5, Mg<=0.9, Na<=1.2, Type<=0) [RHS<=3]` | #17712, #18763, #18863 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #17876, #18607, #18997 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17717, #17793, #17794, #18107, #18173, #18184, #18980, #18989, #18990, #18991 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #17801, #17802, #17803, #17824, #17952, #18062, #18082, #18145, #18186, #18192, #18194, #18549, #18557, #18566, #18786, #18839, #18900, #18941, #18961, #18987, #18999 | condizione ridondante × 21 |
| RHS=Ca, soglia 3 | #19137 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.5, Type<=2) [RHS<=3]` | #17722 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18475 `Ca <- (ID<=13, Mg<=0.7, Na<=0.3, Si<=1.5) [RHS<=3]` | #17725, #18161, #18163, #18310, #18395, #18878, #19103 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18666 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #17726, #17835, #18002, #18380, #19020 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17727, #18364, #19095 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17728, #17977 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17754 `Ca <- (ID<=15, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #17729, #17732, #17839, #18313, #18880, #18890, #19097, #19101 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17997 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #17731, #17733, #17838, #17840, #18285, #18368, #18376, #18379, #18390, #18663, #19006 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18484 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746, #17750, #17852, #17854, #17855, #17856, #18155, #18284, #18311, #18371, #18372, #18385, #18386, #18387, #18388, #18389, #18728, #18871, #18881, #19098 | condizione ridondante × 23 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #17737, #17742, #17743, #17753, #17849, #17850, #17851, #17853, #18004, #18373, #18383, #18384, #18668, #18879, #19100 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #17738, #17791, #18007, #18262, #18263, #18374, #18479, #18488, #18643, #18671, #19025, #19029 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17739 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.4, Si<=0.5) [RHS<=3]` | #17848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #17740, #17846, #18001, #18366, #18377, #18378, #18393, #18629, #18665, #19008, #19019 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #17755 `Ca <- (ID<=15, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #18369 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17756 `Ca <- (ID<=3, Na<=0.7, Si<=0.3, Type<=0) [RHS<=3]` | #18889, #19102 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #19113 `Ca <- (ID<=7, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #17757, #19033 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17907 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17901 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17761, #17877, #18080, #19000 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17762 `Ca <- (Al<=0.6, K<=0.1, Na<=0.5, Type<=0) [RHS<=3]` | #18603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17765 `Ca <- (Al<=0.1, K<=0, Na<=1.5, Type<=0) [RHS<=3]` | #17894, #18358 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17766 `Ca <- (Al<=0.3, K<=0, Na<=1.4, Type<=0) [RHS<=3]` | #17768, #17880, #17893, #17908, #17909, #18598 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17767 `Ca <- (Al<=0.1, K<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #17866, #17898, #17900, #18235, #18362 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17776 `Ca <- (ID<=15, K<=0.5, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17769, #17770, #17771 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17772, #19004 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17774 `Ca <- (ID<=13, K<=1.4, Mg<=1, Si<=1.1) [RHS<=3]` | #17773, #17994 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18244 `Ca <- (Al<=0.1, K<=0.5, Mg<=1.5, Si<=0.9) [RHS<=3]` | #17781, #17782, #18029, #18241, #18242, #18258, #18329, #18521, #19116, #19123 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17784, #17789, #19124 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18167 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=3]` | #17785, #17950, #18174, #18177, #18248, #18404, #18440, #18463, #18464, #18519, #18830, #19035 | sbilanciata × 6; condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #17786, #17954, #18402, #18408, #18414, #18518, #18818, #18844 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17795, #17799, #17800, #17935, #17936, #18031, #18113, #18114, #18134, #18143 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #19034 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #17796, #17797, #17798, #17806, #17807, #17811, #17924, #17930, #17945, #18086, #18093, #18527, #18541, #18543, #18551, #18552, #18554, #18682, #18683, #18893, #18894, #18895, #18896, #18897, #18898, #18899, #18903, #18904, #18907, #18911, #18912, #18919, #19039 | condizione ridondante × 32; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18315 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #17804, #17810, #18196, #18200, #18201, #18205, #18317, #18901, #18902, #18905, #18913, #18928, #19043 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19040 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #17805, #18523, #18677 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17809, #17951, #18058, #18140, #18444, #18921, #18926 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18520 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #17812 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18266 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #17813, #17815, #17817, #18139, #18146, #18178, #18179, #18253, #18596, #18599, #18648, #18833, #18836, #19001 | sbilanciata × 8; condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18230 `Ca <- (Al<=0.6, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #17816, #17889, #17890, #17891, #17910, #18223, #18609, #18610, #18615 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18405 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17818, #18555, #18831 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18130 `Ca <- (K<=0.9, Mg<=0.4, Na<=0.7, Si<=1.5, Type<=4) [RHS<=3]` | #17821, #18052 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18826 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=3]` | #17822, #17941, #18057, #18074, #18118, #18124, #18182, #18553, #18689, #18829, #18917, #18920 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18412 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=3]` | #17823 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18018 `Ca <- (Al<=0.6, K<=0.6, Mg<=1.5, Na<=1.1, Si<=1) [RHS<=3]` | #17825, #17829, #17831, #17832, #17833, #18019, #18041, #18071, #18092, #18095, #18096, #18098, #19120, #19134 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18827 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.4, Si<=1) [RHS<=3]` | #17826, #17827, #17828, #18039, #18043, #18102, #18314, #18335, #18350, #18779, #18802, #19041 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17830, #17942, #18115, #18424, #18425, #18432 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18170 `Ca <- (K<=1.3, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #17834, #17923, #17938, #17939, #18045, #18085, #18089, #18097, #18101, #18430, #18431, #18437, #18458, #18621, #18623, #18624, #18625, #18627, #19121 | condizione ridondante × 19 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17836, #17837 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #17842, #17843, #17844 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18635 `Ca <- (Al<=0.9, ID<=14, K<=0.1, Na<=0.8) [RHS<=3]` | #17845, #18281, #18510, #18717 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18396 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #17847, #17966, #17985, #18630, #18632, #19009, #19070 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18165 `Ca <- (ID<=13, K<=0.4, Na<=0.7, Si<=0.5, Type<=1) [RHS<=3]` | #17860, #18391 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18219 `Ca <- (Al<=0.6, Na<=0.2, Si<=0.4, Type<=0) [RHS<=3]` | #17861 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18986 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.1, Type<=4) [RHS<=3]` | #17862, #17863, #18015, #18056, #18654, #18661, #19075, #19133 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17864 `Ca <- (Al<=0.2, K<=1.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #18660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17896, #18933, #18975 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18233 `Ca <- (Al<=0.2, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17868 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18359 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18608 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18361 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17873 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17874 `Ca <- (Al<=0.4, K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #17911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #17875, #18363 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17878, #17879, #17897 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18574 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #17883 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18323 `Ca <- (Al<=0.4, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #17884 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #17885, #17934, #18601, #18655 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17886, #17887 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #17888, #18611, #18617 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17895 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18243 `Ca <- (Al<=0.1, K<=0, Mg<=1.5, Si<=1.5) [RHS<=3]` | #17899 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17906 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18619 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #17903, #18236 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18616 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #17905 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #19084 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18805 `Ca <- (K<=0.6, Mg<=1.5, Na<=1.1, Si<=1) [RHS<=3]` | #17919, #17956, #18032, #18040, #18044, #18048, #18064, #18083, #18084, #18087, #18091, #18103, #18104, #18127, #18135, #18136, #18142, #18147, #18151, #18171, #18172, #18181, #18183, #18185, #18187, #18429, #18441, #18803, #18804 | condizione ridondante × 25; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18341 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.3, Na<=0.6) [RHS<=3]` | #17920, #17921, #18340, #18342, #18345, #18745, #18746, #18748, #18781, #18782, #18783, #19059, #19060, #19061 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18279 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #17922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17925, #17949, #18116, #18141, #18445, #18446, #18923, #18927 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17926, #18148, #18149, #18247, #18447, #18461, #18517 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18815 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.5, Si<=0.5) [RHS<=3]` | #17927, #18042, #18059, #18125, #18690, #19130 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17929 `Ca <- (Ba<=1, K<=1.1, Mg<=0.3, Na<=1.4, Si<=0.9) [RHS<=3]` | #17958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #18100, #18442 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18812 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.7, Si<=0.9) [RHS<=3]` | #17937, #17940, #18021, #18030, #18053, #18054, #18055, #18063, #18094, #18109, #18126, #18153, #18436, #18810, #18828, #18840 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17943 `Ca <- (Ba<=1, K<=1.5, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=3]` | #18547, #18560 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18047 `Ca <- (Al<=1.5, K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.6) [RHS<=3]` | #17944, #18128 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19038 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #17946, #17947, #18409, #18622, #18678, #18686, #18693 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #17948, #18060, #18434 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18349 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.2, Na<=0.3) [RHS<=3]` | #17957, #18406, #18417, #18752, #18816 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18585 `Ca <- (Al<=0.7, Ba<=0, ID<=15, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17959, #18307, #18588, #18591, #18592, #18650, #18764 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18597 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18852 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #17961, #17962, #18287, #18312, #18367, #18499, #18699, #18854, #18885, #19096 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18857 `Ca <- (ID<=1, K<=0.3, Na<=1.5) [RHS<=3]` | #17963, #18490 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19105 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #17964, #18467, #18507, #18865 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17967 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1.5) [RHS<=3]` | #18505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #17969, #18468 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17971 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #18305, #18470, #18471 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17972 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17976, #19071 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17973 `Ca <- (Al<=0.5, ID<=8, Mg<=1.5, Na<=0.3) [RHS<=3]` | #18294 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18501 `Ca <- (ID<=8, K<=1.5, Mg<=0.9, Na<=1.2) [RHS<=3]` | #17974, #18291, #18703 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17983, #18709 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17980 `Ca <- (Al<=0.9, ID<=15, Mg<=0.3, Na<=1.1) [RHS<=3]` | #17981, #17984, #18506, #18511, #18713, #18860, #18864 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17982 `Ca <- (Al<=1.4, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=3]` | #18472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19112 `Ca <- (ID<=15, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #17995, #18309, #19032 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #18005, #18157, #18159, #18283, #18875, #19024 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #18006, #18670 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18009 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #18456, #18866 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18075 `Ca <- (Al<=0.2, K<=1.1, Mg<=1.5, Na<=0.9, Si<=0.9) [RHS<=3]` | #18011, #18033, #18088, #18620, #18964, #19115 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18322 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Na<=1.5) [RHS<=3]` | #18013, #18014, #18024, #18191, #18206, #18765, #18771, #18772, #18774, #18799, #18800, #18958, #18963, #18965, #18968 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #18809 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=3]` | #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18105, #18106, #18131, #18133, #18152, #18169, #18751, #18769, #18788, #18841, #18842, #19119, #19127 | condizione ridondante × 16; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18022 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=1, Si<=1.1) [RHS<=3]` | #18023, #18027, #18035, #18190, #18207, #18626, #18694, #18768, #18792 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #18026, #18049, #18090, #18108, #18457, #18684, #18910, #19037 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18034 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #18680, #19129 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18036, #18037, #18066, #18072, #18123, #18132, #18789, #18821 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18822 `Ca <- (K<=0, Mg<=1.5, Na<=1.4, Si<=1.5) [RHS<=3]` | #18038, #18129, #18175, #18733, #19126 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #18046, #18435, #19118, #19128, #19131, #19132 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #18061, #18110, #18144, #18426, #18427, #18428, #18438, #18820 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18069 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #18564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18565 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.8) [RHS<=3]` | #18070, #18099, #18439, #18915 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18333 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18073, #18767 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18976 `Ca <- (Al<=0.5, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #18077, #18188, #18208, #18676, #18692, #18787, #18931, #18932, #18956, #18974, #18983, #18984, #18988, #19114 | condizione ridondante × 7; sbilanciata × 7 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18079, #18348, #18558, #18935, #18992, #19083, #19087, #19088 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #18081 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #18112, #18433, #18460, #18545, #18922 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18673 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18121, #18122, #18845 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18240 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18137, #18250, #18834 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18876 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=3]` | #18156, #18158 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18884 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #18160 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18162 `Ca <- (ID<=12, K<=1.5, Na<=0.4, Si<=0.5, Type<=1) [RHS<=3]` | #18382, #18727 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18176 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #18215, #18275, #18324, #18326, #18351, #18352, #18462, #18735, #18743, #18744, #18797, #18954, #19044, #19055, #19056, #19057, #19065, #19125 | condizione ridondante × 9; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18766 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18651, #18652, #18691, #18784, #18959, #18960 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #18195, #18197, #18198, #18214, #18791, #19063 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18199, #18204, #18331, #18354, #18679, #18906, #18909, #18967, #19045, #19048, #19062 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18949 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #18203, #18318, #18320, #18685, #18908, #18916, #18936, #18946, #18947, #18966, #18979, #19047, #19094 | sbilanciata × 7; condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18819 `Ca <- (K<=1.1, Mg<=0.3, Na<=0.9, Si<=1) [RHS<=3]` | #18211, #18794, #18796, #18798 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18212 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.3, Na<=1.3, Type<=1) [RHS<=3]` | #18217, #18795 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18594 `Ca <- (K<=1.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18220, #18267 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #19073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #18571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18226 `Ca <- (Al<=0.2, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #19076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18256 `Ca <- (Al<=0.9, K<=1.3, Mg<=0.2, Si<=0.1) [RHS<=3]` | #18807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18268 `Ca <- (Ba<=0, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18612, #18653 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18277, #18278, #19058 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19068 `Ca <- (Al<=0.9, ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=3]` | #18280, #18282, #19067 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18496 `Ca <- (ID<=13, K<=1, Mg<=0.9, Na<=1.3) [RHS<=3]` | #18286, #18293, #18304, #18492, #18495, #18504, #18715 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18500 `Ca <- (ID<=13, K<=1.5, Mg<=1, Na<=0.2) [RHS<=3]` | #18288, #18289, #18638, #18710, #18874 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18290 `Ca <- (ID<=15, K<=1.4, Mg<=1.5, Na<=0.4, Si<=1.4) [RHS<=3]` | #18296, #18701, #18702 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18502 `Ca <- (ID<=13, K<=1.5, Mg<=0.8, Na<=0.4) [RHS<=3]` | #18295, #18491, #18704 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18301 `Ca <- (ID<=14, K<=0.6, Mg<=1.3, Na<=1.5, Si<=1.4) [RHS<=3]` | #18298, #18299, #18302 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18328 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.5, Na<=1) [RHS<=3]` | #18321, #18770, #18962 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18681, #18914, #19046, #19064 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18343 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18365 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #18370, #19023, #19026, #19027 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18729 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #18400, #18719, #19013 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18562 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18413 `Ca <- (Ba<=2, Mg<=0.5, Na<=0.2, Si<=0.1) [RHS<=3]` | #18561 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18466 `Ca <- (Al<=0.1, K<=0, Si<=0.1) [RHS<=3]` | #18569 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18477 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #18478, #18646, #18888 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18512 `Ca <- (ID<=14, K<=0.5, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18493, #18508, #18716, #18718 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #18494, #18582, #18636, #18695, #18761 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #19078 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #18516, #19093 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18535 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=3]` | #18537, #18538, #19050 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18563 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #18925 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18568 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #18580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18587 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.5, Na<=1.1) [RHS<=3]` | #18586, #18649 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18631 `Ca <- (Al<=0.1, ID<=15, K<=0, Na<=1.5) [RHS<=3]` | #19010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18640 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.4) [RHS<=3]` | #18882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18641 `Ca <- (Al<=0.5, ID<=15, K<=0, Na<=1.1) [RHS<=3]` | #18642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18669 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #19028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18712 `Ca <- (Al<=0.7, ID<=15, K<=1.4, Mg<=0.9, Na<=1.3) [RHS<=3]` | #18696, #18700, #18706, #18707, #18708, #18711 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18697 `Ca <- (Al<=0.3, ID<=15, K<=1.5, Mg<=0.9, Na<=1.5) [RHS<=3]` | #18698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18714 `Ca <- (Al<=0.3, ID<=15, K<=0.6, Mg<=1.3, Na<=1.5) [RHS<=3]` | #18869 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18734 `Ca <- (K<=1.5, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=3]` | #18940, #18952 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #18785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18760 `Ca <- (Ba<=1, ID<=13, K<=0.9, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18847 `Ca <- (ID<=2, Mg<=1.5, Na<=0.2) [RHS<=3]` | #18848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18953 `Ca <- (Al<=0.8, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=3]` | #18955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19002 `Ca <- (Al<=0.1, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #19005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19015 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=0.7) [RHS<=3]` | #19016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19017 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Si<=0.6) [RHS<=3]` | #19021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #19155, #19156, #19437, #19441, #19650, #19716, #19719, #19722, #19743, #20494, #20500, #20885, #20891, #20939, #21039, #21050, #21055, #21057, #21375, #21390, #21397, #21402, #21404, #21412, #21416 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21268 `Ca <- (ID<=4, K<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #19144, #19163, #19602, #19746, #20175, #20447, #20792, #20793, #20897, #20931, #21381, #21398, #21424 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #21401 `Ca <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=2]` | #19145, #19415 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21405 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.7) [RHS<=2]` | #19146, #19150, #19419, #19430, #21021, #21461 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19147, #20606 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21410 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #19148, #19429, #21411 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19404 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #19151, #19439, #19690 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19154 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #19405, #19738, #20957 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #19159, #19207, #19215, #19216, #19218, #19226, #19290, #19317, #20455, #20462, #20475, #20780, #20784, #20791, #20801, #20812, #20817, #20913, #20994, #21041, #21044, #21045, #21087, #21089, #21096, #21160, #21165 | condizione ridondante × 27 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181, #20171, #20536, #21283 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19161, #19200, #19234, #19674, #19705, #19708, #19709, #19710, #20166, #20172, #20450, #20451, #20530, #20533, #20543, #20544, #21174, #21420, #21522 | condizione ridondante × 19 |
| RHS=Ca, soglia 2 | #19162 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #19203, #19235, #19713 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19164, #19172, #19180 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #19165, #19167, #19168, #19170, #19179, #19232, #19237, #19241, #19242, #19244, #19245, #19246, #19247, #19248, #19250, #19251, #19252, #19253, #19254, #19257, #19259, #19260, #19289, #19291, #19292, #19294, #19295, #19296, #19297, #19298, #19308, #19310, #19311, #19313, #19315, #19316, #19319, #19320, #19603, #19604, #19605, #19606, #19608, #19613, #19634, #19635, #19679, #19684, #19699, #19701, #19702, #20390, #20453, #20454, #20456, #20457, #20458, #20459, #20467, #20797, #20799, #20800, #21012, #21016, #21163, #21164, #21170, #21292, #21293, #21295 | condizione ridondante × 68; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21388 `Ca <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=1.3) [RHS<=2]` | #19166 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #19205, #19240, #19256, #19314, #19446, #19680, #20798, #21013, #21020, #21162, #21384 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19171, #19239, #19243, #19249, #19641, #20796, #20810, #21031, #21161, #21169 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19173 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1.5, Si<=1.5) [RHS<=2]` | #19174, #20470, #20806, #21080, #21092 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19663, #20816 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19642 `Ca <- (Al<=0.5, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=2]` | #19176, #19673, #20488, #20648, #20649, #20813, #21008, #21033, #21091, #21514 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #19644 `Ca <- (Al<=0.8, ID<=6, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19177, #19435, #20173, #20471, #20498, #20609, #20940, #21040, #21276, #21515 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19638 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #19178, #19276, #19277, #19408, #20532, #21267, #21370, #21378 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #19184, #20671 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #19191, #19466, #19757, #20349, #20524, #20525, #20552, #20560, #20577, #20663, #20695, #20735, #21141, #21142, #21143 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #19186 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19480, #19554, #19890, #20259, #20343, #20520, #20563, #20564, #20726, #20762, #20925, #21112, #21131, #21236, #21332, #21450 | condizione ridondante × 13; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20615 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19187, #20345, #20504, #20507, #20836, #21134, #21316, #21321, #21325, #21496 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19189 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #20330, #21348, #21444 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20514 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19190, #20340, #20413, #20519, #21318, #21448 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19193, #19492, #19515, #19996, #20341, #20352, #20407, #20513, #20571, #20582, #20927, #21058, #21098, #21133, #21144, #21327, #21457 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #19201, #19285, #19444, #19706, #20486, #21266, #21377, #21396, #21414, #21423, #21559, #21563 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #21263 `Ca <- (ID<=10, K<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #19202, #19233, #19712, #19715, #20423, #21394, #21517, #21518 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19204 `Ca <- (Al<=0.8, Ba<=0, ID<=9, Mg<=1.5, Si<=0.1) [RHS<=2]` | #19266, #19268, #19269, #19714, #20111, #20394, #20443, #21519 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19206, #19431, #19704, #20164, #20165, #20169, #20425, #20534, #20535, #21261, #21274, #21380, #21400, #21409 | condizione ridondante × 9; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21155 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #19208, #19325, #19417, #19585, #19616, #19649, #19661, #20369, #20474, #20642, #20838, #20886, #20888, #20890, #20991 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #20632 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #19210, #19214, #19221, #20646, #20788, #20795, #20992, #21009, #21010, #21075, #21076, #21084 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19211, #19617, #19623, #20547, #20633, #20634, #20814, #20879, #20912, #20993, #21073 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20640 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #19212, #20643, #20650, #20652, #21006, #21078 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19213 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=2]` | #19223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19217, #19219, #19305, #20998, #21007, #21024, #21081, #21090, #21302 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19220 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.5, Type<=0) [RHS<=2]` | #19222, #19300, #19301, #19302, #19609, #20461, #20950 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20460 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #19224, #19288, #19293, #19299, #19303, #19309, #19607, #19610, #19612, #20463, #20465 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19227 `Ca <- (ID<=15, K<=1.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=2]` | #20469, #20818, #21043, #21074, #21095 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #19228 `Ca <- (ID<=15, K<=0.3, Mg<=1.3, Na<=0.5, Type<=0) [RHS<=2]` | #19287, #19312 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19747 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #19236, #19438, #19447, #19654, #20434, #20444, #21278 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19255, #19258, #19307, #19696, #19700, #21285, #21306 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20391 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #19271, #19272, #19282, #19564, #19565, #19566, #19581, #20821, #20904, #20905, #20906, #20911, #21540 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #19568 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #19273, #19274, #19569 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #19280, #19629, #20452, #20483, #20496, #20790, #21282, #21507, #21512 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #21054 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #19284, #19614, #19631, #19655, #19740, #19741, #19742, #20422, #20448, #20487, #20497, #20501, #20933, #21056, #21281, #21391, #21413, #21418, #21422, #21513, #21558, #21560, #21562 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20170 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1, Type<=0) [RHS<=2]` | #19286, #21287 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20418 `Ca <- (ID<=9, K<=1.1, Mg<=1, Na<=0.8, Si<=1.3) [RHS<=2]` | #19304, #19611, #20420, #20421, #20426, #20427, #20429, #20430, #20431, #20433, #20464, #21301 | sbilanciata × 6; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20953 `Ca <- (Ba<=0, ID<=12, K<=0.1, Na<=1.2, Si<=0.4) [RHS<=2]` | #19306, #19694, #19695, #20628, #20629, #21304, #21305, #21307 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #19318, #20804, #20808, #21027, #21029, #21032, #21168 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19326 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #20845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20854 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20768 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #19340, #19382, #19384, #19769, #19821, #20077, #20200, #20222, #20224, #20674, #20857, #21189, #21218 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19496, #19772, #19788, #19806, #19822, #20079, #20373, #20730, #20733, #20734, #20745 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20380 `Ca <- (Al<=0, K<=0.3, Mg<=1.4, Si<=1.1) [RHS<=2]` | #19345, #19346, #19350, #19354, #19355, #19356, #19357, #19756, #19796, #19835, #19836, #19858, #19862, #19870, #19906, #19924, #19936, #19991, #19992, #20320, #20381, #20386, #20389, #20716, #20766, #20978, #21358, #21478, #21537, #21538, #21555, #21556 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #19351, #19352, #19853, #19903, #19904, #19927, #19966, #20100, #20760, #20866, #20871, #20872, #20873 | sbilanciata × 8; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19348, #19851, #19852, #20306, #20708, #20723, #20724, #20963, #21186, #21243, #21244, #21257 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #21497 `Ca <- (Al<=0, Mg<=1, Na<=0.6, Si<=1.5) [RHS<=2]` | #19349, #19834, #20715 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19362, #19885, #20209 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19363, #19374, #19375, #19379, #20059, #20196 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19813 `Ca <- (Al<=0.7, K<=0.4, Mg<=1.3, Na<=0.6, Si<=0.7) [RHS<=2]` | #19364, #19526, #19830, #20052 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20673 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=1.5, Si<=1) [RHS<=2]` | #19368, #19369, #19370, #19372, #20028, #20036, #20094, #20099, #20595, #20677, #20704, #21209, #21210, #21240, #21241 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19531 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.3) [RHS<=2]` | #19371, #19498, #19810, #20020, #20021, #20033, #20034, #20035, #20584 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20713 `Ca <- (Al<=0.6, Ba<=0, Mg<=1.3, Na<=1, Si<=0.6) [RHS<=2]` | #19373, #19507, #19832, #20026, #20044, #20060, #20067, #20664, #21180, #21231 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20039 `Ca <- (Al<=0.2, Ba<=1, K<=0.2, Mg<=1.5, Na<=1.1, Si<=0.7) [RHS<=2]` | #19376 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21536 `Ca <- (Al<=0.8, K<=1.3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=2]` | #19377, #19383, #19387, #19456, #20225, #20233, #20234, #20235, #20290, #20860, #20966, #20982, #21187, #21192, #21529 | condizione ridondante × 11; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19538 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=1.1, Si<=1.1) [RHS<=2]` | #19378, #20062, #20088, #20588 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20551 `Ca <- (Ba<=0, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #19380, #19819, #19820, #19823, #19863, #20009, #20089, #20204, #20223, #20226, #20286, #20689, #20705, #20752, #21217, #21219 | condizione ridondante × 16 |
| RHS=Ca, soglia 2 | #20219 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.3, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #19385, #20221, #21215 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19386, #19771, #19780, #19782, #20012, #20025, #20212, #20377, #20729, #21191, #21221, #21528 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20687 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19388, #20091, #20750 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #19389, #20092, #20331, #21350, #21438, #21443 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21326 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #19390, #19950, #20147, #20162, #20243, #20310, #20311, #21225 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #21451 `Ca <- (Al<=0.5, Ba<=0, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #19391, #20075, #21349, #21452 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19392, #19462, #19534, #19558, #19754, #19758, #19770, #19798, #19799, #19801, #19803, #19808, #19809, #19827, #19868, #19889, #19911, #20000, #20001, #20002, #20030, #20031, #20063, #20065, #20073, #20098, #20218, #20236, #20268, #20334, #20350, #20371, #20572, #20656, #20658, #20680, #20682, #20692, #20693, #20699, #20700, #20701, #20727, #20758, #20759, #20765, #20776, #20863, #20975, #21118, #21190, #21214, #21222, #21527 | condizione ridondante × 51; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19532 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #19393, #19394, #19525, #19543, #19548, #20078, #20085, #20086, #20087, #20271, #20272, #20274, #20275, #20706, #20707, #20711, #20725, #20741, #20742, #20744, #20757, #21184, #21223, #21234, #21235 | condizione ridondante × 14; sbilanciata × 11 |
| RHS=Ca, soglia 2 | #20720 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Na<=0.3, Si<=1) [RHS<=2]` | #19395, #19527, #19528, #19529, #19530, #19563, #19839, #19843, #19847, #19848, #20056, #20057, #20058, #20295, #20296, #20298, #20312, #20721, #20722, #20749, #21246 | sbilanciata × 12; condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #19396, #19457, #19472, #19481, #20108, #20163, #20313, #20336, #20337, #20575, #20593, #20597, #20763, #20920, #20922, #21067, #21126, #21139, #21201, #21202, #21255, #21256, #21339, #21340, #21342, #21343, #21344, #21345, #21437, #21439, #21453 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19397, #19407, #20472, #20529, #20641, #20960, #21509 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #19401, #19445, #19448, #20850, #20942, #20943, #21408 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20468 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Na<=1.4, Si<=0.2) [RHS<=2]` | #19403, #19653, #19669, #19672, #21289, #21421, #21520, #21561 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21389 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #19406, #21037 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21262 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #19409 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19410 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #19412, #20945, #20946 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19411 `Ca <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #21023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19413, #19423, #19440 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20639 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #19414, #20811 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19421 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #19426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19422 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19433, #21465, #21471 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19424 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #20608, #20955 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #19428, #21280, #21406 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #19432, #19721, #20485, #21385 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19449 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19941, #20120 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21355 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19460, #19470, #19484, #19942, #19943, #19944, #19976, #20325, #21357, #21427, #21546 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19452 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #19921, #20130 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20140 `Ca <- (K<=0.5, Mg<=0.7, Na<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #19454, #19946, #19948, #19952, #20122, #20124, #20125, #20143, #20148, #20149, #20151, #20155, #20159, #20187, #20189, #20190, #20191, #20244, #20248, #20249, #20252, #20254, #20263, #20264, #20265, #20266, #20278, #20279, #20314, #20315, #20316, #20317, #20318, #20574, #20589, #21127, #21226, #21227, #21242, #21253 | condizione ridondante × 26; sbilanciata × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19455 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.4, Type<=3) [RHS<=2]` | #19512, #20184, #20581 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19461 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #21252, #21254 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19463 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.7, Type<=5) [RHS<=2]` | #19510, #19795, #20238, #20348, #20690, #20728 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19464 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #19985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21328 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #19465, #20351 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19467, #19551, #19881, #20080, #20578, #20579 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21425 `Ca <- (Ba<=1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #19987, #20136, #20322, #21354 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19474 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #19483, #20153, #20253, #21228 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21062 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19475, #19478, #19956, #19960, #19961, #19980, #20146, #20150 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19476 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=2]` | #21251 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20152 `Ca <- (K<=1.1, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #19477, #19479, #19977, #20154 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19508, #19542, #19815, #20047, #20197, #20199, #20273, #20737, #20739 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19486 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.1, Si<=1.4, Type<=0) [RHS<=2]` | #19979, #20160 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19487, #19494, #19547, #19872, #20040, #20046, #20276 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19488 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #19513, #20591, #20743, #21233 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19490 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=1.1, Type<=5) [RHS<=2]` | #19553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #19491, #19520, #19557, #19838, #19854, #19888, #20207, #20208, #20210, #20216, #20303, #20558, #20686, #20703, #20756, #21183, #21208, #21213 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19495 `Ca <- (Ba<=1, K<=0.4, Mg<=1.5, Na<=0.2, Si<=1.1) [RHS<=2]` | #19900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #19497, #19546, #20049, #20050, #20072, #20081, #20082, #20083, #20095, #20106, #20107, #20585, #20596 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #19501, #19792, #20230, #21220 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21500 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20548 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #19503, #19800, #19802, #19857, #19892, #19893, #20220, #20228, #20229, #20267, #20657, #20694, #20696, #20698, #21188, #21216, #21230, #21501 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20408 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #19505, #19536, #19895, #20339, #20344, #20516, #20521, #21069, #21123, #21132, #21137, #21434, #21435, #21449 | condizione ridondante × 11; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19511 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19793, #19797, #19875, #20299, #20580, #20691 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20755 `Ca <- (Al<=1.4, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=2]` | #19516, #19533, #19837, #20055, #21237, #21238 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #19517, #19759, #20260, #20506, #20702, #20921, #21065, #21113, #21333, #21337, #21338, #21341, #21436, #21440, #21441, #21454 | condizione ridondante × 14; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19519 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=1.4, Si<=1.4) [RHS<=2]` | #19556, #19559, #19561, #20084, #20587, #20592 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20512 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19535, #19818, #19891, #20261, #20685, #20754, #21104, #21105 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19537 `Ca <- (Ba<=0, K<=0, Mg<=0.5, Na<=1.4, Si<=1.5) [RHS<=2]` | #20096, #20109, #20867 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19539, #19549, #19773, #19828, #19866, #19882, #20385 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #20738 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20562 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #19552, #19981, #19982, #20576 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19555 `Ca <- (Ba<=1, K<=1.3, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #19791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20518 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19560 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21313 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19562, #20327, #20338, #20410, #20515, #20917, #20919, #20923, #21060, #21068, #21100, #21114, #21122, #21136, #21138, #21336 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19580 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #19583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19592 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=1, Type<=2) [RHS<=2]` | #19597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20848 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #19599, #19600, #19601, #20139, #20141, #20319, #21116 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #19640, #20785, #20809, #20995, #21030 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #20630, #20651, #21088 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21463, #21467 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19651 `Ca <- (Al<=0.5, ID<=2, Mg<=1, Na<=1.3) [RHS<=2]` | #19643, #19652, #20637, #20638, #20789, #20815, #20819, #20820 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #20432, #21171 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20823 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #19657, #20824 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21014 `Ca <- (Al<=0.5, ID<=15, K<=0.5, Mg<=0.8, Na<=0.5) [RHS<=2]` | #19664, #19678, #19681, #19685, #21015, #21025 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20951 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #19665, #20952, #20985, #20997, #20999, #21017, #21085, #21179, #21462 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19668 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1.3, Na<=1, Si<=1.5) [RHS<=2]` | #19666, #19667, #21286, #21288, #21300 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #21026 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1.3, Na<=0.5) [RHS<=2]` | #19670 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19671, #20428, #20435 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19693 `Ca <- (Al<=0.8, ID<=15, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.8) [RHS<=2]` | #19676, #19691, #19697, #19698 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19677 `Ca <- (Al<=0.8, ID<=15, K<=0.5, Mg<=0.8, Na<=1.5, Si<=1.5) [RHS<=2]` | #19682, #19683, #19686, #19687, #19689 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21034 `Ca <- (Al<=0.7, ID<=10, K<=0.4, Mg<=1.3, Na<=1) [RHS<=2]` | #19688, #21298 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21004 `Ca <- (Al<=0.8, ID<=15, K<=0, Mg<=1.5, Na<=1.5) [RHS<=2]` | #19692 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21294 `Ca <- (Ba<=1, ID<=15, K<=0.5, Mg<=0.9, Na<=1.4, Si<=1.3) [RHS<=2]` | #19703, #21296, #21299 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21374 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=1) [RHS<=2]` | #19717, #19725, #19734, #19735 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19720 `Ca <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=1.1) [RHS<=2]` | #19723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19732 `Ca <- (Al<=0.1, ID<=15, K<=0.5, Mg<=1.3, Si<=1.3) [RHS<=2]` | #19727, #19730 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20480 `Ca <- (Al<=0.1, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #19733, #20895 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19761 `Ca <- (Al<=1.2, K<=0, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #19865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21534 `Ca <- (Al<=0.8, K<=1.3, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #19777, #19783, #19873, #19874, #20010, #20066, #20201, #20202, #20205, #20283, #20285, #20287, #20291, #20292, #20293, #20300, #20964, #20976, #20977, #21193, #21205 | condizione ridondante × 14; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #21526 `Ca <- (Al<=0.8, K<=0.2, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=2]` | #19778, #19861, #20011, #20301, #20859, #20868 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19779 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19860, #19864, #20211, #21533, #21535 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19781 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19824, #19856, #19859, #19867 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19784, #19986, #20024, #20203, #21206, #21549 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19785 `Ca <- (Al<=0.3, K<=0.4, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #20014, #20061, #20213, #21532, #21550 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21359 `Ca <- (Al<=0.1, Mg<=1.3, Si<=0.3, Type<=1) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20370, #20384, #21207 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19794 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=2]` | #19869, #19971, #20029, #20074, #20076, #20097, #20269, #21211, #21232, #21250 | condizione ridondante × 8; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19805 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.5, Na<=0.4, Si<=0.1) [RHS<=2]` | #20232 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20510 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19811, #20262, #20511, #20522, #20586, #20924, #21101, #21102, #21103, #21106, #21119, #21346, #21347 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19814 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=2]` | #19923, #20198, #20258 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #19831, #20038, #20042, #21229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20714 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19833, #19964, #20053, #20255 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19850 `Ca <- (Al<=0.8, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.1) [RHS<=2]` | #19840, #19841, #19849, #20015, #20206, #20297 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #19842, #20037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20215, #20719 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19855 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #20041, #20043 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19871 `Ca <- (Al<=0.2, K<=1.5, Mg<=1.5, Na<=0.6, Si<=0.2) [RHS<=2]` | #20965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19880 `Ca <- (Al<=0.6, K<=0.5, Mg<=0.9, Na<=0.1, Si<=1.5) [RHS<=2]` | #19905, #19978 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19894 `Ca <- (Al<=0.9, K<=1, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=2]` | #20195 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19896 `Ca <- (Al<=0.8, K<=1, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=2]` | #19898, #20093, #20270, #20304, #20736, #20740 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #20016, #20017, #20032, #20305 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21485 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=1.5) [RHS<=2]` | #19909 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21479 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.6, Si<=0.2) [RHS<=2]` | #19913, #19937, #19995, #21369 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20131 `Ca <- (K<=0.2, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #19922, #19926, #20133, #20135, #20142, #20144, #20282 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20549 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.6) [RHS<=2]` | #19932 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19935 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=1.2, Type<=4) [RHS<=2]` | #19955, #20054 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19951, #19953, #19959, #19984, #20241, #20246, #20251, #21185 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19957 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #19962, #20250 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21317 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #19958, #19963, #20256, #20307 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19968 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1.3, Si<=0.1, Type<=4) [RHS<=2]` | #19969, #19970, #20321 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21428 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #19973, #19974, #19975, #20119, #20185, #20323, #20621, #20625, #20626, #20851, #21356, #21366, #21539, #21545, #21547, #21551 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21150 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20555 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #19989, #21146, #21476 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21475 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #19998, #20688 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20007 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.7) [RHS<=2]` | #20008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20013 `Ca <- (Al<=0.3, Ba<=1, K<=0, Mg<=1.5, Na<=1.3, Si<=0.7) [RHS<=2]` | #20858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20051 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.9, Na<=1.5, Si<=1.4) [RHS<=2]` | #20101, #20102 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20974 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=2]` | #20064, #20862, #20864, #20870, #20874, #20979, #20983 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20090 `Ca <- (Al<=0.9, Ba<=0, K<=0.9, Mg<=0.2, Na<=1.3, Si<=1.4) [RHS<=2]` | #21239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #20110, #20114, #20116, #20395, #20396, #20602, #20779, #21505 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20400 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #20112, #20393 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20132 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #20134, #20137, #20157, #20192, #20193 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20138 `Ca <- (K<=0.8, Mg<=0.4, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #20309, #20594 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21063 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=0) [RHS<=2]` | #20145, #20156 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #20161, #20281, #21110, #21124, #21128, #21130 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20167 `Ca <- (ID<=15, K<=0.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=2]` | #20531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20849 `Ca <- (K<=0, Na<=1.4, Si<=0.5, Type<=0) [RHS<=2]` | #20176 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20894 `Ca <- (Al<=0.3, ID<=2, K<=0.1, Na<=1.5) [RHS<=2]` | #20177, #20645, #20898, #21265 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21264 `Ca <- (ID<=6, K<=0, Na<=1.4, Si<=1) [RHS<=2]` | #20178, #20179, #20947, #20961 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20180 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6, Type<=0) [RHS<=2]` | #20438 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20217 `Ca <- (Al<=1.2, K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.6, Type<=4) [RHS<=2]` | #21245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21107 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20237, #20257, #20308 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20240 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #20242, #20280 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21109 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #20245, #20247, #20277 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21530 `Ca <- (Al<=0.8, K<=0, Mg<=1.5, Si<=0.3, Type<=2) [RHS<=2]` | #20302 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20324 `Ca <- (K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #21523 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #20328, #21070, #21099, #21120, #21121, #21140 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #20347, #20670, #20672, #21319, #21456, #21486 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20359 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #20829, #20830 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20378 `Ca <- (Al<=0.2, K<=0.4, Mg<=1, Si<=0.2) [RHS<=2]` | #20769, #21503 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20411 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #20503, #21334, #21335, #21431, #21432 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21001 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=2]` | #20436, #20437, #20781, #21000, #21002 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20647 `Ca <- (ID<=3, K<=0.6, Mg<=1.3, Na<=1) [RHS<=2]` | #20446, #20805 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20509 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #20926, #21125, #21315 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21273 `Ca <- (ID<=13, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=2]` | #20539 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21290 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=2]` | #20607, #21178, #21309 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #21035, #21094 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21480 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20679, #20684, #21482, #21487 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20718 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.3, Si<=1.5) [RHS<=2]` | #21248 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20778 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #21504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20893 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #20802, #21038, #21172 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20803 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21019, #21166 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20807 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.3, Na<=1) [RHS<=2]` | #21028, #21167 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20855 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Si<=0.7, Type<=2) [RHS<=2]` | #20856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20880 `Ca <- (Al<=0.9, ID<=15, K<=0, Na<=0.2) [RHS<=2]` | #20959 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20918, #21115, #21433 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20934 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #21415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #20936, #21419 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #20944 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21003 `Ca <- (Al<=0.2, ID<=15, K<=0.3, Mg<=1.5, Na<=1) [RHS<=2]` | #21470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21018 `Ca <- (Al<=0.2, ID<=10, K<=0.4, Mg<=1.5, Na<=1) [RHS<=2]` | #21022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21082 `Ca <- (Ba<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.6) [RHS<=2]` | #21079, #21093 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21303 `Ca <- (Ba<=1, ID<=11, K<=0, Mg<=1.5, Na<=1.4, Si<=1.5) [RHS<=2]` | #21308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21364, #21544, #21548 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21567 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21877, #21878, #21880, #21881, #21894, #21895, #21900, #21902, #22442, #22443, #22458, #22545, #22823, #22824, #22833, #22945, #23209, #23256, #23261, #23321, #23322, #23323, #23343, #23396, #23631, #23743, #23754, #23821, #23822 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #21570, #21585, #21721, #21803, #21820, #21848, #22077, #22151, #22223, #22994, #23518, #23519, #23598, #23633, #23758, #23760 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21798 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21573, #21582, #21584, #21621, #21702, #21708, #21839, #21937, #21954, #22107, #22242, #22243, #23055, #23093, #23181, #23185, #23489 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #21628, #21780, #21840, #21853, #22130, #22226, #22233, #22255, #23415 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21583, #21695, #21835, #21841, #21844, #22093, #22131, #22174, #22180, #23420, #23421, #23516, #23593, #23599, #23606 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23122 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #21576, #21679, #21689, #21706, #21790, #21794, #21944, #21966, #21968, #22110, #22112, #22284, #22341, #22366, #22367, #22368, #23053, #23134, #23187, #23278, #23285, #23356, #23364, #23382, #23385, #23443, #23463, #23574, #23688, #23693, #23694, #23713, #23723, #23730, #23731, #23876, #23879, #23880, #23881 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Ca, soglia 1 | #22096 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21577, #21589, #21596, #21655, #21667, #21672, #21673, #22269, #22299, #22300, #22302, #22304, #22336, #23124, #23126, #23271, #23433 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22098 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21579, #21580, #21614, #21658, #21680, #21681, #21683, #21698, #21701, #21736, #21738, #21746, #21759, #21762, #21765, #21776, #21801, #22065, #22078, #22122, #22177, #22205, #22209, #22213, #22235, #22274, #22308, #22312, #22313, #22318, #22324, #22325, #22999, #23007, #23012, #23015, #23024, #23048, #23051, #23082, #23084, #23170, #23175, #23177, #23182, #23280, #23283, #23359, #23432, #23435, #23441, #23446, #23487, #23505, #23607, #23642, #23685, #23691, #23877, #23878 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22119 `Ca <- (ID<=15, K<=0.5, Mg<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #21581, #21849, #21850, #22066, #22087, #22361, #23000, #23372 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21586 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #21653, #21661, #22350, #22351, #22353, #22354, #22355, #22357, #22358, #23366, #23367, #23368, #23370, #23494, #23496, #23497, #23498, #23499, #23508 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23136 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #21587, #21588, #21602, #21627, #21629, #21720, #21939, #23113 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #21590 `Ca <- (Al<=0.4, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #21663, #21664, #21715, #22070, #22142, #22277, #22280, #22303, #22322 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21592 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #21656, #21657, #21662, #21665, #21666, #22270, #22271, #22272, #22333, #22337, #22349 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21613 `Ca <- (Al<=0.5, ID<=15, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21615, #21709, #21749, #21752, #21845, #22068, #22186, #22187, #22190, #22955, #23057, #23067, #23077, #23594 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23125 `Ca <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.1) [RHS<=1]` | #21616, #21617, #21623, #21707, #21766, #22194, #22724, #22725, #22726, #22778, #22932, #22961, #22962, #22963, #22966, #23054, #23148, #23149, #23268, #23798 | condizione ridondante × 20 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21619, #21624, #21625, #21626, #21754, #21806, #21843, #22079, #22975, #22985, #23027, #23079, #23088, #23091, #23597, #23686 | condizione ridondante × 16 |
| RHS=Ca, soglia 1 | #21622 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #22969, #22990, #23031, #23092 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23105 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21630, #21632, #21635, #21637, #21905, #21908, #21919, #21961, #21963, #22343, #23035, #23700, #23701, #23714 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23379 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #21631, #21670, #21916, #21945, #22267, #23697, #23706 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23110 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21634, #21642, #21955, #21958, #22371, #23726, #23729 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23711 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #21639, #21654, #21668, #21915, #21918, #21921, #21946, #21959, #22256, #22273, #22292, #22330, #22348, #23038, #23374, #23728 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21651, #21712, #21718, #21722, #21724, #21725, #21726, #21727, #21728, #21729, #21730, #21781, #22146, #22147, #22148, #22150, #22154, #22155, #22157, #22158, #22160, #22251, #22252, #22253, #22331, #22364, #23157, #23304, #23375, #23416, #23430, #23495, #23646, #23647, #23677, #23678 | condizione ridondante × 32; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #21652 `Ca <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1]` | #21684, #21772, #21774, #21775, #21807, #21808, #21816, #21824, #22080, #22228, #22230, #22231, #22246, #22309, #22317, #22326, #23152, #23493 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #21660, #21675, #21685, #21851, #22279, #23002, #23016 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22108 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #21678, #21696, #21699, #21703, #21737, #21745, #21748, #21760, #21764, #21768, #21777, #22064, #22069, #22081, #22113, #22133, #22199, #22206, #22210, #22214, #22369, #22370, #23001, #23011, #23014, #23023, #23025, #23049, #23052, #23083, #23086, #23171, #23176, #23179, #23183, #23282, #23284, #23360, #23434, #23437, #23445, #23458, #23575, #23608, #23676, #23696, #23882 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21743, #21753, #21755, #21756, #21761, #21763, #21770, #21778, #22183, #22195, #22197, #22198, #22200, #22207, #22211, #22316, #23005, #23006, #23008, #23013, #23028, #23029, #23078, #23080, #23081, #23085, #23616, #23651, #23652 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #21686, #21692, #21716, #21791, #21904, #21965, #21967, #22106, #23026, #23089, #23123, #23180, #23273, #23279, #23286, #23428, #23447, #23465, #23581, #23679, #23684, #23690, #23803 | condizione ridondante × 23 |
| RHS=Ca, soglia 1 | #22301 `Ca <- (Al<=0.2, ID<=8, K<=1.3, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21717, #21719, #21723, #21773, #21779, #21842, #22132, #22153, #22229, #22250 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #21731 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #21831, #22162, #22238 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21739 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #21814, #21815, #21822, #21830, #22063, #22144, #22163, #22225, #22227, #22237, #22239, #22957, #23162, #23163, #23595, #23596, #23602, #23615, #23655, #23672 | a parità di distanza, si tiene la prima nell'ordine del file × 12; condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21740 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1, Na<=1.5, Si<=0.4) [RHS<=1]` | #21747, #22175, #23667 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22091 `Ca <- (Ba<=0, ID<=15, Mg<=1, Na<=0.8, Si<=0.4, Type<=0) [RHS<=1]` | #21741, #21811, #21812, #21813, #21818, #23650, #23673 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22976 `Ca <- (ID<=9, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.9) [RHS<=1]` | #21742, #21771, #21819, #22086, #22178, #22182, #22196, #22222, #22992, #22997 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21769 `Ca <- (Al<=0.6, Ba<=0, ID<=11, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #21834, #22215, #23161 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22041 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.2, Type<=1) [RHS<=1]` | #21785 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21786 `Ca <- (Al<=0.3, Ba<=0, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #21789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22257 `Ca <- (Al<=0.1, Ba<=1, K<=0, Na<=0.1, Si<=0.6) [RHS<=1]` | #21787, #22633 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21922 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=1.5, Si<=0.5) [RHS<=1]` | #21800, #21802, #21938, #22114, #22116, #22143, #22293, #22295, #22320, #23036 | sbilanciata × 5; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21804, #21836, #22166, #23648, #23653, #23654, #23662, #23666 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22115 `Ca <- (ID<=5, K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #21805, #22067, #22123, #22232, #22294, #23164, #23695, #23875 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22082 `Ca <- (Ba<=0, ID<=10, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #21810, #22083, #22208, #22212, #22220 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21821 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22165, #22219, #22221, #23611, #23614, #23656 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21823 `Ca <- (ID<=15, K<=0.3, Mg<=1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #22145, #22176, #23675 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22983 `Ca <- (ID<=2, K<=0.3, Mg<=0.9, Na<=1.4, Si<=1.5) [RHS<=1]` | #21825, #21827, #21829, #22084, #22088, #22089, #22958 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22276 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=1]` | #21852, #22254 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #21873, #22385, #22425, #22487, #22489, #22505, #22536, #22600, #22602, #22603, #22693, #22694, #22722 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #23312 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23262 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #21882, #22374, #23344 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21883 `Ca <- (Al<=0, Ba<=1, K<=0.1, Mg<=1.3, Si<=0.9) [RHS<=1]` | #21886, #21897, #22635, #22707, #22708, #22714, #23192, #23212, #23252, #23339, #23536, #23559 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22609, #22610, #22702, #23327 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #21889, #21981, #21982, #22373, #22418, #22419, #22467, #22468, #22473, #22480, #22613, #22614, #22640, #22647, #22649, #22666, #22709, #22717, #22790, #23194, #23245, #23259, #23335, #23392 | condizione ridondante × 23; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21890 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22005, #22462 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22421 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #21891, #21892, #22003, #22423, #22427, #22617, #22618, #22789, #22791 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #21899, #22439, #22456, #22474, #22706, #23218, #23246 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21901 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=1, Si<=0.3) [RHS<=1]` | #22710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21907 `Ca <- (Al<=0.3, ID<=13, K<=0, Na<=0.6, Si<=0.2) [RHS<=1]` | #22139 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21909 `Ca <- (Al<=0.3, ID<=15, K<=0, Na<=0.2, Si<=1.5) [RHS<=1]` | #22136, #23037 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21923 `Ca <- (Al<=0.3, ID<=3, K<=0, Na<=1.5, Si<=0.9) [RHS<=1]` | #22117, #22127, #22129, #22140, #22249, #22265, #22266, #22296, #22321, #23491, #23492, #23586, #23671 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #23576 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=0.5) [RHS<=1]` | #21941, #22773, #23365, #23720, #23721 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21962, #22345 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21964, #22344 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21969 `Ca <- (Al<=1.2, Ba<=1, K<=0, Mg<=1.5, Na<=0.8, Si<=0.3, Type<=1) [RHS<=1]` | #21970, #21972 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23315 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=1]` | #21971, #22004 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23223 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.4, Si<=0.6) [RHS<=1]` | #21973, #21989, #22660, #23213, #23539 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974, #23553 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22645 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #21975, #22679, #22686 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22024 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=1]` | #21976, #21987, #21997, #22598, #22655, #22700, #23347 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22697 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #21988, #22628, #22642, #22680, #22713 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22515 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #21978, #21979, #22002, #22616, #22625, #22643, #22648, #22650, #22661, #22691, #22698 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #22463 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #21980, #22422, #22508, #22651, #23328, #23329 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21996 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.5, Na<=0.7, Si<=1, Type<=1) [RHS<=1]` | #21983, #21984, #21992 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22668 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #21985, #21986, #22664, #22689 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22433 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #21990, #22676, #22682 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22879 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Na<=0.7, Si<=1.3, Type<=0) [RHS<=1]` | #21994 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22630 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=1]` | #21998, #23330, #23523 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23208 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.5, Si<=1.5) [RHS<=1]` | #21999, #23632 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23210 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=1.1) [RHS<=1]` | #22000 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23333 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.7, Si<=1.1, Type<=2) [RHS<=1]` | #22001 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22937 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #22006, #22428, #22540, #22779, #22886, #22904, #22952, #23198, #23541, #23819 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23200 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22007, #22008, #22718, #22720, #23206, #23214, #23549 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23394 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #22009, #22576, #22850, #22889, #22898, #23412, #23564, #23818, #23861 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22910 `Ca <- (K<=0.1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #22012, #22550, #22581, #23829 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22912 `Ca <- (K<=0.1, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #22013, #22015, #22752, #22819, #22821, #22852, #22856, #22857, #23408, #23534, #23554, #23555, #23834, #23848 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22020 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22579, #22765 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23478 `Ca <- (K<=0, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22023, #22599, #22853, #22854, #23147, #23813, #23871 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22925 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #22040, #22047, #22048, #22055, #22060, #22405, #22894, #23290, #23292, #23296, #23302, #23825, #23858 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22042 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #22386, #22436 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23288 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #22043, #22052 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22044 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #22053, #22744, #22770, #22795, #22897 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22045 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #22736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22118, #22152, #22224, #22310, #22329, #22359, #22360, #22362, #22363, #23154, #23155, #23371, #23376, #23506, #23507, #23649, #23669, #23670, #23873, #23874 | condizione ridondante × 17; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22978 `Ca <- (ID<=7, K<=0.1, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=1]` | #22121, #22124, #22125, #22216, #22977, #23003, #23019, #23020, #23373, #23613, #23687, #23692 | sbilanciata × 6; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22328 `Ca <- (Al<=0.5, ID<=8, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22126, #22247, #22248, #22365, #23609 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23719 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #22128, #22970, #22972 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22138 `Ca <- (Al<=1.5, ID<=8, K<=0, Mg<=1.5, Na<=0.7, Si<=1.5) [RHS<=1]` | #22244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22169 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #22168, #22170, #22217, #23657, #23659, #23661, #23664, #23665 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23004 `Ca <- (ID<=9, K<=0.4, Mg<=1, Na<=0.2, Si<=0.5) [RHS<=1]` | #22191 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23709 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #22261, #22290, #22352, #23500, #23660 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22281 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=1.2, Si<=0.9) [RHS<=1]` | #22298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22291 `Ca <- (Al<=0.2, ID<=10, K<=0, Mg<=1.5, Si<=1.1) [RHS<=1]` | #23490 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22375 `Ca <- (Al<=0.2, K<=1.3, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #23816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22378 `Ca <- (Al<=1.3, K<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22383, #22652, #22675, #22696 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22380 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #22381, #22593, #22596 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22949 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1]` | #22382, #22384, #22391, #22450, #23293 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22398 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #22594, #22638 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832, #23522 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555, #23220 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22407, #22517 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22409, #22424, #22429, #22437, #22438, #22466, #22481, #22486, #22509, #22510, #22512, #22514, #22535, #22619, #22627, #22646, #22695, #23211, #23216, #23217, #23232, #23243 | condizione ridondante × 22 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #22611 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22414 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #23551 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22415 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #22416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22417 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22612, #22887, #23562 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22948 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #22420, #22503, #22531, #22532, #22533, #22534, #22615, #23254, #23860 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22447 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #22434, #22566, #22827 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22435 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22445, #22446, #22449, #22626, #22636, #22712, #22825, #22826, #22829, #23215, #23318, #23320, #23345, #23537 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22942 `Ca <- (Al<=0, K<=0.1, Mg<=1.3, Si<=0.5) [RHS<=1]` | #22441, #22444, #22457, #22459, #22528, #22780, #22822, #22944, #23766 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22597, #22715, #22828, #23219, #23346 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22452, #22637, #22880, #23233, #23547 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22454 `Ca <- (Al<=0.2, K<=1.3, Mg<=0.3, Na<=0.6, Si<=0.2) [RHS<=1]` | #23334 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22526, #22574, #22723, #22907 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22461 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #22493, #22659 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22464 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22469, #22475, #22479, #22498, #22665, #22740, #22878, #23193, #23234, #23235, #23240, #23470 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23231, #23546 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22491, #23544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23857 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #22501, #22699, #22840, #22851, #22890, #22891, #23548, #23565, #23862, #23869, #23870 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23773 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #22516, #22537, #22888, #23251, #23563 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22530 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #23229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23832 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1]` | #22542, #22801, #22804, #22805, #22809, #23524, #23527, #23567, #23846 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22543 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #22565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22544 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #22546, #23851 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22547 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #23389, #23809 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22554 `Ca <- (Al<=0.8, Mg<=1, Na<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #22733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22558 `Ca <- (Al<=0.8, Mg<=1.3, Na<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #22751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23770 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=0.4) [RHS<=1]` | #22567, #22589 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22577 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22716 `Ca <- (Al<=0.3, Ba<=0, K<=0, Mg<=1.5, Na<=1.3, Si<=0.6) [RHS<=1]` | #22595, #22721 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23199 `Ca <- (Al<=0, Ba<=0, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22605 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23248 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.4, Si<=0.7) [RHS<=1]` | #22606, #22701 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22607 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #22634, #22654, #22703 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23222 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=1]` | #22608, #22639, #23560 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22623 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Na<=1.5, Si<=1.4) [RHS<=1]` | #22631, #23331, #23332 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23227 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #22657, #23543 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23226 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #22658 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23771 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22667, #23789 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22672 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=1]` | #22669, #22671 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22674 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.5, Na<=0.2, Si<=1.3) [RHS<=1]` | #22684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22678 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #22704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22688 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=1]` | #23337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23263 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #22719, #22918, #23400, #23474, #23755 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22727 `Ca <- (K<=0, Mg<=1.1, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22730, #22743, #22903 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22766 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22728, #22729, #22741, #22771, #22772, #22873, #22877, #22882, #22895, #22899, #22901, #22902 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22732 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22734 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22788 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22738 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22768, #22876, #22896 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22754 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #22739, #22764, #22881 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22742 `Ca <- (K<=0.1, Mg<=0.4, Na<=1.3, Si<=1.3, Type<=0) [RHS<=1]` | #22900 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22858, #22884, #22911, #23863, #23865 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22870 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22792, #22794, #22845, #22871, #22872, #22874, #22892 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23572 `Ca <- (ID<=2, K<=0, Na<=1.4, Si<=1.5) [RHS<=1]` | #22774 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22793 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22785, #22866 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23472 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #22786, #22813, #22814, #22815, #23532 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22787 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.3, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22820, #22847, #23535, #23550 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23397 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #22796, #22799, #22800, #22807, #22808, #22838, #23406, #23407, #23411, #23530, #23542, #23823, #23826, #23837, #23844, #23845, #23855, #23856 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23404 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #22797, #22802, #22806, #23405, #23525, #23528, #23835, #23840, #23841 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22811 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=0.8, Si<=0.8, Type<=0) [RHS<=1]` | #22830, #22831, #22843, #22861, #22885, #23517, #23552 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22812 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #22836, #23531 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22863, #22864, #23520 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837, #23538 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22846 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22841, #23545 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22893 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #23566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #23867 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22917 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #23473, #23475 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22965 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #23050, #23060, #23267, #23799 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22974 `Ca <- (ID<=10, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22986, #23030 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22979 `Ca <- (ID<=7, K<=0, Mg<=1.5, Na<=1.3, Si<=1.5) [RHS<=1]` | #23018, #23610 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #23190 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23191 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=1]` | #23742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #23221, #23244 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #23230, #23749 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23812 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=1]` | #23313 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23314 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.5, Si<=0.6, Type<=1) [RHS<=1]` | #23349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23319 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #23540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23325 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1, Si<=0.8, Type<=3) [RHS<=1]` | #23326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23362 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #23702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23363 `Ca <- (ID<=1, K<=0, Si<=1.1, Type<=0) [RHS<=1]` | #23708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23384 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #23722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23395 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #23401, #23820, #23853 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23409 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23828, #23868 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23852 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #23410, #23854 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #23471 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23501 `Ca <- (Al<=0.1, Ba<=1, ID<=15, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1]` | #23502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23736 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23627, #23628, #23737, #23738 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23741 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #23629 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24083 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #24400, #24489 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24447 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #24133, #24134, #24135, #24141, #24142, #24157, #24158, #24211, #24212, #24214, #24217, #24221, #24225, #24226, #24228, #24268, #24321, #24329, #24500 | condizione ridondante × 19 |
| RHS=Ca, soglia 0 | #24404 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #24139, #24343, #24347, #24357, #24377, #24412, #24415, #24431, #24434 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #24140 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0]` | #24147, #24149, #24150, #24322, #24323, #24342, #24345 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 0 | #24452 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #24235 | condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #24507 `Ba <- (RI<=1.5) [RHS<=3]` | #24502, #24503, #24504, #24505, #24506, #24508, #24510 | sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24512 `Ba <- (Al<=1.3, ID<=15, Na<=0.4) [RHS<=2]` | #24511, #24841 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24546, #24564 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24514, #24559, #24658, #24867, #24917 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24951 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #24515, #24541, #24730 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24548, #24598, #24642, #24856 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24897 `Ba <- (Al<=0.1, K<=0.3, Na<=1.5) [RHS<=2]` | #24523, #24524, #24525, #24529, #24530, #24531, #24533, #24534, #24573, #24627, #24635, #24678, #24690, #24691, #24706, #24712, #24731, #24740, #24789, #24790, #24819, #24837, #24843, #24848, #24868, #24870, #24885, #24886, #24887, #24893, #24898, #24908, #24910, #24911, #24931, #24934, #24958 | condizione ridondante × 27; sbilanciata × 10 |
| RHS=Ba, soglia 2 | #24808 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=2]` | #24532, #24601, #24603, #24606, #24787, #24817, #24820 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24891, #24954 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24901 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #24538, #24689 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24932 `Ba <- (Al<=0.1, Ca<=4, Type<=0) [RHS<=2]` | #24540, #24637 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24542 `Ba <- (Al<=0, Na<=1.5, Type<=1) [RHS<=2]` | #24543, #24547, #24565, #24636, #24643, #24680, #24704, #24732, #24739, #24857, #24888, #24909, #24930, #24933 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24544, #24640, #24641, #24902, #24905, #24918 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24907 `Ba <- (Al<=1.2, Ca<=3, Mg<=1.5, Na<=0.5) [RHS<=2]` | #24549, #24613, #24692, #24697, #24833, #24912 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24550 `Ba <- (Ca<=3, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #24679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24551, #24556, #24681, #24718, #24781 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24552, #24588, #24629, #24698, #24711, #24766, #24776, #24828, #24829, #24831, #24836, #24876, #24879, #24881, #24882, #24959 | condizione ridondante × 16 |
| RHS=Ba, soglia 2 | #24865 `Ba <- (Ca<=2, Na<=0.6, Si<=1.5, Type<=4) [RHS<=2]` | #24553, #24561, #24574, #24587, #24595, #24669, #24688, #24694, #24717, #24775, #24780, #24825, #24913 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24554 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #24563, #24724, #24942, #24946 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24947 `Ba <- (Ca<=3, K<=0.4, Si<=0.5) [RHS<=2]` | #24557, #24558, #24849 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24752 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24846 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.5) [RHS<=2]` | #24567, #24674, #24701, #24705, #24741, #24745, #24746, #24748 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24578 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.7, Type<=4) [RHS<=2]` | #24568, #24590, #24664 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24801 `Ba <- (K<=0.4, Si<=1.3, Type<=1) [RHS<=2]` | #24569, #24608, #24639, #24645, #24647, #24656, #24675, #24683, #24703, #24710, #24714, #24769, #24773, #24799, #24800, #24832, #24853, #24862, #24916, #24921, #24922, #24945 | condizione ridondante × 15; sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24860 `Ba <- (Al<=0.5, Ca<=2, Si<=1.5, Type<=3) [RHS<=2]` | #24570, #24572, #24581, #24584, #24585, #24791, #24794 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24571 `Ba <- (Al<=0.5, K<=1.3, Na<=1, Si<=0.5, Type<=3) [RHS<=2]` | #24670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24607, #24661 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24577, #24592, #24700, #24715, #24770, #24772, #24855, #24915 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24847 `Ba <- (Al<=0.2, Ca<=1, K<=0.7, Si<=1.5) [RHS<=2]` | #24579, #24612, #24616, #24662, #24792, #24861 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24589, #24793, #24795, #24796 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24582 `Ba <- (Al<=0.3, K<=1.3, Na<=0.8, Si<=1.5, Type<=4) [RHS<=2]` | #24583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24586, #24695, #24779, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24759 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #24591, #24600, #24665, #24668, #24707, #24709, #24757, #24762, #24854, #24859 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24593 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #24666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24667, #24676 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24596, #24597, #24609, #24771, #24777, #24919 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24760 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #24599, #24673 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24611 `Ba <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=2]` | #24602, #24774, #24786 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24605, #24693, #24696 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24725 `Ba <- (Ca<=3, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24610, #24638, #24644, #24782, #24798, #24803, #24920 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24834 `Ba <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.5) [RHS<=2]` | #24614, #24631, #24864, #24875 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24649, #24671, #24742 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24620 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #24650, #24672, #24761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24754 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #24622, #24751, #24753 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24628, #24654, #24783, #24827 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24830 `Ba <- (K<=0.8, Mg<=1.5, Na<=1.4, Si<=1.5) [RHS<=2]` | #24630, #24677, #24716, #24765, #24767, #24784, #24873, #24878, #24880 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24632 `Ba <- (Ca<=1, ID<=15, Si<=1.5) [RHS<=2]` | #24633, #24713, #24736, #24923 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24646 `Ba <- (Al<=1, K<=0.8, Mg<=1.5, Si<=0.6) [RHS<=2]` | #24702, #24708, #24768, #24826, #24874 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24863, #24937 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24657 `Ba <- (K<=0.6, Na<=1.5, Si<=0.5) [RHS<=2]` | #24948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24928 `Ba <- (Al<=0.2, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #24682, #24904 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24815 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #24723 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24763, #24842, #24884, #24892, #24926 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24738, #24749, #24750, #24844 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24852 `Ba <- (Ca<=3, ID<=15, K<=0.1) [RHS<=2]` | #24785, #24818, #24840, #24924 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24824 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24812 `Ba <- (Al<=0.8, ID<=15, Si<=1.5) [RHS<=2]` | #24811, #24943 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24900 `Ba <- (Al<=0.4, K<=0.1, Na<=1.5) [RHS<=2]` | #24889, #24890 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24903 `Ba <- (Al<=0.2, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #24929, #24935 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25109, #25110, #25150, #25242, #25482, #25497, #25612, #25615, #25680, #25712 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25713, #25740, #25802 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24965 `Ba <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1]` | #25537, #25539, #25556, #25745, #25922, #25923 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25816 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #25084, #25226 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24967, #24997, #25023, #25076, #25077, #25082, #25085, #25125, #25126, #25127, #25516, #25517, #25600, #25603, #25636, #25720, #25725, #25726, #25728, #25788 | condizione ridondante × 20 |
| RHS=Ba, soglia 1 | #25048 `Ba <- (Al<=0.1, Ca<=1, K<=0.3, Mg<=0.7, Na<=1.5) [RHS<=1]` | #24968, #25011 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #24970, #25099, #25100, #25565, #25690 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25481 `Ba <- (Al<=0.4, ID<=11, Na<=0.4, Si<=1.4) [RHS<=1]` | #24971, #25007, #25060, #25107, #25239, #25483, #25878, #25881 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25111 `Ba <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24972, #25069, #25245, #25479, #25487, #25699, #25887 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25478 `Ba <- (Al<=0.4, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #24973, #25061, #25063, #25141 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25491 `Ba <- (Al<=0.8, ID<=7, Na<=0.4, Si<=1.3) [RHS<=1]` | #24974, #25103, #25116, #25248, #25250, #25488 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #24991 `Ba <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24975, #24996, #25113, #25489 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24976, #24978, #24979, #24980, #25294 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #24986, #25275, #25288, #25289, #25314, #25331, #25374, #25375, #25376, #25576, #25577, #25606, #25607, #25683, #25734, #25836, #25911, #25913 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #24983 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #25377, #25605 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #24990, #25068, #25249, #25262, #25291, #25490, #25493, #25544, #25554, #25776 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25696 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25545 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #24993, #25134, #25422, #25543, #25566, #25688, #25693, #25698, #25885 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #24994 `Ba <- (Ca<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=1]` | #25135 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25741 `Ba <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #24995 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25184 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #24998, #25001, #25002, #25013, #25014, #25120, #25206, #25207, #25211, #25270, #25271, #25336, #25337, #25344, #25407, #25409, #25435, #25440, #25450, #25561, #25593, #25633, #25634, #25662, #25664, #25672, #25723, #25758, #25759, #25764, #25767, #25768, #25769, #25773, #25822, #25823, #25844, #25846, #25856 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25594 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #24999, #25057, #25199, #25200, #25201, #25205, #25208, #25213, #25214, #25215, #25216, #25219, #25221, #25222, #25223, #25333, #25334, #25338, #25348, #25349, #25359, #25361, #25395, #25396, #25398, #25399, #25400, #25401, #25402, #25403, #25404, #25405, #25406, #25410, #25412, #25415, #25416, #25430, #25438, #25439, #25521, #25563, #25564, #25597, #25651, #25655, #25656, #25657, #25658, #25659, #25660, #25667, #25670, #25671, #25674, #25731, #25732, #25765, #25770, #25771, #25772, #25779, #25780, #25785, #25794, #25848, #25892, #25893, #25894, #25895 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #25000, #25033, #25036, #25123, #25196, #25197, #25198, #25203, #25209, #25210, #25212, #25218, #25220, #25224, #25317, #25318, #25319, #25332, #25339, #25340, #25341, #25342, #25343, #25345, #25346, #25347, #25350, #25351, #25352, #25353, #25355, #25356, #25360, #25362, #25363, #25364, #25380, #25381, #25382, #25383, #25384, #25385, #25386, #25387, #25388, #25389, #25390, #25391, #25392, #25393, #25394, #25397, #25408, #25411, #25413, #25414, #25429, #25431, #25434, #25436, #25437, #25441, #25449, #25451, #25518, #25519, #25520, #25522, #25526, #25562, #25595, #25623, #25637, #25638, #25639, #25640, #25641, #25642, #25643, #25644, #25645, #25646, #25647, #25648, #25649, #25650, #25652, #25653, #25654, #25663, #25665, #25666, #25668, #25669, #25673, #25766, #25778, #25783, #25789, #25790, #25791, #25813 | condizione ridondante × 99; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25003, #25421, #25455, #25456, #25457, #25460, #25540, #25541, #25557, #25619, #25620, #25681, #25717, #25749, #25796, #25860, #25861, #25862 | condizione ridondante × 14; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25004, #25149, #25369, #25458, #25510, #25513, #25714, #25854, #25857, #25858, #25863, #25874, #25884 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25005, #25368, #25864 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25006, #25008, #25009, #25530, #25542, #25614, #25616, #25618, #25678, #25692, #25697 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #25105 `Ba <- (Al<=0.4, ID<=15, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25420, #25687, #25691, #25695 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #25012, #25269 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25175, #25308 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25018 `Ba <- (Al<=0, Na<=0.4, Type<=0) [RHS<=1]` | #25194, #25298, #25446, #25591, #25631, #25721, #25762, #25845 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25020, #25817, #25820, #25832, #25926 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25625, #25724, #25730 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25185 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #25022, #25024, #25096, #25733, #25774, #25825, #25827 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25133, #25686 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25026 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #25428 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25027 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25130, #25131, #25132, #25138, #25139, #25140, #25426, #25427, #25685, #25839 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25889 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #25028, #25050, #25161, #25527, #25795, #25897 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25444 `Ba <- (Al<=0.7, Ca<=1, Mg<=1.5, Si<=0.4) [RHS<=1]` | #25030, #25315 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25635 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25044, #25124, #25417, #25462, #25525, #25581, #25661, #25786, #25902, #25939, #25940 | condizione ridondante × 12 |
| RHS=Ba, soglia 1 | #25034 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #25037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25448 `Ba <- (Al<=0.7, Ca<=1, Mg<=0.7, Si<=0.9) [RHS<=1]` | #25035, #25042, #25043, #25320, #25321, #25814 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25039, #25041, #25142, #25143, #25144, #25274, #25279, #25282, #25284, #25285, #25290, #25302, #25309, #25466, #25604, #25609, #25927, #25929, #25931, #25932, #25933, #25941, #25943 | condizione ridondante × 23 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25040, #25227, #25461, #25833 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25078, #25081, #25225, #25354, #25582, #25587, #25589, #25793 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25051 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #25052, #25335, #25523, #25574 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25053, #25056, #25324, #25465, #25573, #25752, #25753, #25754, #25918, #25938 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25054 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25086, #25091, #25092, #25160, #25162, #25524, #25583 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25055 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #25575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25470 `Ba <- (Al<=0.7, ID<=9, Na<=0.4, Si<=1) [RHS<=1]` | #25059, #25102, #25233, #25234, #25468, #25471, #25476, #25492, #25569, #25689, #25775, #25877 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25062, #25263, #25475, #25532 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25064, #25236, #25472, #25502, #25506, #25871 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25065, #25067, #25128, #25136, #25154, #25424, #25808, #25809, #25873, #25876 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25875 `Ba <- (Al<=0.6, ID<=10, K<=1.3, Si<=0.9) [RHS<=1]` | #25066, #25473, #25868, #25872 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25070, #25152, #25261, #25505, #25531, #25804, #25869, #25870 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25797 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #25071, #25865 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25286 `Ba <- (K<=1.2, Mg<=0.3, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #25072, #25280, #25287, #25304, #25305, #25306, #25930, #25935, #25936, #25937 | sbilanciata × 6; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073, #25188, #25190, #25584 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25074 `Ba <- (Al<=1, K<=1.3, Na<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #25230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25087, #25093, #25166, #25176, #25810, #25898, #25901 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25180 `Ba <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=1.3, Si<=0.1) [RHS<=1]` | #25088, #25089, #25167, #25168, #25169, #25433, #25903, #25904 | sbilanciata × 8 |
| RHS=Ba, soglia 1 | #25548 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #25090, #25172, #25326, #25464, #25585 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25253, #25467, #25500, #25705, #25837, #25849 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25101, #25112, #25151, #25257, #25469, #25494, #25496, #25498, #25610, #25886, #25924 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25114 `Ba <- (Al<=0.6, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=1]` | #25118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25115 `Ba <- (Al<=0.6, ID<=6, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25888 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25803 `Ba <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #25117, #25244, #25700 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25146 `Ba <- (Al<=0.4, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #25148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25155, #25156, #25246, #25268, #25501, #25514, #25805 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25739 `Ba <- (Ca<=1, ID<=15, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #25157, #25715, #25716 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25853 `Ba <- (Al<=0.6, ID<=10, Mg<=0.3, Si<=0.3) [RHS<=1]` | #25158 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25164 `Ba <- (Al<=1.1, K<=0, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #25165, #25177 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25826 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25191 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25192 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #25418 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25229, #25231 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25313 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25232, #25818 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25259 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.5) [RHS<=1]` | #25235, #25252, #25371, #25373, #25504, #25570, #25629 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25484 `Ba <- (Al<=0.2, ID<=15, Na<=0.3, Si<=1.4) [RHS<=1]` | #25240, #25613 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25241 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=1.5) [RHS<=1]` | #25679, #25882 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25247, #25370, #25372, #25529 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25515 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #25251 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25258 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=1.5) [RHS<=1]` | #25254, #25567, #25807, #25879, #25880 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25480, #25486, #25707 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25256 `Ba <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.4) [RHS<=1]` | #25883 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #25264, #25292, #25423, #25538, #25555, #25617, #25694, #25806 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25272 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25281, #25311, #25828 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25942 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25278 `Ba <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25303, #25934 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25477 `Ba <- (Al<=0.7, ID<=15, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25704 `Ba <- (Al<=0.8, ID<=15, Si<=0.1) [RHS<=1]` | #25295, #25558 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25787 `Ba <- (Ca<=2, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25815 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25792 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #25357, #25358, #25365, #25419, #25675 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25528 `Ba <- (Al<=0.6, ID<=15, K<=0, Type<=0) [RHS<=1]` | #25366 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25459 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #25867 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25474 `Ba <- (Al<=0.8, ID<=7, Na<=0.6, Si<=0.3) [RHS<=1]` | #25568 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25503, #25706, #25852 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25627 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #25702 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25701 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25763 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1.5) [RHS<=1]` | #25819, #25821 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25800 `Ba <- (Al<=0.4, Ca<=1, ID<=15, Si<=1.5, Type<=0) [RHS<=1]` | #25801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25928 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25838 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #25851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #25948, #25950, #25967, #26121, #26178, #26254 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25949, #26237, #26242 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26183 `Ba <- (Al<=0.3, ID<=2, K<=1.3, Si<=0.1) [RHS<=0]` | #25951, #26054, #26055, #26057, #26058, #26061, #26159, #26249, #26264 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26250 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #25952, #26034, #26105 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25953 `Ba <- (Al<=0.2, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #26026, #26027, #26030, #26032, #26040, #26059, #26099, #26100, #26106, #26157, #26231 | a parità di distanza, si tiene la prima nell'ordine del file × 7; sbilanciata × 4 |
| RHS=Ba, soglia 0 | #25961 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #25971, #25975, #25979, #25987, #26019, #26025, #26031, #26042, #26043, #26049, #26069, #26072, #26073, #26075, #26077, #26080, #26081, #26086, #26088, #26096, #26125, #26149, #26151, #26180, #26181, #26191, #26196, #26198, #26252, #26268 | condizione ridondante × 30 |
| RHS=Ba, soglia 0 | #25992 `Ba <- (Al<=0.1, ID<=8, K<=0, Na<=1.3) [RHS<=0]` | #25965, #25993, #25997, #26002, #26046, #26047, #26050, #26128, #26145, #26176, #26182, #26219, #26271 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #26004 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #25966, #26010, #26071, #26117, #26126, #26130, #26260, #26269 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25972 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #26076, #26197, #26206 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26012 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #26174 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26028 `Ba <- (Al<=0.3, ID<=6, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #26029, #26060, #26102, #26103, #26158, #26232 | sbilanciata × 6 |
| RHS=Ba, soglia 0 | #26033 `Ba <- (Al<=0.2, ID<=3, K<=0, Na<=0.8, Si<=0.8) [RHS<=0]` | #26062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26048 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.4, Type<=0) [RHS<=0]` | #26127, #26267 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26262 `Ba <- (Al<=0.1, Ca<=1, ID<=14, Si<=0.1) [RHS<=0]` | #26068, #26101, #26160 | condizione ridondante × 3 |
| RHS=Fe, soglia 1 | #26275 `Fe <- (Ca<=15) [RHS<=1]` | #26274, #26276, #26277, #26278, #26279, #26281 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26441 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26300 `Fe <- (Mg<=1.5, Si<=0.1, Type<=2) [RHS<=0]` | #26562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26301 `Fe <- (Mg<=1.5, Si<=0.4, Type<=0) [RHS<=0]` | #26563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26340 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #26304, #26311, #26346, #26348, #26367, #26370, #26459, #26460, #26462, #26471, #26502, #26512, #26513, #26515, #26518, #26551, #26556, #26557, #26614 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26500 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #26305, #26347, #26456, #26461, #26516, #26553, #26555, #26613 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26306 `Fe <- (ID<=1, Na<=0.4) [RHS<=0]` | #26467, #26495 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26312 `Fe <- (ID<=15, K<=0.7, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #26318, #26319, #26323, #26344, #26374, #26540, #26595 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26321, #26503, #26504 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26478 `Fe <- (K<=0, Na<=0.1) [RHS<=0]` | #26322 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26444 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #26336, #26468, #26473, #26483, #26567, #26569, #26596 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26343, #26373, #26376, #26436, #26474, #26505, #26506, #26507, #26539, #26560, #26564, #26565, #26568, #26572 | condizione ridondante × 14 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26345, #26364, #26365, #26548, #26549 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26368 `Fe <- (Ca<=2, ID<=9, Na<=1.1, Si<=0.5) [RHS<=0]` | #26451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26372 `Fe <- (Ca<=2, ID<=13, Si<=0.1) [RHS<=0]` | #26499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26391 `Fe <- (ID<=7, Mg<=1.5, Type<=0) [RHS<=0]` | #26496, #26498 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #26587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26398 `Fe <- (K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #26399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #26588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26497 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #26437 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26438 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26541 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26552 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26493 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #26476, #26511, #26542, #26543, #26544, #26545, #26603, #26605 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26481, #26566, #26571, #26597 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26494 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #26501, #26514, #26517, #26602, #26609 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26522 `Fe <- (ID<=5, K<=1.5, Na<=0.3) [RHS<=0]` | #26604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26610 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #26554 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #26621 `Type <- (Ca<=15) [RHS<=6]` | #26619, #26620, #26622, #26623, #26624, #26625, #26626 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #26633 `Type <- (Mg<=0.2, Na<=0) [RHS<=5]` | #26627, #26629, #26635, #26638, #26644 | condizione ridondante × 5 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26637, #26639, #26640, #26642, #26643, #26645 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636, #26646 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26649, #26652, #26658, #26661 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #26654 `Type <- (Ca<=0, Mg<=0.4, Na<=0) [RHS<=4]` | #26659, #26662, #26665 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 3 | #26671 `Type <- (Ba<=0, Mg<=0, Na<=0) [RHS<=3]` | #26667 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26674 `Type <- (Al<=0.5, ID<=15, Na<=0.3) [RHS<=2]` | #26768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26676 `Type <- (Al<=0.5, Ca<=0, ID<=15) [RHS<=2]` | #26707, #26767 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26682 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #26677, #26678, #26691, #26696, #26700, #26701, #26712, #26713, #26715, #26725, #26727, #26728, #26730, #26732, #26735, #26747, #26760, #26766, #26769, #26770, #26772 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26745, #26749, #26750 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 2 | #26708 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #26753 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26765 `Type <- (ID<=15, Mg<=1.1) [RHS<=2]` | #26726, #26764 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #26774, #26775, #26780, #26838, #26845, #26884, #26898, #26899, #26921, #26939, #26943, #26957, #26961, #26963, #26968, #26971, #26983, #26995, #27006, #27018, #27033, #27075, #27098 | condizione ridondante × 22; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26776, #26800, #26806, #26812, #26820, #26830, #26853, #26859, #26924, #26965, #26981, #27000, #27007, #27072, #27085, #27086, #27099 | condizione ridondante × 12; sbilanciata × 5 |
| RHS=Type, soglia 1 | #26966 `Type <- (ID<=8, K<=1.3, Na<=0.3) [RHS<=1]` | #26777, #26778, #26972, #26982, #27073, #27074, #27089 | sbilanciata × 7 |
| RHS=Type, soglia 1 | #26798 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #26779, #26883, #26913, #26922, #26923, #26964, #26980, #27048, #27071, #27088 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #26861, #26893, #26904, #27038, #27060, #27082, #27084 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26784 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #26864, #27083 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26788 `Type <- (Al<=1.5, ID<=13, Na<=0) [RHS<=1]` | #26973, #26984 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26789, #26815, #26837, #26844, #26858, #26880, #26911, #26920, #26935, #26941, #26947, #26948, #27016 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26949 `Type <- (ID<=15, Mg<=1.1, Si<=1.4) [RHS<=1]` | #26790, #26813, #26832, #26843, #26855, #26881, #26929, #26933, #26942, #26954, #27012, #27015, #27026 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Type, soglia 1 | #26927 `Type <- (Al<=0.5, ID<=14, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26791, #26792, #26805, #27020 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #27105 `Type <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.6) [RHS<=1]` | #26793, #26871, #26926, #26928, #26987, #27027, #27061 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794, #26819 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26945 `Type <- (ID<=14, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26795, #26802, #26826, #26827, #26828, #26876, #26877, #26882, #26919, #26950, #27011, #27045 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27030 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26796, #26803, #26932, #27021 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26797 `Type <- (ID<=1, Si<=1.4) [RHS<=1]` | #26804, #26850, #26885, #26912, #27050 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 1 | #26851 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #26799, #26814, #26848, #26852, #26875, #26937, #26938, #26951, #26959, #26974, #26977, #26994, #27001, #27010, #27013, #27014, #27022, #27024, #27056, #27076, #27101, #27111 | condizione ridondante × 22 |
| RHS=Type, soglia 1 | #26823 `Type <- (ID<=15, Mg<=1.5, Na<=0.1, Si<=1.5) [RHS<=1]` | #26807, #26834, #26854, #26934 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26808 `Type <- (Ca<=1, ID<=13, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26809, #26833, #27046 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26822 `Type <- (ID<=13, Mg<=1.5, Na<=0.2, Si<=1.4) [RHS<=1]` | #26810, #26817, #26831, #26856, #26931 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26847, #26857, #26936 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26818, #26900, #26905, #26944, #26975, #26997, #27003, #27005, #27029, #27040, #27079, #27081, #27087, #27092, #27102, #27108 | condizione ridondante × 12; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26825, #26872, #26892, #26988, #26991, #26992 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26829 `Type <- (ID<=15, K<=0, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26835, #26879, #26896, #26916, #26958, #26970, #27031, #27039, #27043 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26901, #26902 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26849, #26895, #27042, #27063 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26960 `Type <- (Al<=0, Ca<=1, ID<=15) [RHS<=1]` | #26860, #26870, #26986, #27017, #27110 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26865 `Type <- (Al<=0.2, ID<=13, K<=0, Na<=0.7) [RHS<=1]` | #27037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26868 `Type <- (ID<=5, Na<=0.1) [RHS<=1]` | #27090 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27109 `Type <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.4) [RHS<=1]` | #26873, #26887, #26993 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26915 `Type <- (Fe<=0, ID<=15, K<=0.1, Mg<=1.3) [RHS<=1]` | #26874, #26914, #27019 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27058 `Type <- (Al<=0.1, Ca<=2, ID<=15, Na<=0.3) [RHS<=1]` | #26888 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26889 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #26891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26890, #26930, #26989 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27106 `Type <- (Al<=0.4, Ca<=2, ID<=13, Si<=0.4) [RHS<=1]` | #26894 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #26897, #26990, #27034, #27103 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908, #26917, #26918, #27023, #27025, #27067, #27069, #27070 | condizione ridondante × 9 |
| RHS=Type, soglia 1 | #26925 `Type <- (Al<=0.1, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=1]` | #27064, #27104 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26996 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #27004, #27080 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27152, #27253, #27278, #27313, #27316, #27321, #27325, #27336, #27346, #27392, #27402, #27410, #27423, #27436 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Type, soglia 0 | #27114 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #27279, #27315, #27437 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27119, #27281, #27317, #27320, #27326, #27412, #27415, #27438, #27441 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Type, soglia 0 | #27117 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #27318, #27413, #27439 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27434 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #27120, #27123, #27242 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27121 `Type <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #27287 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27127, #27140, #27157, #27268 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27131 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27139, #27156, #27271, #27273 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27257 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #27133, #27141, #27147, #27148, #27158, #27159, #27165, #27256, #27269, #27276, #27280, #27311, #27391, #27428, #27430, #27431 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27134 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27142, #27160, #27274 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27149 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #27186, #27187, #27307, #27309, #27387, #27388, #27389 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27153 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.4) [RHS<=0]` | #27254, #27425, #27427 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27409 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #27154, #27228 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27155 `Type <- (ID<=5, K<=0, Mg<=0.1, Na<=1.4) [RHS<=0]` | #27255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27424 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #27227 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27267 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27314 `Type <- (ID<=2, K<=0, Na<=1.4) [RHS<=0]` | #27335, #27429 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27338 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #27349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 24501 | `Ba <- (Mg<=1.5) [RHS<=3]` | 367 |
| 24510 | `Ba <- (Type<=15) [RHS<=3]` | 627 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 58.17%; il minimo è 58.17%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 16275 regole riduce il termine quadratico di circa **2.8 volte** ((27445/16275)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 12724 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_2/soglia_15/rfd_potate_glass_22_2_soglia_15.csv`
