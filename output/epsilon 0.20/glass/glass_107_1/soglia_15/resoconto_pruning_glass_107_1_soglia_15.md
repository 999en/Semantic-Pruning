# Potatura semantica delle RFD — glass_107_1, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_107_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 12961 |
| RFD rimosse | 14484 |
| Riduzione | 52.8% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 12961 |
| Cluster con più di una RFD | 3985 |
| Cluster da una sola RFD | 8976 |
| RFD con donor set vuoto (non fuse) | 6975 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.48x |

## Lettura del risultato

La riduzione è 52.8% (14484 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 3985 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=7. Cluster di 11 regole; rappresentante scelta: #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16542 | `Ca <- (Al<=0.8, Na<=1.5, Si<=1.5) [RHS<=7]` | 3 | 584 | 1.2605 | 0.1472 | sbilanciata (somma distanze 1.2605 contro 0.7692) |
| 16613 | `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | 3 | 787 | 0.7692 | 0.0000 | **rappresentante** |
| 16614 | `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Si<=1.5) [RHS<=7]` | 4 | 713 | 0.7454 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #16614 ha 4 attributi LHS contro 3 di #16613, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.6. Cluster di 51 regole; rappresentante scelta: #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 14336 | `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | 3 | 5 | 0.0000 | 0.0000 | **rappresentante** |
| 15264 | `K <- (Ca<=2, Si<=0, Type<=1) [RHS<=0.6]` | 3 | 5 | 3.4000 | 0.0000 | sbilanciata (somma distanze 3.4000 contro 0.0000) |
| 15265 | `K <- (Ca<=1, Si<=0, Type<=3) [RHS<=0.6]` | 3 | 5 | 3.4000 | 0.0000 | sbilanciata (somma distanze 3.4000 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #14336 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #15264 (3.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #14 `Na <- (Ba<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #12, #53, #105, #349, #352 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #310 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #207 `Na <- (Al<=0.7, Ca<=0, Mg<=0, Si<=0.9) [RHS<=1.5]` | #18, #93, #122, #186, #188, #190, #192, #234, #306 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #209 `Na <- (Al<=0.7, Ca<=0, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #19, #21, #27, #35, #37, #59, #62, #64, #69, #70, #72, #76, #77, #78, #81, #84, #85, #86, #90, #91, #92, #97, #116, #117, #118, #119, #120, #121, #125, #126, #127, #128, #129, #187, #189, #191, #233, #235, #361 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #236 `Na <- (Al<=0, Ca<=3, Mg<=0.1, Type<=1) [RHS<=1.5]` | #22, #374 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #23 `Na <- (Al<=0, Ca<=4, K<=0.2, Mg<=1.5, Type<=1) [RHS<=1.5]` | #379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #377 `Na <- (Al<=0.2, K<=0, Mg<=1.5, Si<=1.1, Type<=0) [RHS<=1.5]` | #24, #25, #26, #108, #110, #375 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #28, #196, #197, #382 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #239 `Na <- (Al<=0, Ca<=1, Mg<=0.7, Type<=0) [RHS<=1.5]` | #32, #38 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #321 `Na <- (Al<=0, Mg<=0.7, Si<=1.5, Type<=0) [RHS<=1.5]` | #33, #380 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #34 `Na <- (Al<=0, Ca<=4, K<=0.3, Mg<=1, Type<=1) [RHS<=1.5]` | #381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #364 `Na <- (Ca<=1, K<=0, Mg<=0.2, Type<=1) [RHS<=1.5]` | #36, #88, #94 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #250 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.5]` | #39 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #167 `Na <- (Al<=0.9, Ca<=1, ID<=15, Mg<=0.3, Si<=0.7) [RHS<=1.5]` | #40, #42, #44, #136, #138, #140, #177, #199, #249 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #137, #264, #266, #358, #370 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #247 `Na <- (Ca<=1, ID<=13, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.5]` | #43 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #46, #178, #256, #258, #259, #286 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #141 `Na <- (Al<=0.9, Ca<=1, ID<=9, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.5]` | #51 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #373 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #222 `Na <- (ID<=1, K<=0, Si<=1.1) [RHS<=1.5]` | #55, #83, #300 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #56 `Na <- (Al<=0.4, Ca<=0, Mg<=0.7, Si<=1, Type<=1) [RHS<=1.5]` | #75, #123, #304, #307 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #57 `Na <- (Al<=0.3, Ca<=0, Mg<=1, Si<=1, Type<=1) [RHS<=1.5]` | #65, #66, #67, #106, #130, #305, #309, #365, #367, #368 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #216 `Na <- (Ca<=0, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #58, #60, #107, #208, #303 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #320 `Na <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #61 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #71 `Na <- (Al<=0.4, Ca<=2, Mg<=0.7, Si<=0.4, Type<=0) [RHS<=1.5]` | #68, #114, #115 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #89, #147, #308 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #96, #98 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #100, #265, #267, #372 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #101, #166, #214, #242, #291 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #102 `Na <- (Al<=0.9, ID<=15, K<=0.2, Mg<=1.4, Si<=0.2) [RHS<=1.5]` | #157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #103, #131, #348 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #302 `Na <- (Al<=0.9, Ca<=0, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #109, #124 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #113 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #152 `Na <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0.3, Si<=0.9) [RHS<=1.5]` | #133, #135, #153, #277 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #169 `Na <- (Al<=0.2, Ca<=2, ID<=15, Mg<=0.2, Si<=0.9) [RHS<=1.5]` | #134 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #139, #176, #203, #257, #272 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #325 `Na <- (Ca<=0, ID<=7, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #142, #143, #144, #155, #156, #171, #179, #180, #181, #184, #202, #326, #333 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #148 `Na <- (Ca<=1, Fe<=0, ID<=4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #228 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #154 `Na <- (Al<=0.3, Ca<=0, ID<=15, Mg<=1.3, Si<=1.1) [RHS<=1.5]` | #193, #246, #251, #255, #260, #262, #263, #271, #275, #279, #280, #281, #282, #283, #287, #288, #289 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1.5 | #342 `Na <- (Al<=0.2, ID<=13, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #159, #162, #276 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #341 `Na <- (Al<=0.3, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #160, #161 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #165, #170, #204, #245 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #173, #273, #274, #284, #285 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #175, #253 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #254 `Na <- (Ca<=1, ID<=15, K<=0.9, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #183, #200, #248 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #292 `Na <- (ID<=7, Mg<=1.5, Si<=0.1) [RHS<=1.5]` | #185, #218, #357 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #205 `Na <- (Al<=0.9, Ca<=0, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #210 `Na <- (Al<=0.7, Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=1.5]` | #301, #360 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #221 `Na <- (ID<=3, K<=0, Si<=0.3) [RHS<=1.5]` | #223, #355 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #232 `Na <- (Ca<=0, Mg<=1.3, Si<=0.2, Type<=0) [RHS<=1.5]` | #366 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #340 `Na <- (Al<=0.9, ID<=11, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #241 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #353 `Na <- (Al<=0.9, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.5]` | #243 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #269 `Na <- (Al<=0.4, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.5]` | #270, #278 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #297 `Na <- (Al<=0, Ca<=3, K<=0.4, Si<=0.1) [RHS<=1.5]` | #369 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #553, #610 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #571 `Na <- (Ca<=0, ID<=2, K<=0.1) [RHS<=1.4]` | #387, #388, #389, #390, #391, #392, #399, #400, #403, #450, #452, #457, #458, #462, #478, #484, #491, #497, #498, #499, #501, #502, #503, #504, #508, #509, #637, #638, #639, #640, #676, #677, #678, #679 | condizione ridondante × 34 |
| RHS=Na, soglia 1.4 | #654 `Na <- (Al<=0, Ca<=1, ID<=15, Mg<=0.7) [RHS<=1.4]` | #393, #396, #418, #422 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #541 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=1.1) [RHS<=1.4]` | #397, #483, #551 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #431 `Na <- (Al<=0.4, Ca<=0, Mg<=0, Type<=1) [RHS<=1.4]` | #404, #467, #583, #590, #668, #669 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.4 | #405 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0, Type<=3) [RHS<=1.4]` | #692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #446 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.4]` | #407, #410, #449, #496 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #447 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0, Si<=1) [RHS<=1.4]` | #408 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #448 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #409, #414, #488 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #453 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=0.2, Si<=0.8) [RHS<=1.4]` | #411, #451 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #415, #563, #612 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #421 `Na <- (Al<=0, Si<=0.5, Type<=0) [RHS<=1.4]` | #468, #570, #600, #601, #665, #666, #694 | condizione ridondante × 7 |
| RHS=Na, soglia 1.4 | #471 `Na <- (Al<=0, ID<=15, Si<=0.4) [RHS<=1.4]` | #425, #472, #473, #625, #627, #628, #629, #630, #636, #653, #656, #657, #682, #683, #684 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #429, #445, #463, #510 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #661 `Na <- (Al<=0.1, Ca<=2, ID<=13, K<=0) [RHS<=1.4]` | #432 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #434 `Na <- (Al<=0.8, Ca<=3, ID<=15, K<=0.4, Si<=0.1) [RHS<=1.4]` | #433, #436, #470, #490, #544 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #437 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #474 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #440, #442, #492, #494, #495 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #443 `Na <- (Ca<=1, Fe<=0, ID<=15, K<=0, Mg<=1.5) [RHS<=1.4]` | #520 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #461 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #454, #542 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #543 `Na <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1.4]` | #460, #485, #545, #555, #569 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #475, #481 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #476 `Na <- (Al<=0.5, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.7) [RHS<=1.4]` | #477, #487 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #479, #568, #618, #680 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #511 `Na <- (Ca<=0, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #515, #516, #517, #536, #574, #578 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #575, #581, #690, #696, #703 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #513 `Na <- (Ca<=1, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #688 `Na <- (Al<=0.2, K<=0, Mg<=0.7, Si<=1, Type<=0) [RHS<=1.4]` | #518, #685, #687, #697 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #526 `Na <- (Al<=0, ID<=15, Si<=0.5, Type<=0) [RHS<=1.4]` | #621, #626, #681 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #698 `Na <- (Al<=0.2, K<=0.4, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.4]` | #527, #535 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #584 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=1) [RHS<=1.4]` | #528 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #529 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=0.2, Si<=1, Type<=0) [RHS<=1.4]` | #530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #532 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #531, #534 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #579 `Na <- (Al<=0.9, Ca<=0, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #533, #539 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #550 `Na <- (Al<=0.8, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #558 `Na <- (Ca<=2, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.4]` | #645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #622 `Na <- (Al<=0.8, Ca<=2, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #561 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #613 `Na <- (Ca<=2, ID<=11, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.4]` | #562 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #565 `Na <- (Al<=0.6, Ca<=0, K<=0.3, Si<=0.1) [RHS<=1.4]` | #580 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #572 `Na <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #611 `Na <- (Ca<=1, K<=0, Mg<=0) [RHS<=1.4]` | #573, #670 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #576, #582 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #700 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #597 `Na <- (Al<=0.1, Mg<=0, Si<=1, Type<=0) [RHS<=1.4]` | #608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #598 `Na <- (Al<=0, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #635 `Na <- (Al<=0.1, ID<=10, Mg<=0.6, Si<=1) [RHS<=1.4]` | #617 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #619 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #689 `Na <- (Al<=0.1, K<=0.4, Mg<=0.2, Si<=1, Type<=0) [RHS<=1.4]` | #695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #704 `Na <- (Ca<=0, Mg<=0, Si<=0.1) [RHS<=1.3]` | #854, #858, #859, #861, #879, #880, #881, #897, #900, #910, #983, #984, #985, #997, #998, #1001, #1003 | condizione ridondante × 17 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730, #834 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #974 `Na <- (Al<=0.1, ID<=5, K<=0, Si<=1.5) [RHS<=1.3]` | #709, #846 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #710 `Na <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #718 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #719 `Na <- (Ca<=2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #720, #749 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #739 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=1.5, Si<=0.8) [RHS<=1.3]` | #721, #722, #750 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #743 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #723, #784, #787 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #922 `Na <- (Ca<=1, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #724 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #797 `Na <- (ID<=14, Mg<=1.3, Si<=0) [RHS<=1.3]` | #732, #996 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #745 `Na <- (Ca<=1, ID<=7, K<=0, Mg<=1.5, Si<=1.1) [RHS<=1.3]` | #736, #801, #832 | sbilanciata × 3 |
| RHS=Na, soglia 1.3 | #738 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #864 `Na <- (Ca<=0, ID<=2, K<=0.1, Si<=1.1) [RHS<=1.3]` | #740, #751, #756, #767, #768, #769, #772, #777, #781, #948 | condizione ridondante × 10 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #747, #831, #850 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #842 `Na <- (Al<=0.7, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #748, #844 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #920 `Na <- (Al<=0, Mg<=0.1, Si<=1, Type<=1) [RHS<=1.3]` | #761 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #763 `Na <- (Al<=0.4, Ca<=2, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.3]` | #809 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #941 `Na <- (Al<=0.4, Ca<=2, ID<=14, Mg<=0, Si<=1) [RHS<=1.3]` | #774, #851, #943, #945 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #776, #780 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #779, #835, #939, #1004 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #785, #800, #839, #848, #870 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #789 `Na <- (Ca<=0, K<=0.2, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #794, #804, #877, #892, #894 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #882, #889, #901, #1015, #1029, #1030, #1039 | condizione ridondante × 8 |
| RHS=Na, soglia 1.3 | #791 `Na <- (Ca<=0, K<=0, Mg<=1.5, Si<=0.7, Type<=2) [RHS<=1.3]` | #884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #792 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #793 `Na <- (Ca<=0, K<=0.3, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #886, #890 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #795 `Na <- (Ca<=2, K<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #798 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=3) [RHS<=1.3]` | #853, #928, #961, #968, #988, #1018 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #1006 `Na <- (Al<=0, K<=0.1, Mg<=1.3, Si<=1.2, Type<=1) [RHS<=1.3]` | #802 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #876 `Na <- (Al<=0.5, Ca<=0, K<=0.3, Mg<=1.4, Si<=0.6) [RHS<=1.3]` | #803, #805, #807, #816, #878, #887, #893, #899 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.3 | #819 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #808, #818 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #822 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #812, #823 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #815 `Na <- (Al<=0.3, Ca<=2, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #813, #817, #821 | sbilanciata × 3 |
| RHS=Na, soglia 1.3 | #1010 `Na <- (Al<=0.2, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #814, #820 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #825 `Na <- (Al<=0.1, ID<=15, K<=0.3, Mg<=1.4, Si<=1) [RHS<=1.3]` | #869 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #826, #827 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #830 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #950 `Na <- (Al<=0.5, ID<=15, Mg<=0, Si<=0.3) [RHS<=1.3]` | #847 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #980 `Na <- (Ca<=2, ID<=10, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.3]` | #852 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #903, #904, #959, #967, #969, #970, #1002, #1016, #1019 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #925 `Na <- (Al<=0.1, K<=0, Mg<=1, Si<=0.7) [RHS<=1.3]` | #863, #957, #971, #1023, #1024 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #885 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=0.3) [RHS<=1.3]` | #1035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #906 `Na <- (Ca<=0, K<=0.2, Mg<=0, Si<=0.9) [RHS<=1.3]` | #982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #907 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #914 `Na <- (Al<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=1.3]` | #1021 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #921 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #938, #954, #979, #1005 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #929 `Na <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.3]` | #935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #936 `Na <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1.3]` | #991, #1017 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #952 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.3) [RHS<=1.3]` | #946 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #955 `Na <- (Al<=0, Ca<=5, K<=0.3, Si<=0.5, Type<=1) [RHS<=1.3]` | #1027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #992 `Na <- (Al<=0.1, K<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #1009, #1011, #1028 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #995 `Na <- (Al<=0, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.3]` | #1007 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #1008 `Na <- (Al<=0, K<=0.2, Mg<=1.5, Si<=1.2, Type<=0) [RHS<=1.3]` | #1026, #1032, #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #1020 `Na <- (Al<=0.1, K<=0.4, Mg<=0.3, Si<=0.6, Type<=0) [RHS<=1.3]` | #1025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1022 `Na <- (Al<=0.3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1031, #1036 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1301 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #1043, #1089, #1268 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1044 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #1046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1045 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #1080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1171 `Na <- (Al<=0, Ca<=4, ID<=3) [RHS<=1.2]` | #1050, #1052, #1053, #1066, #1067, #1283 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1081 `Na <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #1054, #1059, #1060, #1061, #1070, #1071, #1131, #1132, #1146, #1158, #1165, #1170 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1094 `Na <- (Ca<=1, ID<=13, K<=0, Mg<=0, Si<=0.7) [RHS<=1.2]` | #1062, #1063, #1125, #1126, #1152 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064, #1101 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1225 `Na <- (Ca<=1, ID<=3, Mg<=0, Si<=1) [RHS<=1.2]` | #1065, #1248 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1271 `Na <- (Al<=0, ID<=15, Mg<=0.3, Si<=1) [RHS<=1.2]` | #1068, #1289, #1342 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1069, #1191, #1244, #1257, #1276, #1344, #1345 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1188, #1293 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1073 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1074, #1104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1091, #1306 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1185, #1307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1180 `Na <- (Ca<=2, ID<=3, K<=0.4, Si<=0.2) [RHS<=1.2]` | #1077, #1308 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1186 `Na <- (Ca<=2, ID<=1, K<=0.1, Si<=1) [RHS<=1.2]` | #1078, #1310 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1083 `Na <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1.2]` | #1082, #1174, #1214, #1230, #1265 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1088 `Na <- (Al<=0.7, Ca<=4, ID<=15, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1085, #1118, #1119, #1148, #1168, #1330, #1331 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1087 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1302 `Na <- (Al<=0.1, ID<=3, K<=0, Si<=1.5) [RHS<=1.2]` | #1090, #1159, #1303, #1304 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1093 `Na <- (Ca<=1, ID<=9, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #1124 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1096 `Na <- (Ca<=0, ID<=3, K<=0.4, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1102, #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1099, #1173, #1213, #1254, #1261 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1106 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1245, #1356 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1107 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1202 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #1110, #1212, #1233 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1112 `Na <- (Al<=0.5, Ca<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #1116, #1135, #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1121 `Na <- (Al<=0, ID<=15, Si<=0.3) [RHS<=1.2]` | #1274, #1292 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1197 `Na <- (Ca<=2, ID<=2, Si<=0.2) [RHS<=1.2]` | #1123, #1246, #1273 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1127 `Na <- (Al<=0.2, Ca<=2, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1130 `Na <- (Ca<=1, ID<=3, K<=0, Mg<=1.5) [RHS<=1.2]` | #1147, #1166, #1187 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1134 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.5) [RHS<=1.2]` | #1145, #1164 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1318, #1320, #1338, #1353 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1144 `Na <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.2]` | #1169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1298 `Na <- (Al<=0.8, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1156 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1312 `Na <- (Al<=0.7, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1157 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1199, #1234, #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1182 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1332 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1220, #1333 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1198 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #1205, #1207, #1352 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1208 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1224 `Na <- (Al<=0, Mg<=0.3, Si<=0.5, Type<=1) [RHS<=1.2]` | #1350 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1232 `Na <- (Ca<=2, ID<=2, Mg<=0, Si<=1) [RHS<=1.2]` | #1262 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1241 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #1322, #1337 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1243, #1260, #1343 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1272 `Na <- (Al<=0.1, ID<=15, Mg<=0, Si<=0.5) [RHS<=1.2]` | #1249 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1270 `Na <- (Al<=0.1, ID<=12, Mg<=0, Si<=1) [RHS<=1.2]` | #1255 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1281 `Na <- (Al<=0.1, Ca<=4, ID<=3, K<=0) [RHS<=1.2]` | #1285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1335 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #1315 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1340 `Na <- (Al<=0, K<=0.3, Si<=0.5, Type<=0) [RHS<=1.2]` | #1317, #1349, #1351, #1355 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1336 `Na <- (Al<=0, K<=0.1, Si<=0.4, Type<=1) [RHS<=1.2]` | #1347 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1414 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1357, #1360 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1475 `Na <- (Ca<=3, ID<=15, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1421, #1422, #1423, #1459, #1460, #1461, #1462, #1477 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1359, #1413, #1429, #1479 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1442 `Na <- (Al<=0.5, ID<=14, K<=0.1, Si<=0.1) [RHS<=1.1]` | #1361, #1363 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1425 `Na <- (ID<=1, K<=0, Mg<=0, Si<=1.1) [RHS<=1.1]` | #1362, #1428, #1450, #1453, #1469 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1364, #1407, #1443, #1454 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1368, #1375, #1376, #1379, #1382, #1392, #1402, #1456, #1458, #1472 | condizione ridondante × 10 |
| RHS=Na, soglia 1.1 | #1369 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1409, #1446, #1447 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #1371 `Na <- (Ca<=1, ID<=14, K<=0, Si<=0.1) [RHS<=1.1]` | #1444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1380 `Na <- (ID<=15, K<=0.4, Si<=0) [RHS<=1.1]` | #1397, #1426, #1430, #1445, #1478, #1480, #1482, #1483 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1391 `Na <- (Al<=0.3, Mg<=1.3, Si<=0, Type<=0) [RHS<=1.1]` | #1393, #1435, #1474 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1403 `Na <- (Al<=0.1, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1.1]` | #1470, #1473 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1432 `Na <- (Al<=0.2, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.1]` | #1441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1437 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1484, #1486 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #1471 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1440, #1485 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1449 `Na <- (Al<=0.3, ID<=11, K<=0.4, Si<=0.1) [RHS<=1.1]` | #1451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1490, #1518, #1520 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1491 `Na <- (Al<=0.7, ID<=15, K<=0, Mg<=0.2, Si<=0.1) [RHS<=1]` | #1497, #1531, #1533 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1 | #1525 `Na <- (ID<=15, K<=0.2, Mg<=1.5, Si<=0) [RHS<=1]` | #1494, #1529, #1530, #1536, #1539, #1547 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Na, soglia 1 | #1526 `Na <- (ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #1496, #1528 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1499 `Na <- (Al<=0.4, ID<=7, K<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #1521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1500 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1501 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #1502, #1514, #1522, #1538, #1541 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1558, #1564 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1556, #1560, #1584, #1585 | condizione ridondante × 4 |
| RHS=Na, soglia 0.9 | #1578 `Na <- (Al<=0.1, ID<=14, Mg<=1.3, Si<=0.1) [RHS<=0.9]` | #1559, #1572, #1579, #1592, #1594, #1608 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1568, #1591 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1597 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #1590, #1593 | condizione ridondante × 2 |
| RHS=Na, soglia 0.9 | #1611 `Na <- (Al<=0.3, K<=0, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=0.9]` | #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1651 `Na <- (Al<=0.1, ID<=5, Si<=0.1) [RHS<=0.8]` | #1614 | condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #1650 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #1615, #1618, #1619, #1621, #1631, #1646 | condizione ridondante × 6 |
| RHS=Na, soglia 0.7 | #1682 `Na <- (Al<=0.1, ID<=15, Mg<=0, Si<=0.1) [RHS<=0.7]` | #1662 | condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #1689 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #1670, #1679 | condizione ridondante × 2 |
| RHS=Na, soglia 0.7 | #1690 `Na <- (Al<=0, ID<=14, Si<=0.1) [RHS<=0.7]` | #1680, #1685 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #1719 `Na <- (Ca<=2, ID<=2, K<=0, Si<=0.1) [RHS<=0.6]` | #1710, #1711, #1717, #1718, #1726, #1744, #1746 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.6 | #1750 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #1736, #1738 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #1756 `Na <- (Al<=0.1, ID<=15, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #1758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #1766 `Na <- (Al<=0.1, ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=0.5]` | #1769 | condizione ridondante × 1 |
| RHS=Na, soglia 0.5 | #1774 `Na <- (Al<=0, Ba<=0, ID<=9, Mg<=0.1, Si<=0.1) [RHS<=0.5]` | #1778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2024 `Mg <- (Ba<=0, Ca<=1, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.5]` | #1826, #2025, #2071, #2113 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1848 `Mg <- (Al<=0, K<=0, Na<=0.9, Type<=2) [RHS<=1.5]` | #1828, #1838, #1851, #1863, #1874, #1875, #1878, #1879, #1882, #1970, #2003, #2010, #2041, #2043, #2060, #2099, #2120, #2124, #2128, #2130 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.5 | #2014 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #1829, #1860, #2052 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1831, #1833, #1834, #1865, #1877, #1883, #1920, #1921, #1922, #1923, #1962, #1988, #1989, #1990, #1996, #2015, #2023, #2027, #2028, #2029, #2038, #2044, #2049, #2054, #2055, #2056, #2059, #2061, #2097 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.5 | #1973 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1835, #1999 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1836 `Mg <- (Al<=0.1, Ba<=0, K<=0, Si<=0.2, Type<=0) [RHS<=1.5]` | #2075, #2135 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1840 `Mg <- (Al<=0.2, Ba<=0, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #2084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1845 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1946, #1957, #2022, #2078, #2090, #2096 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1855 `Mg <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1885, #1890, #1893, #1916, #2009, #2102 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2034 `Mg <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.1) [RHS<=1.5]` | #1856, #1857, #1864, #1868, #1869, #1870, #1876, #1924 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.5 | #2123 `Mg <- (Al<=0.5, ID<=2, K<=0, Si<=1.5) [RHS<=1.5]` | #1858 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1861 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #2002 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1867 `Mg <- (Al<=0.3, ID<=7, K<=0, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1887 `Mg <- (Al<=0.3, Ba<=0, ID<=3, K<=0.2, Si<=0.2) [RHS<=1.5]` | #2012, #2100 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1965, #2095 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2016 `Mg <- (Al<=0.9, Ca<=2, ID<=2, Na<=0.7) [RHS<=1.5]` | #1915, #2013, #2069, #2070 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1918 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.5, Si<=1) [RHS<=1.5]` | #2063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1927 `Mg <- (Al<=0.6, Ca<=1, ID<=6, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1942 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1928 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1932, #1936 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1929 `Mg <- (Al<=0.5, Ca<=1, ID<=3, Na<=0.5, Si<=1) [RHS<=1.5]` | #2064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1930 `Mg <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.5, Si<=1.1) [RHS<=1.5]` | #2062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2101 `Mg <- (Al<=1, Ba<=0, Ca<=1, ID<=4, Si<=0.1) [RHS<=1.5]` | #1940, #2103, #2116 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1954 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.9, Si<=0.2) [RHS<=1.5]` | #1956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1958 `Mg <- (Al<=0.1, Ba<=1, Ca<=1, Na<=1, Si<=0.2) [RHS<=1.5]` | #1966 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1972 `Mg <- (Al<=0, Ca<=1, K<=0.5, Na<=0.6, Si<=1.1) [RHS<=1.5]` | #1994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1974 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1984, #2058 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2004 `Mg <- (Al<=0.4, ID<=2, K<=0) [RHS<=1.5]` | #2047 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #2017, #2045 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2040 `Mg <- (Al<=0, ID<=10, K<=0.1, Na<=1.1) [RHS<=1.5]` | #2011, #2042, #2129, #2131 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2018 `Mg <- (Al<=0.1, Ca<=1, ID<=14, Si<=0.2) [RHS<=1.5]` | #2126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2076 `Mg <- (Al<=0.6, Ba<=0, Ca<=2, Fe<=0, Na<=0, Type<=0) [RHS<=1.5]` | #2037, #2111, #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #2127 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #2136 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2148 `Mg <- (Al<=0.3, ID<=2, K<=0.1, Si<=0.8, Type<=0) [RHS<=1.4]` | #2252, #2284 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2194, #2210, #2212 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2160 `Mg <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1.4]` | #2152, #2154, #2155, #2161, #2165, #2170, #2171, #2172, #2174, #2191, #2199, #2202, #2214, #2234, #2285, #2286 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.4 | #2159 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #2196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2166 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2280 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Si<=0.8) [RHS<=1.4]` | #2167, #2168 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2177 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1.5, Si<=0.8) [RHS<=1.4]` | #2188 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2217 `Mg <- (Al<=0, ID<=5, Na<=1.5, Si<=1.1) [RHS<=1.4]` | #2179, #2219, #2224 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2220 `Mg <- (Al<=0, ID<=9, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #2180, #2181, #2225, #2247, #2257, #2282 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2246 `Mg <- (Al<=0, ID<=9, K<=0.3, Na<=0.5) [RHS<=1.4]` | #2190, #2213, #2226, #2255, #2281 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2192 `Mg <- (Ca<=2, ID<=2, Na<=0.9, Si<=0.3) [RHS<=1.4]` | #2273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2201 `Mg <- (Al<=0, Na<=0.2, Si<=1.1, Type<=0) [RHS<=1.4]` | #2227, #2243, #2287 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2216 `Mg <- (Al<=0.7, ID<=2, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #2274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2218 `Mg <- (Al<=0.1, ID<=2, Na<=1, Si<=0.9) [RHS<=1.4]` | #2221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2261 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2298 `Mg <- (Al<=0.1, ID<=15, Na<=0) [RHS<=1.3]` | #2307, #2308, #2309, #2312, #2317, #2337, #2348, #2359, #2380, #2381, #2382, #2406, #2421, #2447, #2449, #2453, #2458, #2459, #2472, #2473, #2475, #2484, #2517, #2519, #2520, #2547, #2588, #2589 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2446, #2530 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2414 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.5, Si<=0.9) [RHS<=1.3]` | #2303, #2306, #2515 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2319 `Mg <- (Al<=0, K<=0, Na<=0.4, Type<=2) [RHS<=1.3]` | #2304, #2333, #2350, #2353, #2354, #2367, #2392, #2405, #2415, #2419, #2477, #2594 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 1.3 | #2313 `Mg <- (ID<=1, Na<=0.2) [RHS<=1.3]` | #2486, #2624 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2324 `Mg <- (Al<=0.2, ID<=10, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2328, #2334, #2338 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2521 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.1) [RHS<=1.3]` | #2325, #2329, #2340, #2391, #2500, #2527, #2528 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2326 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2336, #2339, #2545 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2330, #2396, #2485, #2493, #2593, #2612 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2346 `Mg <- (Ba<=0, Ca<=2, ID<=5, Na<=0) [RHS<=1.3]` | #2376, #2399, #2483, #2506, #2518, #2537, #2549 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2351 `Mg <- (Al<=0.1, Ca<=1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2567 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2375 `Mg <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2496 `Mg <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1.3]` | #2393, #2535, #2550, #2551 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2398 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=1.3]` | #2395, #2495 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2507 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2407 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.3]` | #2508 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2428 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.5) [RHS<=1.3]` | #2546 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2522 `Mg <- (Al<=0, K<=0, Na<=1, Si<=0.4) [RHS<=1.3]` | #2431, #2437, #2461, #2598 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2438 `Mg <- (Al<=0, Ca<=1, K<=0.4, Na<=0.4, Si<=1.1) [RHS<=1.3]` | #2445, #2462, #2571 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2471, #2542 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2455 `Mg <- (Fe<=0, ID<=1, K<=0.4, Na<=0.9, Si<=1.1) [RHS<=1.3]` | #2536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2480 `Mg <- (Al<=0.5, Ca<=1, ID<=1, Na<=1.5) [RHS<=1.3]` | #2479, #2557 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2481 `Mg <- (Al<=0.1, Ca<=4, ID<=3, Na<=0.4) [RHS<=1.3]` | #2494, #2534 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2488 `Mg <- (Al<=0.3, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1.3]` | #2597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2610 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.9) [RHS<=1.3]` | #2503, #2611 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2566 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Fe<=0, Na<=0, Type<=0) [RHS<=1.3]` | #2532, #2602, #2603 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2590 `Mg <- (Al<=0.6, Ca<=1, ID<=12, Na<=0.2, Si<=0.2, Type<=1) [RHS<=1.3]` | #2591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2646 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #2639, #2671, #2680 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2737 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #2643, #2645, #2660, #2661, #2687, #2689, #2691, #2726 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.2 | #2656 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #2686, #2688, #2690, #2723, #2730 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.1 | #2783 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.7, Si<=0.5) [RHS<=1.1]` | #2751, #2753, #2786 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2775 `Mg <- (Ca<=4, ID<=2, Na<=0.2, Si<=1.1) [RHS<=1.1]` | #2812, #2815 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2793 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #2852 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2824 `Mg <- (ID<=2, K<=0.3, Si<=0.1) [RHS<=1.1]` | #2805, #2807, #2871 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2818 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5, Type<=4) [RHS<=1.1]` | #2822, #2826, #2835 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #2933, #2978, #2994, #3090, #3091, #3092 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2914 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2896 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #2997, #3001, #3049, #3050 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #2909 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #3022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2910 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.5, Si<=1.5) [RHS<=1]` | #3054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2916 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #2942, #2944, #2947, #2960, #2965, #2968, #3035 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3012 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #2967 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2975 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #3093, #3108 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #2981, #2993, #3055 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #2979 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.7) [RHS<=1]` | #3019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2989 `Mg <- (Al<=0.1, ID<=1, K<=0.1, Type<=0) [RHS<=1]` | #3058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3417 `Mg <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.9]` | #3120, #3125, #3131, #3143, #3170, #3177, #3179, #3182, #3193, #3194, #3241, #3264, #3266, #3293, #3303, #3304, #3309, #3310, #3312, #3315, #3318, #3334, #3335, #3366, #3396, #3407, #3486 | condizione ridondante × 27 |
| RHS=Mg, soglia 0.9 | #3142 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3134, #3136 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3144 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3363 `Mg <- (Al<=0.2, ID<=14, K<=0, Na<=0.1) [RHS<=0.9]` | #3148, #3178 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3154 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3242 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3155, #3222, #3473 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #3156 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3174, #3176, #3232, #3239, #3313, #3342, #3344, #3345, #3469, #3470, #3471 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3161 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #3167, #3307 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3169 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3183, #3311, #3329 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #3243 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3171, #3240, #3314, #3320 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3172 `Mg <- (Al<=0.3, ID<=7, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3385 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3173 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3386 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3175 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3217, #3238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3181 `Mg <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3394 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3339 `Mg <- (Al<=0, ID<=8, K<=0, Type<=1) [RHS<=0.9]` | #3210, #3230, #3368, #3403, #3482, #3487 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #3223 `Mg <- (Al<=0.1, Ca<=1, ID<=15, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3391 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3244 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3228, #3236, #3340 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3365 `Mg <- (Al<=0, ID<=15, K<=0, Na<=1) [RHS<=0.9]` | #3294, #3297, #3393, #3406, #3483 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3367 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #3409 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3387 `Mg <- (Al<=0.1, Ca<=1, ID<=15, K<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #3399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3459 `Mg <- (Al<=0.6, Ca<=1, ID<=15, Na<=0.2, Si<=0.1, Type<=1) [RHS<=0.9]` | #3460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3651 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3507, #3591, #3647, #3656, #3674, #3680, #3741, #3743 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #3508 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #3530, #3575, #3576, #3679, #3707, #3716, #3721 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3526 `Mg <- (Al<=0.1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #3560, #3579 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3527 `Mg <- (Al<=0.1, ID<=15, K<=0.1, Na<=0) [RHS<=0.8]` | #3529, #3563 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3675 `Mg <- (ID<=2, K<=0, Na<=0.8, Si<=0.3) [RHS<=0.8]` | #3584 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3593 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #3646, #3747 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3761 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3763 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3797, #3803 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3858 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3810 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3885, #3887, #3888, #3899 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #3852 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3811, #3900, #3916 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3813 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #3848 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3817 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #3904 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3849 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3869, #3895 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.6 | #3926 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #3974 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4225 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #4061 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4211 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #4062, #4113, #4192, #4200, #4203 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4063, #4174, #4180, #4193, #4237 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4067 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #4125 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4144 `Mg <- (ID<=5, K<=0.1, Na<=0) [RHS<=0.5]` | #4071 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4112 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #4123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4121 `Mg <- (Al<=0.3, ID<=2, K<=0, Na<=0.7, Si<=0.7) [RHS<=0.5]` | #4122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4175 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4124, #4234 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4298 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4264, #4299 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #4271 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #4292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4289 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.4]` | #4280 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #4288 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4313 `Mg <- (Ca<=2, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #4375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4380 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4341 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4381, #4395 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4378 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4351, #4373, #4383 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4415 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4354 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4449 `Mg <- (Al<=0.4, Ba<=0, ID<=1, Na<=0.3, Si<=0.3) [RHS<=0.2]` | #4417 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4475 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #4461, #4473, #4474, #4500 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4478 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #4462 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4499 `Mg <- (Ca<=1, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.2]` | #4463 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #4539 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.1]` | #4514 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4674, #4690, #4709, #4737, #4764, #4785, #4786, #4788, #4791, #4821 | condizione ridondante × 10 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4621, #4622, #4697, #4754, #4797, #4798 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4597 `Al <- (Ca<=2, ID<=7, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #4595, #4711, #4740, #4753, #4756 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596, #4599, #4824 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4825 `Al <- (ID<=7, Na<=0.7, Si<=1.4) [RHS<=1.5]` | #4598, #4650, #4686, #4716, #4765, #4790, #4823 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4601 `Al <- (Ca<=5, ID<=2, Mg<=0.7, Na<=1.5) [RHS<=1.5]` | #4600, #4604, #4715 | sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4602 `Al <- (Ca<=5, ID<=1, Mg<=1, Na<=1.2) [RHS<=1.5]` | #4712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4603, #4713, #4714 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4680, #4734, #4813 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4608, #4637, #4728 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4694 `Al <- (Ba<=0, Na<=0.7, Si<=1.4, Type<=0) [RHS<=1.5]` | #4610, #4678 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4611 `Al <- (Ba<=0, Ca<=0, Na<=0.7, Type<=3) [RHS<=1.5]` | #4670, #4671, #4808 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4777 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1.5]` | #4612 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4792 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8) [RHS<=1.5]` | #4613, #4636 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4720, #4726 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4615 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4688 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4627 `Al <- (Ba<=0, ID<=8, Si<=1) [RHS<=1.5]` | #4618, #4624, #4626, #4695, #4816 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4619, #4725, #4745, #4800 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4623 `Al <- (Ca<=1, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=1.5]` | #4682, #4683 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4654, #4738 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4628, #4735, #4799 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4655 `Al <- (Ca<=3, ID<=2, Mg<=0.8) [RHS<=1.5]` | #4630, #4787 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4812 `Al <- (Ba<=0, Ca<=1, Si<=0.5, Type<=1) [RHS<=1.5]` | #4631, #4702, #4703, #4705 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4776 `Al <- (Ca<=0, Na<=0.5, Type<=1) [RHS<=1.5]` | #4632, #4633, #4779, #4794 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4809 `Al <- (Ba<=0, Ca<=0, Si<=1, Type<=1) [RHS<=1.5]` | #4635, #4704 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4771 `Al <- (Ba<=1, Ca<=2, ID<=4) [RHS<=1.5]` | #4638, #4657, #4692, #4721 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | #4641, #4676, #4699, #4727, #4759, #4774 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4640 `Al <- (K<=0.4, Na<=1.5, Type<=0) [RHS<=1.5]` | #4741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4661 `Al <- (Ca<=3, ID<=15, K<=0.5, Type<=0) [RHS<=1.5]` | #4642, #4739, #4778 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4643 `Al <- (ID<=15, K<=1.1, Na<=0.7, Type<=0) [RHS<=1.5]` | #4672, #4684, #4685, #4696, #4770 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4767 `Al <- (ID<=2, K<=1.3, Na<=1.2) [RHS<=1.5]` | #4644, #4687 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4689 `Al <- (Ca<=5, ID<=5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4648, #4649 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4653 `Al <- (Ca<=5, ID<=1, Mg<=0.7) [RHS<=1.5]` | #4656, #4751 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.5 | #4658 `Al <- (Ba<=0, Ca<=5, ID<=8, Na<=0.7) [RHS<=1.5]` | #4722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4659 `Al <- (Ba<=1, Ca<=5, ID<=7, Na<=0.7) [RHS<=1.5]` | #4724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4784 `Al <- (Ca<=3, ID<=3, K<=1) [RHS<=1.5]` | #4662, #4772 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4669 `Al <- (Ca<=0, K<=0.4, Type<=0) [RHS<=1.5]` | #4828 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4761 `Al <- (Ba<=0, K<=0.5, Si<=1.5, Type<=0) [RHS<=1.5]` | #4677, #4807 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4723 `Al <- (Ba<=0, ID<=8, K<=0.5, Na<=1.5) [RHS<=1.5]` | #4691, #4752, #4755, #4819 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4700 `Al <- (Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.5]` | #4818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4742 `Al <- (ID<=1, K<=1) [RHS<=1.5]` | #4701, #4718, #4773, #4789 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4782 `Al <- (Ca<=3, ID<=6, K<=0.5) [RHS<=1.5]` | #4710, #4766 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4747 `Al <- (K<=1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=1.5]` | #4719, #4729, #4732, #4736, #4748 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4730 `Al <- (Ca<=1, Mg<=1.5, Na<=1.5, Type<=1) [RHS<=1.5]` | #4814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4731 `Al <- (Ca<=5, Mg<=0.7, Na<=1.5, Type<=0) [RHS<=1.5]` | #4749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760, #4796, #4830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4780 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4781 `Al <- (Ca<=0, ID<=15, K<=0.5) [RHS<=1.5]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4831 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.6, Type<=3) [RHS<=1.4]` | #4833 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4920, #4929, #4938 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4840, #4841, #4845, #4847, #4859, #4860, #4905 | condizione ridondante × 7 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4842, #4849, #4880, #4881, #4917, #4919, #4946 | condizione ridondante × 7 |
| RHS=Al, soglia 1.4 | #4890 `Al <- (ID<=15, Mg<=0.2, Na<=0) [RHS<=1.4]` | #4843, #4895, #4899, #4935, #4937, #4947 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4863 `Al <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.4]` | #4844, #4921 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4856 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.8) [RHS<=1.4]` | #4846 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4902 `Al <- (Ca<=2, Na<=0.2, Si<=0.1, Type<=5) [RHS<=1.4]` | #4850, #4864, #4867, #4924, #4931 | sbilanciata × 5 |
| RHS=Al, soglia 1.4 | #4932 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #4851, #4861, #4862, #4878, #4907, #4925, #4926, #4927 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4934 `Al <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4853, #4877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4912 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.8) [RHS<=1.4]` | #4854, #4942, #4943 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4941 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4866 `Al <- (Ca<=0, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=1.4]` | #4911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4903, #4909, #4922 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4916 `Al <- (Ba<=0, Ca<=0, Na<=1.3, Si<=0.3) [RHS<=1.4]` | #4876, #4930 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4896 `Al <- (ID<=13, K<=1.5, Na<=0.1) [RHS<=1.4]` | #4936, #4939 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4913, #4933 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4956 `Al <- (Ba<=0, Ca<=0, K<=0.5, Si<=0.3, Type<=4) [RHS<=1.3]` | #4962, #5076, #5081 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5068 `Al <- (Ba<=0, Ca<=0, Si<=0.3, Type<=3) [RHS<=1.3]` | #4957, #4968, #5003, #5009, #5044 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #5037 `Al <- (Ca<=0, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4958, #4970, #5077 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5066 `Al <- (Ba<=0, Ca<=0, Si<=0.6, Type<=1) [RHS<=1.3]` | #4959 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #5004 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4963 `Al <- (Ba<=1, Mg<=0.2, Na<=0, Type<=4) [RHS<=1.3]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4991 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=0.3) [RHS<=1.3]` | #4966, #4978, #4993, #5016, #5031, #5033, #5042 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4977 `Al <- (Ca<=2, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.3]` | #4967, #4975, #4976, #4987, #4988, #5013, #5045, #5078, #5088, #5092 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #4969 `Al <- (Ba<=0, Ca<=1, Fe<=0, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #5043 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5046 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #4974, #5041, #5064 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4979, #4980, #5015, #5018, #5020 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #4982 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.4) [RHS<=1.3]` | #5000, #5082 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4983 `Al <- (Ba<=0, K<=0.9, Na<=0, Si<=1.5) [RHS<=1.3]` | #4990, #5055, #5063, #5065, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5024, #5030, #5032, #5061 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4986 `Al <- (Ca<=0, Mg<=1.5, Na<=0.2) [RHS<=1.3]` | #4985, #4992, #5005, #5026, #5027, #5034, #5053, #5056, #5071, #5075 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5008 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #5039, #5047, #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5002 `Al <- (Ba<=0, Na<=0, Si<=0.4) [RHS<=1.3]` | #5038, #5062 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5007 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8, Type<=4) [RHS<=1.3]` | #5089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5012 `Al <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #5017, #5090 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | sbilanciata × 2 |
| RHS=Al, soglia 1.3 | #5048 `Al <- (Ca<=1, ID<=15, Si<=0.4) [RHS<=1.3]` | #5049, #5057 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5051 `Al <- (Ba<=0, Ca<=1, Na<=0.7, Si<=0.1) [RHS<=1.3]` | #5091 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5052 `Al <- (Ba<=0, Ca<=0, Na<=1.5, Si<=0.1) [RHS<=1.3]` | #5067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5094 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #5155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5099 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5121, #5142, #5145, #5146, #5181, #5187, #5228, #5244, #5250 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5100 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #5120, #5144 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5124, #5125, #5143 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5103, #5202 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5104 `Al <- (Ca<=0, Mg<=1.5, Na<=1.2, Si<=0.3) [RHS<=1.2]` | #5122 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5107 `Al <- (Ca<=1, Mg<=0.7, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5105, #5108, #5200 | sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5106, #5130, #5198 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5110 `Al <- (Ca<=0, Mg<=1.4, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5126, #5184, #5224, #5226 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5178 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #5111 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5205 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #5112, #5172 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5158 `Al <- (K<=0.5, Na<=0.2, Si<=0) [RHS<=1.2]` | #5116, #5159, #5173 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5219, #5248 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5174 `Al <- (Na<=0.1, Si<=1.5, Type<=0) [RHS<=1.2]` | #5127, #5199, #5217 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5241 `Al <- (Ca<=1, ID<=15, Na<=0.2) [RHS<=1.2]` | #5129, #5157, #5243 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5132 `Al <- (Ba<=1, Ca<=3, ID<=15, Na<=0) [RHS<=1.2]` | #5189, #5204 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5239 `Al <- (Ba<=0, ID<=15, Na<=0.2, Si<=1.5) [RHS<=1.2]` | #5133, #5191 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5190 `Al <- (Ba<=1, ID<=13, K<=1.5, Na<=0.2) [RHS<=1.2]` | #5134, #5238 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5160 `Al <- (ID<=15, Si<=0.6, Type<=0) [RHS<=1.2]` | #5137, #5225, #5229 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5185 `Al <- (Ca<=1, ID<=15, K<=0.7, Na<=0.3) [RHS<=1.2]` | #5141, #5154, #5162 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5192, #5193 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5195, #5209 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5234 `Al <- (Ba<=0, Ca<=6, Si<=0.5, Type<=0) [RHS<=1.2]` | #5161, #5233 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5163, #5164, #5188, #5203, #5206, #5208 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5210 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5166 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5175 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.6, Type<=3) [RHS<=1.2]` | #5222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5232 `Al <- (Ba<=0, Ca<=0, Si<=0.4, Type<=1) [RHS<=1.2]` | #5176 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5180 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.5, Si<=0.6, Type<=4) [RHS<=1.2]` | #5182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5513 `Al <- (ID<=9, Na<=0.2, Si<=1.4) [RHS<=1.1]` | #5253, #5267, #5398, #5401, #5403, #5465 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5307 `Al <- (ID<=15, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5254, #5266, #5325, #5342, #5349 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5336, #5423 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5260 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #5299, #5378, #5394 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5261 `Al <- (Ba<=0, Ca<=1, K<=0.5, Mg<=0.7, Na<=0.3) [RHS<=1.1]` | #5405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5262 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5283, #5387, #5389 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5428 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #5263, #5264, #5269, #5276, #5280, #5281, #5292, #5312, #5333, #5388, #5390, #5406, #5424, #5494 | condizione ridondante × 14 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5467, #5489 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5271 `Al <- (Ca<=0, Mg<=1.5, Na<=1.1, Si<=0.3) [RHS<=1.1]` | #5290, #5294, #5393, #5523 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5384 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #5272 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5273 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5275, #5311, #5444, #5482, #5485, #5490 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5278 `Al <- (Ca<=1, Mg<=0.4, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5491, #5493 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5282 `Al <- (Ca<=0, Mg<=1.4, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #5380, #5395, #5492 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5287 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #5365 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5450 `Al <- (Ca<=1, K<=0, Na<=0.1, Type<=3) [RHS<=1.1]` | #5288, #5358 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5522 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5291 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #5495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5346 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #5293, #5422 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5486, #5487 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5347 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.1]` | #5297 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5348 `Al <- (Ba<=0, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5298, #5420, #5429 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5368 `Al <- (Ba<=1, Mg<=0.3, Na<=0, Si<=0.2) [RHS<=1.1]` | #5300, #5497 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5369 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #5301 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5375 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #5303, #5416, #5448, #5473, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5506 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5310 `Al <- (Ba<=0, Ca<=2, ID<=15, Na<=0.1) [RHS<=1.1]` | #5411, #5509 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5359, #5445 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5370, #5371, #5439 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5327 `Al <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #5320, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5326 `Al <- (Ca<=1, ID<=11, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #5321, #5330 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5331 `Al <- (Ca<=1, ID<=15, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5355, #5373, #5407, #5469, #5470 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5332, #5334, #5524 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5337 `Al <- (K<=0.7, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.1]` | #5500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5338 `Al <- (Ca<=0, K<=0.4, Mg<=1.4, Si<=0.6) [RHS<=1.1]` | #5385, #5396 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5505 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5510 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=1) [RHS<=1.1]` | #5350, #5413, #5454 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5354 `Al <- (Ba<=1, ID<=13, Mg<=0, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #5457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5357, #5419, #5452, #5453, #5475 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5363 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.5, Type<=3) [RHS<=1.1]` | #5421, #5433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5461 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5377, #5379, #5462 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5381 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #5386, #5392 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5404 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5438 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5478 `Al <- (Ca<=5, Na<=0.3, Si<=1.1, Type<=0) [RHS<=1.1]` | #5409, #5417, #5426, #5432, #5449, #5481, #5499, #5502 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5508 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5410, #5442, #5456, #5459 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5415, #5517 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5435 `Al <- (Ca<=0, Mg<=1.5, Si<=0.4, Type<=1) [RHS<=1.1]` | #5436, #5503, #5504 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.1 | #5443 `Al <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.1]` | #5483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5468, #5514 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5842 `Al <- (Ca<=2, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5530, #5800, #5808, #5819 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5531 `Al <- (Ba<=1, ID<=3, Mg<=1.5, Si<=0.4) [RHS<=1]` | #5684, #5685, #5818, #5841 | sbilanciata × 4 |
| RHS=Al, soglia 1 | #5532 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5653, #5723, #5843 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5534, #5535 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5650 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5536, #5683, #5857 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5537 `Al <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5538, #5891, #5892, #5893 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5733, #5763, #5806, #5848, #5852 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5760 `Al <- (Ca<=1, ID<=12, K<=0.5, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5541, #5665, #5674, #5680, #5681, #5682, #5690, #5798, #5801, #5825 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5542 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.3) [RHS<=1]` | #5546, #5578, #5614, #5620, #5644, #5736, #5836 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5777 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #5544, #5545, #5570, #5582, #5621, #5645, #5686, #5687, #5860 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5548, #5730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5888 `Al <- (ID<=4, Na<=0.2, Si<=1.4) [RHS<=1]` | #5549, #5584, #5585, #5794, #5858 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5551, #5555, #5557, #5711, #5753 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5754 `Al <- (ID<=12, K<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #5552, #5593, #5610, #5679, #5759 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5781 `Al <- (ID<=8, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5554, #5823 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5750, #5812 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5587, #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5577, #5705 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5743 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #5561, #5563, #5590, #5706, #5741, #5746, #5774, #5831, #5833, #5835, #5878 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5565 `Al <- (Ca<=1, Mg<=0.3, Na<=0.2, Si<=0.2) [RHS<=1]` | #5830 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5573 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5849 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5691, #5751, #5761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5598 `Al <- (Ca<=1, ID<=13, K<=0, Si<=0.6) [RHS<=1]` | #5693 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5599 `Al <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #5722, #5811, #5861 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5600 `Al <- (Ca<=2, ID<=3, Na<=0.8, Si<=0.4) [RHS<=1]` | #5862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5601 `Al <- (Ca<=1, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #5824 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5675, #5678, #5726, #5757, #5799 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5604 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5617, #5677, #5689, #5727, #5796 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5692, #5710 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5651, #5652, #5695, #5731 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5615 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5826, #5827 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5797 `Al <- (Ca<=2, ID<=12, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #5619, #5673 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5625 `Al <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5864 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5635, #5664 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5655 `Al <- (Ba<=0, ID<=15, Mg<=1.5, Na<=0.1, Si<=1.4) [RHS<=1]` | #5637, #5640, #5657, #5662, #5780, #5783, #5786 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5643 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #5748 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5815 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #5647, #5658, #5872 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5817 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5869 `Al <- (Ba<=1, ID<=12, Na<=0.1, Si<=1) [RHS<=1]` | #5656, #5784 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5874 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.4) [RHS<=1]` | #5661 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5666, #5668, #5670, #5735, #5737, #5739, #5747, #5775, #5805, #5807, #5838, #5859, #5881 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5866 `Al <- (Ba<=1, ID<=15, Na<=0, Si<=1.5) [RHS<=1]` | #5667, #5671, #5672, #5738, #5740, #5785 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #5694 `Al <- (Ca<=1, ID<=15, K<=0, Na<=1, Si<=0.6) [RHS<=1]` | #5762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5696 `Al <- (Ca<=2, ID<=13, K<=0.4, Na<=0.2, Si<=0.7) [RHS<=1]` | #5770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5779, #5803, #5828, #5851, #5853 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5712, #5718 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5782 `Al <- (ID<=6, Mg<=1.5, Si<=0.2) [RHS<=1]` | #5713 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5717 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #5755 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5728 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #5725, #5758 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5732 `Al <- (Ba<=1, ID<=4, K<=1.5, Na<=0.3) [RHS<=1]` | #5868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5863 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #5764 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5765, #5768, #5787, #5788 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5766 `Al <- (Ba<=0, ID<=13, K<=0.4, Na<=0.3, Si<=0.7) [RHS<=1]` | #5767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5865 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5769, #5789, #5790 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #5934, #6053, #6075, #6149, #6326 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5895 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5935, #6055, #6061, #6077 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6338 `Al <- (Ca<=2, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #5896, #6310 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6065, #6071, #6259 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #5901 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #6067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6376 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6273, #6352, #6363 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5903 `Al <- (ID<=15, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #5988, #6070, #6096, #6300 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5906 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #6126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5907 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #6368 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #5909, #6125 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6268 `Al <- (ID<=10, Mg<=0.2, Na<=0) [RHS<=0.9]` | #5910, #5920, #5956, #6142, #6271, #6297, #6366, #6381 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #6108, #6191, #6210, #6278, #6340, #6346 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6350 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6216 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #5914, #5915, #5987 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6231 `Al <- (Ca<=1, ID<=15, K<=0.5, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5916, #6232 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5917 `Al <- (Ca<=2, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #5929, #5931 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5980 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5919 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #5961, #5978, #5979, #6360 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6001 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #5922, #5923 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5927, #5938, #6128, #6146, #6204, #6247, #6323, #6378 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5932 `Al <- (ID<=9, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #6234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #5999 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5937 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #6060, #6180, #6185, #6224 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5939, #6133 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #5940 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5944 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6295 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5946 `Al <- (Ca<=1, Mg<=1.5, Na<=0, Si<=0.5) [RHS<=0.9]` | #5957, #6100, #6194 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5951 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #5953, #6292, #6294 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5960 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0) [RHS<=0.9]` | #5994, #6102 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5963 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #5965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5964 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #5986, #6076, #6112 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6335 `Al <- (Ca<=1, ID<=15, Mg<=0, Si<=0.1) [RHS<=0.9]` | #5968, #6319 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5972, #6015, #6016, #6017, #6018, #6122, #6313, #6317 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #5975 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #6314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5981 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=0.9]` | #6114, #6359 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5983 `Al <- (Ba<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #5984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5990, #6184 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5991 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #6109, #6190, #6199, #6240, #6276, #6277, #6345 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5996 `Al <- (ID<=15, K<=0, Mg<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #6223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6225 `Al <- (Ca<=1, ID<=10, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=0.9]` | #5997, #6187 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6261, #6262, #6269 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6274 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6285 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6010, #6287, #6354 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6243 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #6013, #6019, #6020, #6201, #6242, #6318 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6014 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #6312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6021, #6104 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023, #6105, #6218 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106, #6219 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6028 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #6037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6057 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6058 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6173 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6063, #6172 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6064 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6165 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6068, #6074, #6367 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6069 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0, Na<=0.3) [RHS<=0.9]` | #6239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6072 `Al <- (Ca<=2, ID<=11, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6170, #6371 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6073 `Al <- (Ca<=2, ID<=13, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6078 `Al <- (Ba<=0, ID<=9, Mg<=1.5, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6079 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6251, #6253, #6254 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6080 `Al <- (Ba<=1, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6255, #6258 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6082 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6256, #6260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6085 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6301, #6302 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6086 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #6311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6186 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #6091, #6236 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6111 `Al <- (Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #6347 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6195 `Al <- (Ba<=1, K<=0, Na<=0, Si<=1.3, Type<=3) [RHS<=0.9]` | #6113 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6119 `Al <- (Ca<=1, ID<=9, K<=0.4, Na<=0.2) [RHS<=0.9]` | #6135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6245 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #6124, #6246, #6388 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6130 `Al <- (ID<=7, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #6161, #6226, #6370 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6131 `Al <- (ID<=10, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6134, #6250 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #6203, #6208 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6327 `Al <- (Ca<=2, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #6151 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6162 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #6181, #6182, #6189, #6217 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6334 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6167, #6372, #6387 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6188 `Al <- (Ca<=1, ID<=15, Mg<=0.3, Na<=0.6, Si<=0.1) [RHS<=0.9]` | #6373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6193 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6241 `Al <- (K<=1.5, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6200, #6343 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6228 `Al <- (K<=0.4, Si<=0, Type<=0) [RHS<=0.9]` | #6263, #6296 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6237 `Al <- (Ba<=1, Ca<=3, ID<=4, K<=1.5, Na<=0.2) [RHS<=0.9]` | #6282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6341 `Al <- (ID<=1, Na<=0.3, Type<=1) [RHS<=0.9]` | #6265, #6386 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6342 `Al <- (ID<=2, Na<=0.2, Type<=1) [RHS<=0.9]` | #6266, #6374 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6365, #6375 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6283 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6377 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #6284, #6286 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6430, #6531, #6706 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6391, #6432, #6433, #6459, #6461, #6494, #6496, #6665, #6667 | condizione ridondante × 9 |
| RHS=Al, soglia 0.8 | #6393 `Al <- (ID<=15, K<=0, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.8]` | #6537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6394 `Al <- (ID<=15, K<=0.3, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.8]` | #6536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6580 `Al <- (ID<=9, K<=0, Mg<=1.5, Na<=0.2) [RHS<=0.8]` | #6395, #6396, #6584, #6681 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6624 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #6397, #6647, #6648 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6400 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6539 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6472 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #6401, #6415, #6450, #6474, #6524, #6565, #6567, #6622, #6701 | condizione ridondante × 9 |
| RHS=Al, soglia 0.8 | #6742 `Al <- (Ca<=2, ID<=15, Na<=0) [RHS<=0.8]` | #6403, #6473, #6502, #6503, #6504, #6549, #6616, #6639, #6657, #6677, #6678, #6731, #6737 | condizione ridondante × 13 |
| RHS=Al, soglia 0.8 | #6599 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6404, #6420, #6465 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6421, #6466 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6406 `Al <- (Ca<=2, ID<=15, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6407, #6422 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6602 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #6408, #6467, #6642 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6608 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6409, #6411, #6426, #6428, #6468, #6470, #6603, #6644 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6427 `Al <- (ID<=10, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.5, Type<=0) [RHS<=0.8]` | #6410, #6429 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6414 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6545, #6586, #6636, #6707, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6607 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6598 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6418, #6643 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6721 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #6424, #6479, #6525, #6543, #6544, #6588, #6630, #6682, #6683, #6728 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #6436 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #6425, #6709 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6437 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6454, #6492, #6561, #6710 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6447 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #6499, #6568, #6619 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6448 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6623, #6698 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6471 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.8]` | #6452, #6453, #6519, #6520, #6521, #6522 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6455 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #6629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6572 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6508 `Al <- (K<=0.3, Mg<=1.5, Si<=0, Type<=0) [RHS<=0.8]` | #6458, #6495, #6497, #6498, #6515, #6523, #6618, #6621, #6675, #6717, #6719 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6609 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6469, #6601 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6477, #6585, #6617, #6672, #6693 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6480 `Al <- (Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.8]` | #6631, #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6669, #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6483 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #6688, #6733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6690 `Al <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6485, #6686, #6735 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6500, #6556, #6569, #6640, #6673 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6487 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6692 `Al <- (ID<=15, K<=1.3, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6490, #6554, #6610, #6615, #6691, #6740 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6620 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #6491 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6507 `Al <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #6557, #6727 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6517 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #6566 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6527 `Al <- (ID<=7, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6528 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6535, #6555, #6614 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6546 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6533, #6705 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6736 `Al <- (Ba<=0, ID<=15, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6547 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6550 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #6551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6582 `Al <- (ID<=9, K<=0.3, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #6576, #6679 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6578 `Al <- (Ca<=3, ID<=4, K<=0, Na<=0.2) [RHS<=0.8]` | #6583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6587 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.8]` | #6592, #6611 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6637 `Al <- (Ba<=0, ID<=15, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6704 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6689 `Al <- (ID<=1, K<=1.3, Na<=1.4, Si<=0.1) [RHS<=0.8]` | #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6747 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #6778, #6781, #6854, #6895, #6923 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6779, #6868, #7102 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6808 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6752, #7013, #7142 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6753 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6894, #6980, #6983, #7075 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6822 `Al <- (Ba<=0, Ca<=1, ID<=15, Na<=0) [RHS<=0.7]` | #6755, #6818, #6865, #6866, #6890, #6891, #6936, #6949, #6950, #6952, #6976, #6977, #6978, #7008, #7020, #7032, #7057, #7072, #7128 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6848 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #6758, #6769, #6849, #6987, #7033 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #7004 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6759, #6773 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6991 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6760, #6767, #6775 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6783 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.7]` | #6761, #6768, #6770, #6813 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #7079 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #6765, #6899, #6984, #7023, #7121, #7143 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #6766 `Al <- (ID<=13, K<=0, Mg<=0, Na<=0.3, Si<=0.7, Type<=0) [RHS<=0.7]` | #7034, #7036 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6921 `Al <- (Ba<=1, ID<=13, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6772, #6811, #6812 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7114 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #6774, #6913, #6929 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7107 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #6776 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6782 `Al <- (ID<=1, K<=1.3, Mg<=0, Si<=0.2) [RHS<=0.7]` | #6916 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6790 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.1, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6789, #6873, #7061 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7047 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #6794, #6795, #6817, #6831, #6872, #6884 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #6819 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #6796, #6797, #6820, #6832, #6876, #6877, #6878, #6888, #6889 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #7011 `Al <- (K<=0, Na<=0, Si<=0.7, Type<=0) [RHS<=0.7]` | #6803, #6847, #6851, #7104 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #6815, #6970, #6971 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6814, #6885, #6945, #7100, #7101 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6927 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6816, #6883 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6824 `Al <- (ID<=1, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=0.7]` | #6900, #7119 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6965, #7018, #7076 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #6911, #6943, #7019, #7024, #7092 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #7055, #7138 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6833 `Al <- (Ca<=2, ID<=15, Na<=0, Si<=0.7) [RHS<=0.7]` | #6852, #6940, #7127 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7085, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7091, #7133 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6932, #7089, #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6844, #6944, #7086, #7132 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6843 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #7080, #7095, #7129 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #7073 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6901, #6961, #7081 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7084 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6855, #6902 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6856 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7001 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6880 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6982 `Al <- (ID<=3, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.7]` | #6892, #6986 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6896 `Al <- (ID<=8, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6912, #6924, #7005 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6897 `Al <- (ID<=15, K<=1.3, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6930, #6992, #6994 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6904, #6926, #7006 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6908 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7083 `Al <- (ID<=10, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #6909 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7088 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6910, #6939 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7074 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6915 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6920 `Al <- (Ba<=1, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #6963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6925 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #7098 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6928 `Al <- (Ba<=1, ID<=1, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #6993, #7103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7134 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6941 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7135 `Al <- (Ba<=0, ID<=13, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #6942, #7028 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7021 `Al <- (Ba<=0, ID<=9, K<=0.1, Na<=0.2, Si<=1) [RHS<=0.7]` | #6979, #7025, #7037 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7027 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7071 `Al <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #7038 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7078 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #7122 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7171 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #7176, #7185, #7208, #7253, #7354, #7362, #7452, #7519, #7527 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7324 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #7173, #7175, #7209, #7210, #7256, #7361 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7179 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #7220, #7249, #7383, #7388, #7473, #7506, #7550, #7554 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #7186 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0, Si<=0.5) [RHS<=0.6]` | #7223, #7244, #7352, #7480, #7555 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7187, #7257, #7356, #7359, #7373, #7481, #7509, #7528 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7490, #7495 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7195 `Al <- (Ca<=2, ID<=15, Mg<=1.5, Na<=0, Si<=0.2) [RHS<=0.6]` | #7198, #7222, #7225, #7227, #7311, #7420, #7460, #7484, #7504, #7538 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7202 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #7462, #7483, #7516 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7261 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7444 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #7213, #7216, #7282 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7218 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #7470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7224 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #7263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7228 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #7327, #7360 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7377 `Al <- (Ba<=0, ID<=10, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #7237, #7381, #7382, #7406 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7371 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7239, #7402 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7240 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #7243, #7404, #7405, #7410 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7300 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7242, #7329, #7411, #7441 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7258 `Al <- (Ba<=0, ID<=5, K<=0.3, Na<=0.1, Si<=1) [RHS<=0.6]` | #7274, #7307 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7279 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #7292, #7298, #7378, #7379, #7403, #7496 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7294 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.6]` | #7431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7295 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.3, Type<=0) [RHS<=0.6]` | #7369, #7372, #7430 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7493 `Al <- (Ba<=0, ID<=15, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7296, #7331, #7507 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7297, #7303, #7485 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7497 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #7301, #7440 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7503 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #7302, #7330, #7432 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7539 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7479, #7526 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7355 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #7453, #7464 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7357 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0) [RHS<=0.6]` | #7363, #7488, #7518, #7531 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7419 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7502 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7618, #7765, #7806, #7812, #7844 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7840 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7595 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #7641, #7839 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7599 `Al <- (Ba<=0, ID<=10, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #7603, #7616, #7623, #7647, #7649, #7709, #7713, #7774, #7778, #7788, #7810, #7831, #7845, #7852, #7854, #7875, #7879 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #7614 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #7841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7615 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #7708, #7823 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7627 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0, Si<=0.5) [RHS<=0.5]` | #7648, #7663, #7741, #7858, #7892 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7747 `Al <- (ID<=10, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7631, #7824 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7645 `Al <- (ID<=12, K<=0, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.5]` | #7673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7646 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.5]` | #7674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7842 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #7705, #7771 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7749 `Al <- (ID<=10, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #7752, #7760, #7802, #7804, #7805, #7815, #7817, #7827, #7834, #7855, #7864, #7868, #7872 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7751 `Al <- (ID<=4, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #7819, #7865 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7850 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #7770 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7838 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #7779, #7783, #7887 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7813 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #8034, #8045, #8058 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #7908 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #8035, #8059, #8068 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #7926 `Al <- (ID<=14, K<=0, Mg<=0, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.4]` | #7946, #7947 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #7993 `Al <- (ID<=8, K<=0.2, Na<=0.2, Si<=0) [RHS<=0.4]` | #7996, #8032, #8039, #8040, #8044, #8046, #8050, #8056 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #8102 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #8132, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8253 `Si <- (Al<=0, Ca<=1, Mg<=1.5, Na<=1.1, Type<=0) [RHS<=1.5]` | #8264, #8274, #8276, #8305 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.5 | #8474 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.5]` | #8255, #8257, #8507 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8630 `Si <- (Al<=0.1, Ca<=2, ID<=15, Mg<=0) [RHS<=1.5]` | #8259, #8288, #8658 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8261 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.5]` | #8262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8272 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8415, #8480 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8279 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.5]` | #8488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8280 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8642 `Si <- (Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.5]` | #8281, #8282, #8296, #8301, #8302, #8348, #8414, #8452, #8478, #8479, #8494, #8514, #8516, #8639, #8640, #8641 | condizione ridondante × 11; sbilanciata × 5 |
| RHS=Si, soglia 1.5 | #8353 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1.5]` | #8283, #8297, #8299, #8300, #8303, #8304, #8344, #8371, #8439, #8483, #8526, #8559, #8628, #8647 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8491 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8285 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.1, Mg<=0) [RHS<=1.5]` | #8443, #8580, #8602 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8453 `Si <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8287, #8477 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8290, #8323, #8473, #8638 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8291 `Si <- (Al<=1.4, Ba<=0, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8424 `Si <- (Al<=1.1, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8295, #8337, #8376, #8377, #8518, #8527 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8298 `Si <- (Al<=0, Ca<=1, K<=0.4, Mg<=0.7, Type<=3) [RHS<=1.5]` | #8363 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8315 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8317, #8318, #8319, #8324, #8328, #8333, #8338, #8374 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8614 `Si <- (Al<=0.1, Ca<=1, Mg<=0.1, Na<=0.8) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8430 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8427 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8327 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8356 `Si <- (Ca<=1, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=1.5]` | #8331, #8607 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8606 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.6) [RHS<=1.5]` | #8332, #8464, #8467, #8470, #8608, #8612 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8545 `Si <- (Al<=0, Ca<=1, ID<=5) [RHS<=1.5]` | #8346, #8370, #8387, #8451, #8497, #8529, #8590, #8600, #8621, #8629, #8631, #8632 | condizione ridondante × 12 |
| RHS=Si, soglia 1.5 | #8354 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8448, #8459 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8651, #8652 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8499 `Si <- (Ca<=0, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8361, #8505 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8368 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8383, #8426, #8428, #8610 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8380 `Si <- (Al<=0.1, Ca<=2, K<=0.4, Mg<=0) [RHS<=1.5]` | #8433, #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8386 `Si <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.5]` | #8404 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8389 `Si <- (Al<=0.2, Ba<=2, Mg<=0, Na<=1, Type<=0) [RHS<=1.5]` | #8581, #8603 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8396 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.7, Na<=0.9, Type<=1) [RHS<=1.5]` | #8402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8397 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8418 `Si <- (Ca<=1, ID<=15, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8431 `Si <- (Al<=0.7, K<=1.5, Mg<=0.3, Na<=0.2) [RHS<=1.5]` | #8592, #8609 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8538 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #8444, #8567, #8568, #8623 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8484 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8575 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=9, Mg<=0.3, Na<=1.1) [RHS<=1.5]` | #8449, #8574, #8583 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8454 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8458 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.5]` | #8537, #8573, #8622 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8460, #8461, #8601 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8472 `Si <- (Al<=0.2, Ba<=2, Ca<=1, Mg<=0.1, Na<=0.8) [RHS<=1.5]` | #8570, #8571, #8636 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8653 `Si <- (Al<=0.1, Ca<=1, ID<=5, Mg<=0.6, Na<=1.2) [RHS<=1.5]` | #8482, #8654, #8655 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8485, #8535, #8542, #8625 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8493 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8566 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8503 `Si <- (Ca<=2, K<=0, Mg<=0.4, Na<=0.8, Type<=3) [RHS<=1.5]` | #8513, #8525 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8530, #8531 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8558 `Si <- (Al<=0.3, Ba<=2, Ca<=1, Mg<=0, Na<=1.1, Type<=1) [RHS<=1.5]` | #8572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8582 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=15, Mg<=1.5, Na<=0.9) [RHS<=1.5]` | #8588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8589 `Si <- (Al<=1.1, K<=0, Na<=0) [RHS<=1.5]` | #8627 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8624 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=4, K<=0.7, Na<=1.1) [RHS<=1.5]` | #8626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8645 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=1.5, Na<=0.9) [RHS<=1.5]` | #8657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8661 `Si <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.3, Type<=3) [RHS<=1.4]` | #8670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8672 `Si <- (Al<=1.2, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8754 `Si <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8682, #8692, #8781, #8820 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8739 `Si <- (Al<=0, ID<=15, Mg<=0.3, Na<=1.5) [RHS<=1.4]` | #8686, #8765, #8811, #8868, #8895, #8897 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8705 `Si <- (Ba<=0, Ca<=0, K<=0.1, Mg<=0.7, Na<=0.6, Type<=3) [RHS<=1.4]` | #8752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8707, #8708, #8726, #8730 | condizione ridondante × 4 |
| RHS=Si, soglia 1.4 | #8710 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1.5, Na<=0.8) [RHS<=1.4]` | #8733, #8735, #8736 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8880 `Si <- (Al<=0.2, Ca<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8711, #8718, #8721, #8722, #8728, #8804, #8805, #8806, #8882, #8883, #8892 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8712, #8713, #8727, #8732, #8884 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8715 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=0.5, Na<=1.3) [RHS<=1.4]` | #8734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8729, #8789 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8742 `Si <- (Ca<=3, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #8740, #8837 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8890 `Si <- (Al<=0.9, Ca<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #8741, #8809 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8744 `Si <- (Al<=0.1, Ca<=1, K<=0.4, Mg<=1.5, Na<=0.7, Type<=0) [RHS<=1.4]` | #8750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8851 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8773 `Si <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #8901, #8903 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8782, #8886 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8787 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8891 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8887 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8802 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8902, #8906 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8836 `Si <- (K<=0, Mg<=0.4, Na<=0.4, Type<=3) [RHS<=1.4]` | #8822, #8845 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8843 `Si <- (Al<=0.1, K<=0.4, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.4]` | #8844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8856 `Si <- (Al<=0.2, Ba<=0, ID<=15, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.4]` | #8870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8920 `Si <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #8922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8924, #8929 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8927 `Si <- (Al<=0, Ca<=1, Mg<=0.9, Na<=0.5, Type<=0) [RHS<=1.3]` | #8928, #8949, #8950, #8973 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8930, #9268 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8933 `Si <- (Ca<=1, ID<=15, Mg<=0.9, Na<=0.3) [RHS<=1.3]` | #9055, #9063, #9142, #9258 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #9064, #9143 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9113 `Si <- (ID<=4, K<=0.5, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #8937, #9020, #9104, #9105, #9114, #9115, #9153, #9165, #9170, #9202, #9208, #9316 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9100 `Si <- (Ca<=1, ID<=3, K<=0.2, Na<=0.6) [RHS<=1.3]` | #8939, #9103, #9116 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8942 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1.3]` | #8977, #9186 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8946 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.8, Type<=0) [RHS<=1.3]` | #9146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9117 `Si <- (Al<=0, Ca<=1, Na<=0.4, Type<=0) [RHS<=1.3]` | #8952 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8956 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #9030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8957 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0.4) [RHS<=1.3]` | #8958, #8960, #8974, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8959, #8962, #8970, #8971, #8972, #9198 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #8961, #9096, #9236, #9237, #9257 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965, #8966, #8969 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8975, #9027, #9078, #9107, #9284, #9286 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8976 `Si <- (Al<=0, Na<=0.3, Type<=0) [RHS<=1.3]` | #9269 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #8983, #8984, #8985, #8993, #9005, #9010, #9248, #9279, #9280 | condizione ridondante × 9 |
| RHS=Si, soglia 1.3 | #9216 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.3]` | #8986, #8988, #8994, #9009, #9125, #9127, #9129, #9222, #9250, #9281, #9282, #9287 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.3 | #8998 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.8) [RHS<=1.3]` | #9000, #9240 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9001 `Si <- (Al<=0.9, Ca<=1, K<=0.7, Mg<=0, Na<=0.4) [RHS<=1.3]` | #9003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9131 `Si <- (Ca<=0, Mg<=0.9, Na<=0.2) [RHS<=1.3]` | #9004, #9026, #9183, #9187, #9290 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #9230 `Si <- (Ca<=1, ID<=3, K<=0) [RHS<=1.3]` | #9011, #9013, #9060, #9066, #9068, #9112 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9215 `Si <- (Al<=0, Ca<=1, ID<=4) [RHS<=1.3]` | #9015, #9016, #9019, #9043, #9044, #9080, #9088, #9149, #9188, #9197, #9264, #9315 | condizione ridondante × 12 |
| RHS=Si, soglia 1.3 | #9017 `Si <- (Al<=0.2, ID<=9, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9228 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9073 `Si <- (Al<=1.1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9024, #9191 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9135, #9292 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9028 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.5) [RHS<=1.3]` | #9212 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9034 `Si <- (Al<=0.1, Ca<=1, K<=0, Mg<=1.1, Na<=0.8, Type<=1) [RHS<=1.3]` | #9042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9040 `Si <- (Al<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.3]` | #9041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9225 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9061 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9077 `Si <- (Al<=0.7, K<=1.5, Mg<=0.3, Na<=0.1) [RHS<=1.3]` | #9267, #9291 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9085 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.5) [RHS<=1.3]` | #9168 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9093 `Si <- (Al<=0.2, Ba<=0, Ca<=3, ID<=11, K<=0, Mg<=0.4) [RHS<=1.3]` | #9094, #9270 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9124 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.2, Na<=1.5) [RHS<=1.3]` | #9095 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9098 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.2) [RHS<=1.3]` | #9272 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9099 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.3]` | #9163 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9118 `Si <- (Al<=0.2, ID<=15, K<=0.1, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.3]` | #9133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9121 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9251 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9172, #9181 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9148 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.7) [RHS<=1.3]` | #9209, #9313 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9322 `Si <- (Ca<=4, Fe<=0, ID<=15, K<=0.5, Na<=0) [RHS<=1.3]` | #9162, #9323 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9169 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9171, #9235 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9173 `Si <- (Ca<=1, K<=0.3, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9260 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9190 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9174 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9177 `Si <- (Ca<=0, K<=0.1, Mg<=0.1, Na<=0.8, Type<=3) [RHS<=1.3]` | #9180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9178 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9265 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.3]` | #9192 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9193 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9201, #9275 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9194 `Si <- (Al<=0.1, K<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.3]` | #9196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9227 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9243 `Si <- (Al<=1.4, Ba<=0, Ca<=1, K<=0.1, Mg<=0, Na<=0.6) [RHS<=1.3]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9298 `Si <- (Al<=0, Ca<=4, ID<=11, Mg<=0.3) [RHS<=1.3]` | #9300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9437, #9643, #9730, #9770 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9328 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #9426 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9700 `Si <- (Al<=0.6, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.2]` | #9331 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9540 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.2]` | #9332, #9391, #9596, #9728 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9509 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #9334, #9456, #9694, #9696, #9747 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #9335 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9458, #9548 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9336 `Si <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9409, #9515 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9337 `Si <- (Ca<=2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9403, #9512 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9338 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9645 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #9340 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9346 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.3, Type<=5) [RHS<=1.2]` | #9373 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9350 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.2]` | #9351, #9587, #9588, #9627 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9352 `Si <- (Al<=0.3, Ca<=4, ID<=1, K<=0, Mg<=0.4) [RHS<=1.2]` | #9705 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9353 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #9354, #9363, #9586 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9712 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.1) [RHS<=1.2]` | #9356, #9495, #9677, #9679, #9692 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9753 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.7, Na<=0.6) [RHS<=1.2]` | #9359, #9757 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9366 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9360, #9384, #9680, #9684 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9364, #9438 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9649 `Si <- (Al<=0.1, Ca<=0, K<=1.5, Na<=0.3) [RHS<=1.2]` | #9365, #9378, #9379, #9385, #9388, #9650, #9651, #9681, #9719 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9369 `Si <- (Al<=0, Na<=0.2, Type<=0) [RHS<=1.2]` | #9370, #9371, #9522 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382, #9726 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9383 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9652 `Si <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.2]` | #9387, #9682, #9725 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9390 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9398 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9400, #9510 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9530 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9755 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9405 `Si <- (Al<=0, ID<=5, Mg<=0.3, Na<=1.5) [RHS<=1.2]` | #9406, #9408, #9431, #9432, #9490, #9620, #9740, #9741 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9738 `Si <- (Al<=0.1, Ba<=1, Ca<=1, ID<=2) [RHS<=1.2]` | #9407, #9491, #9742, #9744, #9745 | sbilanciata × 5 |
| RHS=Si, soglia 1.2 | #9410 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9462, #9513, #9590, #9614, #9636, #9763 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9416, #9469, #9475, #9606 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9612, #9631 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9630, #9640 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9629 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9440 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9576 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.2]` | #9441, #9737 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9748 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549, #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9635, #9698 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9465 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9470, #9542 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9472 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9688 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9473 `Si <- (Al<=0, K<=0.4, Mg<=0.2, Na<=0.5) [RHS<=1.2]` | #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9574 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9476 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9480 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9481 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9625 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9556, #9639 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9718 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Mg<=0) [RHS<=1.2]` | #9494, #9678, #9693 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9699 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9503 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #9506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9508, #9557 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9514 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9553, #9561 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9526 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9528, #9686 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9527 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9621 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1.2]` | #9533 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9573 `Si <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9534, #9539, #9566, #9572, #9653, #9654, #9673, #9709, #9736, #9772, #9773, #9774 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9541 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #9599 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9660 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=1.2]` | #9543 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9550 `Si <- (Al<=0.4, Ca<=1, ID<=13, K<=0, Na<=0.4) [RHS<=1.2]` | #9552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9555 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.7, Na<=0.2) [RHS<=1.2]` | #9638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9558 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9581 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9562, #9582 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9563 `Si <- (Al<=0.2, Ca<=1, ID<=15, K<=0, Na<=0.4) [RHS<=1.2]` | #9628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9746 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #9565, #9585 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9584 `Si <- (Al<=0.2, ID<=15, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9579, #9583 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9580 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9676, #9689 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9601 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9661 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9605 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9618 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9624 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #9626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9776 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.3, Type<=0) [RHS<=1.1]` | #9876 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9784 `Si <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.1]` | #10029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9878 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877, #10035 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9792 `Si <- (Al<=0.7, Ca<=1, Mg<=1.5, Na<=0, Type<=1) [RHS<=1.1]` | #10002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10014 `Si <- (K<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #9793, #9939, #10036 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9940 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9794, #9935, #10016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9863, #9931 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9797 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9866, #9932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9867 `Si <- (Al<=1.2, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9801, #9806, #9936 | sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9808 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9864 `Si <- (Al<=1.1, ID<=4, Mg<=0, Na<=0.5) [RHS<=1.1]` | #9809, #9941, #9995, #10021, #10024, #10072 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9833 `Si <- (Al<=0.6, K<=0, Na<=0, Type<=1) [RHS<=1.1]` | #9810 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9816 `Si <- (Al<=0, Ca<=1, K<=0.3, Na<=0.5, Type<=0) [RHS<=1.1]` | #9881 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9951 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #9818, #9996 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9912 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=0.8) [RHS<=1.1]` | #9821 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9973, #10093 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9832 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #10039 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9834 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #9835, #10052 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #10046 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.1]` | #9838, #9839, #9840, #9845, #9846, #9849, #9851, #9856, #10047, #10064, #10088 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9842 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #10062, #10063 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10012 `Si <- (K<=0, Mg<=0, Na<=0.4, Type<=3) [RHS<=1.1]` | #9852, #9916, #10040 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9859 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0.8) [RHS<=1.1]` | #9868, #9945, #9952, #9990, #9991, #9994, #10080 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9949 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9870 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9871 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #10015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10037 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #9884, #10041 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9886 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #9929 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9891 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0, Na<=0.6) [RHS<=1.1]` | #9892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9955 `Si <- (Ca<=1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9894, #9910, #10010 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10018 `Si <- (Ba<=2, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1.1]` | #9901, #10057, #10076, #10077, #10103 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9930 `Si <- (ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.1]` | #9902, #9920 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9907 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9914, #9946 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9908 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9915 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9919 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #9979 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9981, #9987 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9923 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #9934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9924 `Si <- (Ca<=1, ID<=13, K<=0, Na<=0.2) [RHS<=1.1]` | #9982, #10043 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9942 `Si <- (ID<=4, K<=1.5, Mg<=0, Na<=0.4) [RHS<=1.1]` | #10105 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9943 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #10084, #10086 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9988 `Si <- (Al<=0.2, ID<=5, K<=0, Mg<=0, Na<=1.5) [RHS<=1.1]` | #9957, #9993 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9960 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #9964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9984 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10013 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #10031 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10026 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10079 `Si <- (Al<=0.1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.1]` | #10027 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10248, #10389, #10437, #10439 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10198 `Si <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1]` | #10110, #10194, #10275, #10496 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10111, #10399, #10404 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10116, #10257, #10403, #10422 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10117 `Si <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1]` | #10415 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10173 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10125, #10292, #10510, #10531 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10126 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.1) [RHS<=1]` | #10351 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10129, #10165, #10516 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10131 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #10177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10133 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #10174, #10175, #10201, #10332 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10440 `Si <- (ID<=14, K<=0.1, Na<=0) [RHS<=1]` | #10134, #10179 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10168 `Si <- (ID<=15, K<=0.4, Mg<=0, Na<=0.2) [RHS<=1]` | #10138, #10261, #10268, #10350, #10456 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10364 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #10140, #10267, #10455 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10144 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #10142, #10143, #10180, #10270, #10363, #10454 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1 | #10145 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #10269, #10395, #10519 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10149 `Si <- (Ca<=2, ID<=15, Mg<=0, Na<=0.1) [RHS<=1]` | #10167, #10368 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10151 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10169, #10390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10153, #10181, #10391 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10170 `Si <- (ID<=2, K<=1.5, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10155, #10158, #10383 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10156 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1]` | #10172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10163 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10280 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176, #10524 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10271 `Si <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #10185, #10191, #10272, #10273, #10274, #10397, #10407, #10491, #10495 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10186 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #10190, #10428 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10266 `Si <- (Al<=0, Na<=0, Type<=3) [RHS<=1]` | #10196 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10199 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #10285, #10324, #10327, #10328 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #10388 `Si <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4) [RHS<=1]` | #10200 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10204 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10205 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10348, #10358 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10366 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1]` | #10206, #10278, #10330, #10367, #10381, #10382, #10400, #10541, #10543, #10544 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10207 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10210, #10484 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10387 `Si <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #10213, #10245, #10246, #10457 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10329 `Si <- (Al<=0.3, ID<=4, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1]` | #10234, #10281, #10293, #10322 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10239 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.2) [RHS<=1]` | #10559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10545 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #10247, #10560 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10319 `Si <- (K<=0, Mg<=0.3, Na<=0) [RHS<=1]` | #10249, #10305, #10336, #10394, #10413, #10438, #10446, #10467, #10468, #10469, #10511, #10533, #10557, #10568, #10569 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10254 `Si <- (Al<=0.2, ID<=15, K<=0.2, Na<=0) [RHS<=1]` | #10392, #10564 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10506 `Si <- (Al<=0.6, Ca<=0, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10255, #10316, #10470 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10349, #10398 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10289 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0, Na<=0.3) [RHS<=1]` | #10290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10501 `Si <- (Al<=0.3, Ca<=0, Mg<=0.2, Na<=0.3) [RHS<=1]` | #10315 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10334, #10462 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10331 `Si <- (Al<=0.3, ID<=5, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #10326, #10396 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10365 `Si <- (Al<=0.3, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #10335, #10546 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10354 `Si <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10532 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10369 `Si <- (Al<=0.6, ID<=15, Mg<=0, Na<=0.2) [RHS<=1]` | #10406 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10375, #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10493 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10410 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10513 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Na<=0.3) [RHS<=1]` | #10527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10552 `Si <- (Al<=0, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=1]` | #10555, #10558 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10593 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #10580, #10604, #10605, #10762, #10769 | sbilanciata × 5 |
| RHS=Si, soglia 0.9 | #10757 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #10581, #10602, #10796, #10867 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10595, #10603 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10767 `Si <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10589, #10617, #10621, #10687, #10725, #10785, #10792 | condizione ridondante × 7 |
| RHS=Si, soglia 0.9 | #10601 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #10590 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10591 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10597, #10598, #10610, #10763 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10594 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10599, #10741, #10752, #10755 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10596 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10611, #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10600 `Si <- (ID<=15, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10606 `Si <- (ID<=5, K<=1.5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10607 `Si <- (ID<=1, K<=0, Mg<=0, Na<=0.8) [RHS<=0.9]` | #10683 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10609 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10620 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #10689, #10728 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10673 `Si <- (Al<=0.3, Ca<=1, ID<=5, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10631 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10675 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=0.9]` | #10652, #10694, #10719 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10657 `Si <- (Al<=0.8, Ca<=1, ID<=15, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10659 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0, Na<=0.7) [RHS<=0.9]` | #10711, #10782, #10794, #10812 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10765 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #10660, #10679, #10685, #10721, #10722, #10729, #10772, #10776, #10852 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10713 `Si <- (Al<=0.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10661 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10714 `Si <- (Al<=0.3, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10662 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10874 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #10672, #10715 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10684 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #10693, #10720 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10710 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10716 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10764 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #10726, #10777 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10815 `Si <- (ID<=5, Mg<=0, Na<=0) [RHS<=0.9]` | #10756 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10768 `Si <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.5) [RHS<=0.9]` | #10787 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10774 `Si <- (Al<=0.2, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.9]` | #10872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11101 `Si <- (ID<=3, K<=0.7, Na<=0) [RHS<=0.8]` | #10886, #10905, #10911, #10913, #10915, #10920, #11077, #11102 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10887 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #10903, #10972, #11105 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10889, #10910, #11216 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10890 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #10990, #11206 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10904 `Si <- (Ca<=1, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11103 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #10912, #10921 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181, #11186 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10917 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.1) [RHS<=0.8]` | #10918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10992 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #10925, #10993, #11027, #11088 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11212 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.3) [RHS<=0.8]` | #10944, #11201, #11209 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10946 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11013, #11059, #11164 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10947 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #11016, #11125 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #10948, #11115 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10955 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #10949, #11099, #11117, #11123, #11124, #11127, #11168 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 0.8 | #10951 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #11131 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #11014, #11057, #11063, #11165 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #10959 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #11065 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10960 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #10965, #10968, #11040, #11089, #11175, #11176, #11223 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #11074 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.8]` | #10979, #10986, #10987, #11019, #11020, #11026, #11075, #11076, #11199, #11208, #11210 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #10980 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.2) [RHS<=0.8]` | #11000, #11029 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10988, #11022, #11030, #11211 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #11024 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #10989, #11031 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11068 `Si <- (Al<=0.1, ID<=13, Mg<=0, Na<=0.5) [RHS<=0.8]` | #11017, #11025, #11028 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11055 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11221 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11058 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #11122, #11157 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11070 `Si <- (Al<=0.1, ID<=7, Mg<=0, Na<=0.7) [RHS<=0.8]` | #11072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #11219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11109 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #11111, #11112, #11126, #11129, #11159, #11160, #11162, #11171, #11173 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Si, soglia 0.8 | #11110 `Si <- (Al<=0.2, Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #11113, #11158 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11224 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #11305 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11226 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11228, #11233, #11277 | condizione ridondante × 3 |
| RHS=Si, soglia 0.7 | #11298 `Si <- (Al<=0.5, ID<=5, Mg<=0, Na<=0) [RHS<=0.7]` | #11230 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11249 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #11237, #11238, #11241, #11242, #11258, #11262, #11273, #11314, #11315 | condizione ridondante × 9 |
| RHS=Si, soglia 0.7 | #11299 `Si <- (Al<=0.3, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11245, #11266, #11276, #11280, #11286, #11290 | condizione ridondante × 6 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11297 `Si <- (Al<=0.2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11267, #11279, #11285, #11288 | condizione ridondante × 4 |
| RHS=Si, soglia 0.7 | #11275 `Si <- (Al<=0.7, ID<=13, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.7]` | #11289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11300 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #11278 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11304 `Si <- (Al<=0.2, ID<=12, Mg<=1.5, Na<=0) [RHS<=0.7]` | #11309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11321 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #11344, #11359, #11404 | condizione ridondante × 3 |
| RHS=Si, soglia 0.6 | #11380 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #11323, #11330, #11384 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11382 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11325, #11331 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11381 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #11333, #11335, #11342, #11356, #11363, #11385, #11410 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11372 `Si <- (Al<=0.5, ID<=4, Mg<=0, Na<=0) [RHS<=0.6]` | #11334, #11357, #11358, #11362, #11386, #11398 | condizione ridondante × 6 |
| RHS=Si, soglia 0.6 | #11352 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #11337, #11360, #11364 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #11402 `Si <- (Al<=0.1, Ca<=1, ID<=15, Na<=0) [RHS<=0.6]` | #11340, #11390 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11341 `Si <- (Al<=0.1, ID<=15, K<=1.3, Na<=0) [RHS<=0.6]` | #11346, #11347, #11355, #11392 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11343 `Si <- (Al<=0.6, ID<=12, K<=0.1, Na<=0) [RHS<=0.6]` | #11350, #11396 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11345 `Si <- (Al<=0.2, ID<=12, K<=0.2, Na<=0) [RHS<=0.6]` | #11354, #11365, #11367, #11409 | condizione ridondante × 4 |
| RHS=Si, soglia 0.6 | #11370 `Si <- (Al<=0.2, ID<=4, Mg<=0, Na<=0.1) [RHS<=0.6]` | #11371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11373 `Si <- (Al<=0.1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #11374, #11403 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #11461 `Si <- (Al<=0.3, ID<=13, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.5]` | #11415, #11468, #11481, #11495 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #11436 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #11450, #11452, #11463, #11482, #11498 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11441 `Si <- (Al<=0.3, ID<=1, K<=0, Na<=0.1) [RHS<=0.5]` | #11442, #11453, #11455, #11456, #11457, #11464, #11467, #11471, #11472, #11473, #11474, #11475, #11479, #11483, #11497 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.4 | #11552 `Si <- (Al<=0.2, ID<=3, Mg<=0.4, Na<=0) [RHS<=0.4]` | #11524, #11528, #11533, #11537, #11538, #11553 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11679 `K <- (Ca<=3, Mg<=1.3, Na<=1.5, Si<=1.5, Type<=1) [RHS<=1.5]` | #11608, #11678 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11682 `K <- (Al<=1.5, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11609, #11621, #11655, #11677 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11658 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11648 `K <- (Al<=1.3, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.5]` | #11612, #11647 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11614 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11617, #11618 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11626, #11627, #11662, #11668, #11674 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11625 `K <- (Al<=0.5, Na<=0.1, Type<=4) [RHS<=1.5]` | #11664, #11667 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11628 `K <- (Al<=1.1, Ba<=0, Na<=0.1, Type<=2) [RHS<=1.5]` | #11629, #11642 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11630, #11636, #11637, #11653 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11644 `K <- (Al<=0.8, Ba<=1, ID<=4, Type<=0) [RHS<=1.5]` | #11631, #11635 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11646 `K <- (Al<=0.5, ID<=4, Mg<=1.5) [RHS<=1.5]` | #11632, #11634, #11645, #11673 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639, #11672 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11650, #11652, #11688 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11656 `K <- (Al<=0.2, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11657 `K <- (Al<=0.4, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11689 `K <- (Fe<=0, ID<=2, Na<=0.2) [RHS<=1.4]` | #12186 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11808 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11692 `K <- (Al<=1.4, ID<=15, Na<=0) [RHS<=1.4]` | #12179, #12182 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12175 `K <- (ID<=7, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11693, #11737, #11782 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11712, #11870, #11980 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11696 `K <- (Al<=1.4, ID<=3, Na<=0.1) [RHS<=1.4]` | #11996, #12185 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11970 `K <- (Ca<=2, Mg<=0.8, Na<=1.5, Type<=1) [RHS<=1.4]` | #11697, #11698, #11722, #11745, #11751, #11753, #11772, #11773, #11830, #11834, #11954, #12010, #12023, #12044, #12045, #12046, #12053, #12054, #12057, #12063, #12064, #12115, #12116 | condizione ridondante × 16; sbilanciata × 7 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11714, #11754, #11761, #11829, #11853, #11969, #11971, #11973, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12090 `K <- (Al<=0.6, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #11700, #11701, #12068 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11702, #11732, #11760, #11826, #12029, #12048, #12065, #12067, #12117, #12119 | condizione ridondante × 10 |
| RHS=K, soglia 1.4 | #12099 `K <- (Al<=1, Ca<=3, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #11703, #12103, #12154 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12164 `K <- (Al<=0.5, Mg<=0.7, Na<=0.5, Si<=1) [RHS<=1.4]` | #11704, #11835, #12169 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #11975, #12062 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11920 `K <- (Al<=0.4, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #11706, #11958 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11708 `K <- (Al<=0.5, Na<=0.1, Si<=1) [RHS<=1.4]` | #11823, #11866, #11956, #12166 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11710 `K <- (Al<=0.6, Na<=0, Si<=1.5) [RHS<=1.4]` | #11918, #11926, #11950, #11957, #11964, #11968, #12013, #12014, #12056, #12070, #12100, #12162 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11715, #11731, #11786, #11791, #11793, #11827, #11846, #11881, #11960, #12005, #12084, #12085, #12086, #12127, #12172 | condizione ridondante × 15 |
| RHS=K, soglia 1.4 | #11995 `K <- (ID<=2, Mg<=1.5, Na<=0.2) [RHS<=1.4]` | #11716 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11861 `K <- (Ca<=5, ID<=2, Si<=1.4) [RHS<=1.4]` | #11717, #11794, #11961, #11972, #11983, #11993, #12171, #12187 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11718 `K <- (Mg<=0.2, Na<=0) [RHS<=1.4]` | #11925 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11864, #11865 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721, #11919, #12019, #12022, #12110, #12135 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11967 `K <- (Ca<=4, Fe<=0, ID<=4, Na<=1.5, Si<=1.5) [RHS<=1.4]` | #11723, #11836, #11867, #11938 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11878 `K <- (Ca<=2, ID<=15, Na<=0.9, Type<=0) [RHS<=1.4]` | #11725, #11888, #11889, #12009 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11948, #12059, #12113 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11839 `K <- (Ca<=3, ID<=15, Na<=1, Si<=0.2) [RHS<=1.4]` | #11729, #12087 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11730, #11812, #11942 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11733, #11739, #11742, #11749, #11750, #11752, #11774, #11815, #11816, #11824, #11887, #11966, #12027, #12028, #12049, #12072, #12078, #12080, #12089, #12114, #12141 | condizione ridondante × 19; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11734 `K <- (Al<=0.8, Ba<=1, ID<=4, Na<=0.3) [RHS<=1.4]` | #11780, #11807, #11906 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11736 `K <- (Al<=0.2, Ba<=1, ID<=4, Na<=1.2) [RHS<=1.4]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11738 `K <- (Al<=0.8, Si<=0.1, Type<=0) [RHS<=1.4]` | #11917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #12096, #12101, #12147, #12148 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11743 `K <- (Ca<=5, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=1.4]` | #11747, #12149, #12150 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #11744, #12153 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11770 `K <- (Al<=0.7, Mg<=0.1, Si<=0.6) [RHS<=1.4]` | #11746 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12066, #12098, #12122, #12155 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11755, #11820, #11943, #11985 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12088 `K <- (Ba<=1, Ca<=2, Si<=0.1) [RHS<=1.4]` | #11756, #11758 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11818, #12021 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11763, #11767, #11855, #11940, #11944, #11951, #12081, #12158, #12159, #12160 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11766 `K <- (Al<=0.6, Mg<=0.7, Si<=0.4) [RHS<=1.4]` | #11764, #11892, #12050, #12082, #12152 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11765 `K <- (Al<=0.5, Mg<=0.9, Si<=0.3) [RHS<=1.4]` | #12157 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #11769, #12097, #12151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12024 `K <- (Ca<=3, Na<=0.1, Si<=1, Type<=3) [RHS<=1.4]` | #11771, #12031, #12121 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11775 `K <- (Ba<=1, Ca<=2, ID<=15, Si<=0.6) [RHS<=1.4]` | #12043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #12034, #12036 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11805 `K <- (Al<=1.1, Ba<=1, Fe<=0, ID<=4, Na<=0.3) [RHS<=1.4]` | #11777, #11779, #11848, #11868, #11929, #11932, #12030 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11851 `K <- (Al<=1.1, Fe<=0, ID<=2, Na<=1.5) [RHS<=1.4]` | #11778, #11806, #11903, #11930, #11931 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11989 `K <- (ID<=4, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11781, #11796, #11860, #11882, #12124, #12126, #12183 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11783 `K <- (Al<=1.1, ID<=6, Mg<=1.3, Na<=0.3) [RHS<=1.4]` | #11933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11784 `K <- (Al<=1.1, ID<=7, Mg<=1, Na<=0.3) [RHS<=1.4]` | #11902, #11934, #11935, #11962 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11785, #11842 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #11789, #11879, #11912, #11978, #11992, #12083, #12170 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11792 `K <- (Al<=1.1, ID<=10, Mg<=0.7, Na<=1.1) [RHS<=1.4]` | #11790, #12035 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11871 `K <- (Al<=0.7, ID<=3, Mg<=1.5) [RHS<=1.4]` | #11795, #11800, #11869, #12000, #12123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797, #11914, #12073, #12129, #12130 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11798, #12181 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11799, #11880 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11801 `K <- (Al<=0.3, ID<=4, Type<=0) [RHS<=1.4]` | #11873, #12001 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11803 `K <- (Ba<=1, Ca<=2, ID<=9, Na<=0.6) [RHS<=1.4]` | #11804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11810 `K <- (Al<=0.8, ID<=4, Si<=1.5, Type<=0) [RHS<=1.4]` | #11911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11811 `K <- (Al<=0.2, ID<=7, Si<=0.2, Type<=0) [RHS<=1.4]` | #11913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11813 `K <- (Al<=0.6, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.4]` | #11897, #12025, #12118 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11814, #11832, #11833, #11885, #11893, #11974, #11976, #12077, #12167 | condizione ridondante × 9 |
| RHS=K, soglia 1.4 | #12163 `K <- (Al<=0.4, Mg<=0.7, Na<=0.5, Si<=1.5) [RHS<=1.4]` | #11817, #12093, #12094 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11819 `K <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=1.3) [RHS<=1.4]` | #11822, #11886, #11941, #12060, #12079, #12091 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11896 `K <- (Al<=0.5, Ca<=2, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #11821, #11894 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11828, #11840, #11845, #12006, #12007, #12008, #12033 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11837 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1) [RHS<=1.4]` | #11959, #11998, #12032 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11884 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11849 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.2) [RHS<=1.4]` | #11847, #11852, #11979 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11859 `K <- (Ca<=2, ID<=15, Si<=0.4) [RHS<=1.4]` | #11863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12002 `K <- (Al<=0.5, Ca<=2, ID<=4) [RHS<=1.4]` | #11872, #12132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11891 `K <- (Al<=0.7, Ca<=2, Mg<=0.3, Si<=0.6) [RHS<=1.4]` | #12120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11895 `K <- (Al<=0.7, Ca<=2, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #12051, #12052, #12071 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11907 `K <- (Al<=0.6, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.4]` | #11997 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11909 `K <- (Al<=0.2, Ca<=2, ID<=15, Na<=1.4) [RHS<=1.4]` | #12125, #12133 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #12108, #12109, #12146, #12165 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12143 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11922 `K <- (Al<=0.4, Mg<=0.7, Na<=0.3) [RHS<=1.4]` | #11928, #12069 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11924 `K <- (Al<=1.1, Mg<=0, Na<=0.3) [RHS<=1.4]` | #12107 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11986 `K <- (Al<=0.4, Ca<=2, ID<=11, Type<=0) [RHS<=1.4]` | #11936 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11946, #11947, #11949, #11953 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12136 `K <- (Ca<=2, Na<=1.2, Si<=0.5) [RHS<=1.4]` | #12026, #12137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12075 `K <- (Al<=0.6, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=1.4]` | #12076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12106 `K <- (Al<=0.6, Ca<=4, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #12105, #12161 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12168 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12189 `K <- (Ca<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12197 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12190 `K <- (Al<=0.8, Mg<=0.4, Si<=0) [RHS<=1.3]` | #12198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12191, #12196, #12204 | condizione ridondante × 3 |
| RHS=K, soglia 1.3 | #12195 `K <- (Ba<=1, Mg<=0.4, Na<=0, Si<=0.1) [RHS<=1.3]` | #12203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12207 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Si<=1.5) [RHS<=1.2]` | #12238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12247, #12277 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12278 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12209, #12235, #12245, #12251 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215, #12248 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12212 `K <- (Al<=0.5, Na<=1.5, Si<=0) [RHS<=1.2]` | #12216, #12217, #12221, #12222, #12223, #12244, #12261, #12266, #12267, #12274, #12275 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12234, #12265 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12220 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #12240, #12242 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12246 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12224 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12228, #12229, #12230, #12231 | condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12254, #12257, #12271, #12273 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12279 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=1.1]` | #12370 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12365 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=1) [RHS<=1.1]` | #12281, #12311, #12312, #12329, #12364, #12375, #12384, #12414, #12415 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12282, #12290, #12299, #12300, #12301, #12305, #12306, #12307, #12331, #12334, #12335, #12358, #12361, #12369, #12374, #12385, #12392, #12393, #12395, #12410, #12416 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12454 `K <- (Al<=0.1, Si<=0) [RHS<=1.1]` | #12284, #12292, #12310 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12319 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12286 `K <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1.1]` | #12314, #12450 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12287 `K <- (Al<=1.5, Ba<=0, Si<=0.1) [RHS<=1.1]` | #12435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12431 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.1]` | #12288, #12332, #12389, #12390, #12399, #12412, #12413 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12289, #12320, #12321, #12328, #12378, #12426, #12437 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12447 `K <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12291, #12317, #12326, #12405, #12421, #12452 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12418 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12446 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #12294, #12295, #12296, #12323, #12324, #12348, #12440 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12298 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=5) [RHS<=1.1]` | #12339, #12411 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12336, #12338, #12391, #12394, #12397 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383, #12406 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12360, #12428 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12315, #12442, #12445 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12341, #12347, #12382, #12441 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12318 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12443, #12448, #12451 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12327, #12436 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12396 `K <- (Al<=0.5, Ca<=1, Mg<=1.5) [RHS<=1.1]` | #12330 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12434 `K <- (Ba<=2, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.1]` | #12333, #12432 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12377 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=1.3, Na<=0.9) [RHS<=1.1]` | #12337, #12367 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12409 `K <- (Al<=0.5, Ba<=2, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=4) [RHS<=1.1]` | #12342, #12343, #12344, #12407, #12408 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12346, #12380 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12355 `K <- (Ba<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1.1]` | #12362, #12423, #12429 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12356 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.5) [RHS<=1.1]` | #12425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12379 `K <- (Ba<=0, Mg<=1.5, Si<=0.1) [RHS<=1.1]` | #12387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12433 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.1]` | #12398, #12417 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12456, #12462, #12478, #12479, #12480, #12522, #12608, #12609, #12650, #12682, #12689, #12698, #12699 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12457, #12469, #12470, #12471, #12474, #12476, #12484, #12485, #12513, #12516, #12537, #12551, #12552, #12553, #12554, #12555, #12563, #12576, #12614, #12615, #12616, #12637, #12671, #12673, #12675, #12696 | condizione ridondante × 24; sbilanciata × 2 |
| RHS=K, soglia 1 | #12589 `K <- (Al<=1.5, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.6) [RHS<=1]` | #12458, #12494, #12599, #12605, #12683 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12459, #12460, #12507, #12526, #12583, #12585, #12621, #12623, #12624, #12687 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12461, #12500, #12501, #12587, #12588, #12598, #12600, #12619, #12625, #12632, #12635, #12688 | condizione ridondante × 12 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12464, #12467, #12506, #12514, #12533, #12534, #12596, #12622, #12666, #12667, #12715 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12523, #12641, #12643, #12701 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12657 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12472 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #12548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473, #12483 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12713 `K <- (Ba<=1, Ca<=1, Si<=1.4, Type<=0) [RHS<=1]` | #12475, #12505, #12664, #12665 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12477, #12491, #12575, #12580, #12581, #12582, #12638, #12659, #12660, #12661, #12670, #12674, #12693, #12694, #12705, #12720 | condizione ridondante × 16 |
| RHS=K, soglia 1 | #12566 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #12481, #12492, #12611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12520 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.5) [RHS<=1]` | #12486, #12524, #12562, #12678, #12679, #12681 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 1 | #12488 `K <- (Al<=1.5, Ca<=2, Si<=0) [RHS<=1]` | #12718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12573 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #12489, #12703, #12704, #12719 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12490 `K <- (Al<=0.3, Ca<=0, Si<=1.4) [RHS<=1]` | #12530, #12669 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12546 `K <- (Al<=0.9, Ba<=0, Mg<=1.3, Na<=1.1, Type<=1) [RHS<=1]` | #12493, #12545, #12547, #12597, #12620, #12633, #12651, #12652, #12653, #12654, #12655, #12684 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12617, #12628 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12497, #12618 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12502, #12504, #12543, #12544, #12571, #12590, #12591, #12601, #12602, #12613, #12631, #12634, #12656, #12658 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12535 `K <- (Ba<=0, Ca<=1, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=1]` | #12508, #12538, #12539, #12540 | sbilanciata × 4 |
| RHS=K, soglia 1 | #12567 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #12509 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12519 `K <- (Ba<=0, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #12560 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12521 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.3) [RHS<=1]` | #12607, #12610 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12525, #12584, #12663, #12668, #12691 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12716 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #12528, #12529 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12531 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=12, Na<=0.5, Si<=1.4) [RHS<=1]` | #12532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12542 `K <- (Ca<=0, ID<=15, Si<=1.5) [RHS<=1]` | #12708, #12723, #12724 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12565 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.7) [RHS<=1]` | #12556, #12697 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12639 `K <- (Ba<=0, Ca<=2, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=1]` | #12559, #12640, #12646, #12676 | sbilanciata × 4 |
| RHS=K, soglia 1 | #12710 `K <- (Al<=0.5, Ba<=1, Ca<=1, ID<=13) [RHS<=1]` | #12561 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12572 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #12564, #12712 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12577, #12578, #12647, #12648, #12649, #12706 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #12586 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.3) [RHS<=1]` | #12592, #12593, #12603, #12606 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12709 `K <- (Al<=1.4, Ba<=0, Ca<=1, ID<=12) [RHS<=1]` | #12642, #12644, #12677, #12680 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12700, #12707 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12754, #12791, #12927, #12928, #12930, #12965, #12970 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12727, #12728, #12743, #12748, #12749, #12750, #12751, #12752, #12755, #12759, #12760, #12762, #12772, #12797, #12799, #12801, #12802, #12804, #12809, #12813, #12827, #12829, #12830, #12831, #12832, #12834, #12835, #12837, #12843, #12844, #12845, #12903, #12904, #12905, #12908, #12945, #12946, #12948, #12950, #12952, #12988, #12990, #12991, #12993, #12999, #13001, #13002, #13014, #13015, #13016, #13017 | condizione ridondante × 50; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12729, #12899, #12917, #12933, #12975 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12731, #12778, #12780, #12800, #12816, #12818, #12819, #12821, #12871, #12881, #12897, #12916, #12931, #12974 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12744 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #12732, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12874 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12733, #12767, #12867, #12870, #12872, #12873, #12895, #12918, #12919 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12876 `K <- (Al<=1.2, Ba<=0, Mg<=1.5, Na<=0.1, Si<=1) [RHS<=0.9]` | #12734, #12806, #12814, #12896, #12914 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12889 `K <- (Al<=0.4, Ba<=0, ID<=15, Mg<=1.3, Na<=1.2) [RHS<=0.9]` | #12737, #12741, #12923, #12925, #12926, #12971 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12738 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.9]` | #12769, #12941, #12942 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739, #12776, #12794, #12826, #12854, #12887, #12888, #12963, #12968, #12998 | condizione ridondante × 10 |
| RHS=K, soglia 0.9 | #12740 `K <- (Ca<=0, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=0.9]` | #12825, #12852, #12857 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #12909, #13006, #13010 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12884, #12885, #12910, #12912, #12957, #13008 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12862 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #12756, #12758, #12763, #12785, #12833, #12863, #12864, #12883, #12902, #12907, #12920, #12938, #12953, #12954, #12985, #12986, #13000, #13018, #13019 | condizione ridondante × 19 |
| RHS=K, soglia 0.9 | #12849 `K <- (Al<=1.2, Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=0.9]` | #12757, #12783, #12803, #12807, #12808, #12810, #12811, #12836, #12838, #12839, #12841, #12944, #12947, #12955, #12958, #12961, #12977, #12982, #12992, #12995, #12996 | sbilanciata × 12; condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #13012 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=0.9]` | #12761, #12987, #12989, #13013 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12764 `K <- (Ba<=0, Mg<=0.2, Na<=1.5, Si<=1, Type<=2) [RHS<=0.9]` | #12869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13009 `K <- (Ba<=0, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #12765, #12766, #12773, #12774, #12775, #12886, #13005 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12939 `K <- (Ca<=0, Na<=1.4, Type<=0) [RHS<=0.9]` | #12770, #12771, #12782, #12911, #13004 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12786, #12787, #12789, #12790, #12853 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12969 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.8, Si<=1.1) [RHS<=0.9]` | #12792, #12846, #12847, #12921, #12922, #12924, #12964 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12795, #12796, #12855, #12858, #12859, #12984 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12878 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12805, #12820, #12865, #12866, #12898, #12901 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #12812 `K <- (Al<=1.5, Ba<=0, Ca<=1, Na<=0.6, Si<=1.4) [RHS<=0.9]` | #12900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12817 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1, Type<=1) [RHS<=0.9]` | #12932 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12823 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #12822, #12935, #12936, #12937, #12976 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12824 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #13007 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12951 `K <- (Ca<=1, Na<=1.5, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12962, #12983, #12997 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12842, #12994 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12956 `K <- (Al<=0.3, Ca<=1, Si<=1, Type<=4) [RHS<=0.9]` | #12848, #12979, #12981 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12850 `K <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1, Si<=1.4) [RHS<=0.9]` | #12851, #12890 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12882 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #12868, #12892, #12943 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12959 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #12980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12960 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #13011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13023 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #13581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13024, #13048, #13049, #13087, #13230, #13253, #13259, #13452, #13453, #13485, #13495 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13027, #13050, #13051, #13052, #13086, #13144, #13260 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13029, #13053, #13056, #13085, #13152, #13232, #13254, #13255, #13256, #13339, #13342, #13424, #13493, #13494, #13525 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13030 `K <- (Ba<=0, ID<=7, Mg<=1.3, Si<=1.4) [RHS<=0.8]` | #13151, #13257, #13337 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13191 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13034 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #13316 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13035 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.8]` | #13072, #13324 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13272 `K <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=0.8]` | #13036, #13365 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13315 `K <- (Al<=0.5, Ba<=0, Mg<=0.7, Na<=0.2, Si<=1) [RHS<=0.8]` | #13037, #13042, #13497, #13500 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13276 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #13038, #13039, #13070, #13073, #13091, #13128, #13210, #13215, #13299, #13300, #13313, #13363, #13383, #13499 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13040, #13356, #13404, #13498 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13043, #13115, #13298, #13328, #13355, #13469, #13508 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13089 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #13044, #13202, #13203, #13216, #13274, #13275, #13302, #13312, #13367, #13370, #13419, #13458, #13463 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13212 `K <- (Al<=1.1, Ba<=0, Mg<=1.5, Na<=0.1, Type<=5) [RHS<=0.8]` | #13045, #13192, #13400, #13409 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13149 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13046, #13047, #13064, #13065, #13150, #13289, #13335, #13336, #13434, #13451 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13055 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #13068, #13193, #13414, #13416, #13556 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13098 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #13058, #13059, #13173, #13197, #13198, #13265, #13278, #13279, #13284, #13443, #13446, #13447, #13454, #13520, #13521, #13529, #13530, #13531, #13540, #13547, #13549, #13551, #13580 | condizione ridondante × 23 |
| RHS=K, soglia 0.8 | #13528 `K <- (Ca<=1, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13060, #13061, #13228, #13346, #13527, #13553 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13062, #13063, #13143, #13182, #13226, #13227, #13270, #13345, #13526, #13532 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13524 `K <- (Al<=1.5, Ba<=0, Ca<=2, ID<=13, Mg<=0.2) [RHS<=0.8]` | #13066, #13423, #13559 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13067, #13142, #13196, #13239, #13402, #13411, #13415 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13505 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.3) [RHS<=0.8]` | #13071, #13078, #13376 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13074 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #13465 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13481 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #13075, #13186, #13187, #13188, #13190, #13307, #13317, #13371, #13401, #13406 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13134 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=1.5, Type<=5) [RHS<=0.8]` | #13076, #13211, #13222 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13080, #13081, #13082, #13097, #13139, #13387, #13471, #13517 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13295 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13392 `K <- (Ca<=0, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13088, #13388, #13393, #13422, #13467, #13473, #13509, #13510, #13537, #13570 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13305, #13309, #13321, #13353, #13354, #13368, #13369, #13385, #13386, #13420 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13093 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.5) [RHS<=0.8]` | #13340, #13413, #13574 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13096, #13168, #13174, #13236, #13408, #13482, #13568 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13099, #13102, #13391, #13511, #13512, #13515, #13534, #13563, #13564, #13565 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13100, #13513, #13514, #13535, #13566, #13569 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13533 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #13101, #13249, #13567 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13390 `K <- (Ca<=1, Mg<=0.2, Na<=1.5, Type<=0) [RHS<=0.8]` | #13103, #13104, #13399 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13455 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #13106, #13146, #13243, #13247, #13290, #13425, #13483, #13545 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13109 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #13474, #13478, #13479 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13306 `K <- (Al<=1.2, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.9) [RHS<=0.8]` | #13114, #13116, #13207, #13297, #13311, #13350, #13417, #13457, #13496 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13140 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.4, Type<=0) [RHS<=0.8]` | #13117, #13118, #13141, #13351 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13555 `K <- (Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #13119, #13560 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13120 `K <- (Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.4, Type<=1) [RHS<=0.8]` | #13131, #13132, #13219, #13221, #13308, #13323, #13352, #13459, #13462, #13501 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13220 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13121, #13126, #13208, #13310, #13347, #13384, #13421, #13460, #13461 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13133, #13206, #13319, #13320, #13358, #13359 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13125, #13127, #13349 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13129 `K <- (Ba<=0, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13557 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #13135, #13137, #13194, #13348 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13136 `K <- (Al<=1.5, Ba<=0, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.8]` | #13195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13145 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #13148, #13488, #13489 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13201 `K <- (Ca<=1, ID<=13, Si<=0.5) [RHS<=0.8]` | #13147 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154, #13448 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13341, #13343 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13157 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=1) [RHS<=0.8]` | #13164, #13437 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13160, #13161, #13436, #13548 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13582 `K <- (Ca<=1, ID<=7, Na<=1.5) [RHS<=0.8]` | #13163, #13200, #13285, #13583 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13165, #13204, #13209, #13217, #13303, #13304, #13332, #13382 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13476 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #13166, #13233, #13235, #13292, #13327, #13330, #13468, #13507 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13242 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13518 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #13172, #13470, #13536 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175, #13429, #13450 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13263, #13486 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13490 `K <- (Ba<=0, Ca<=2, ID<=11, Na<=0.8, Si<=1.5) [RHS<=0.8]` | #13177, #13178, #13438, #13440, #13492 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13439 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=15, Na<=0.4) [RHS<=0.8]` | #13179, #13344, #13491 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13427 `K <- (Ba<=0, Ca<=2, ID<=15, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13180, #13245, #13251, #13334, #13435, #13487 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13314 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #13213, #13372, #13379 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13301 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #13214, #13373 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13218, #13375, #13378 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13223 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13240, #13472 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13224 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #13241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13550 `K <- (Al<=0.4, Ca<=1, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13229, #13269, #13286, #13552 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13293 `K <- (Al<=0.1, Ca<=1, Na<=1.4, Type<=3) [RHS<=0.8]` | #13234, #13294, #13475 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13484 `K <- (Ba<=0, Ca<=2, ID<=13, Na<=1, Si<=1) [RHS<=0.8]` | #13244, #13246, #13428, #13433 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13258 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1, Si<=1.4) [RHS<=0.8]` | #13250, #13252, #13338, #13426 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13267 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1) [RHS<=0.8]` | #13282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13268 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.4) [RHS<=0.8]` | #13281, #13432 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13283, #13543 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13288 `K <- (Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.8]` | #13477, #13538, #13539 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13326 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #13296, #13357, #13362 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13561 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13318 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13360 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6, Si<=1.5) [RHS<=0.8]` | #13322, #13366, #13381 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13377 `K <- (Al<=0.6, Ba<=0, Ca<=2, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13374, #13503 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13405 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13542 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #13430 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13431 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Na<=1.1) [RHS<=0.8]` | #13449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13523 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13445 `K <- (Al<=0, Ca<=1, ID<=13) [RHS<=0.8]` | #13541 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13464 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=0.5, Na<=0.6, Type<=5) [RHS<=0.8]` | #13504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13519 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13522 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13867 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #13584, #13844, #13940, #13941, #13942, #14002, #14043, #14047, #14067, #14222, #14223, #14225 | condizione ridondante × 12 |
| RHS=K, soglia 0.7 | #13585 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #13685, #14198 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13586, #13592, #13595, #14199, #14218 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13742 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #13587, #13588, #13594, #13637, #13681, #13682, #13684, #13968, #14086, #14089, #14119, #14221, #14279, #14281 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14075 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=1.4) [RHS<=0.7]` | #13589, #13744, #13748, #14090 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14197 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13593 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=15, Si<=0.3) [RHS<=0.7]` | #13779 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13871 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #13596, #13601, #13602, #13603, #13604, #13635, #13638, #13639, #13640, #13642, #13643, #13644, #13645, #13646, #13686, #13688, #13690, #13697, #13698, #13699, #13705, #13713, #13714, #13717, #13741, #13756, #13757, #13758, #13784, #13821, #13824, #13828, #13829, #13852, #13946, #13962, #13991, #14033, #14051, #14111, #14228, #14306, #14309, #14327 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990, #14200, #14201 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13600 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.5) [RHS<=0.7]` | #14202 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13607, #13804, #13891, #14127, #14132 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13702 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13608, #14133 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13745 `K <- (Ca<=1, ID<=15, Si<=0.1) [RHS<=0.7]` | #13609, #13610, #13700, #13703, #13721, #13803, #13849, #13892, #14128, #14131 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #13725 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=1.5, Si<=0.5) [RHS<=0.7]` | #13611, #14269 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #13737, #13839, #13886, #13947, #13989, #14041, #14139, #14143, #14243, #14270 | condizione ridondante × 12 |
| RHS=K, soglia 0.7 | #13972 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #13613, #13615, #13618, #13728, #13749, #13752, #13753, #14157, #14168, #14208, #14209, #14210, #14240, #14245 | condizione ridondante × 14 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13617, #13726, #13730, #13771, #13963 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13616, #13727, #13729, #13770, #13772, #13939, #14112 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14140 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13619, #13910, #14136, #14167, #14176 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13620 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.4) [RHS<=0.7]` | #13676, #13782, #13980, #14025, #14098, #14153, #14298 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13629, #13786, #13789, #13790, #13887, #13889, #13950, #14079, #14256 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13622 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13631, #13672, #13900, #13949, #13976, #14007 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13678 `K <- (Al<=1.1, Ba<=0, ID<=4, Mg<=0.5) [RHS<=0.7]` | #13623, #13634, #13650, #13651, #13654, #13656, #13785, #14050, #14186, #14255 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624, #14232 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13632 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13625, #13627, #13977, #13982, #13983 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13633 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=0.7]` | #13626, #14260 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13895, #13978, #13995, #14080, #14192 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13800 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13630, #13797, #13799, #13801, #13893, #13981, #13984, #13985, #13986, #14006 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14303 `K <- (Ca<=1, ID<=4, Mg<=0.5, Si<=1.4) [RHS<=0.7]` | #13641, #13763, #13851, #13897, #13923, #14258 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14239 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Si<=0.8, Type<=0) [RHS<=0.7]` | #13647, #14044 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14231 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #13648, #14121, #14319 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14049 `K <- (Ba<=0, Ca<=2, ID<=2, Na<=1.1) [RHS<=0.7]` | #13649, #13680, #13788, #14027, #14187, #14317 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13652 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13655 `K <- (Al<=1.4, Ba<=0, ID<=15, Na<=0) [RHS<=0.7]` | #14048, #14224, #14227, #14320 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13657, #13660, #13954, #13955, #13956, #13957, #13961, #14016, #14102, #14292, #14293 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14117 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13658, #13958, #13959, #14017 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13966 `K <- (Al<=0.5, Na<=0.4, Si<=0) [RHS<=0.7]` | #13661, #13662, #13775, #13836, #13884, #13935, #13936, #14066, #14271, #14273, #14278, #14314, #14316 | condizione ridondante × 11; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #13754, #14234, #14257 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14011 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #13665, #13870, #13931, #13987, #14144, #14265, #14266 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13666 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #14038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13668 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #14039, #14040, #14237, #14241, #14268 | sbilanciata × 5 |
| RHS=K, soglia 0.7 | #14037 `K <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0.2, Type<=0) [RHS<=0.7]` | #13669, #14238 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13974, #14184 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13674, #14259, #14297 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #14081, #14082, #14084, #14148, #14193 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13683 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #14120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13689 `K <- (Ba<=0, Si<=0, Type<=0) [RHS<=0.7]` | #13883, #14034 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13691, #13719, #13762, #13766, #13896 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14302 `K <- (Ca<=1, ID<=6, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13692, #13715, #13718 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14304 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.5) [RHS<=0.7]` | #13693, #14145, #14252 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13694 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1, Si<=1.5) [RHS<=0.7]` | #13696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13695 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14146, #14253 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14095 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13708, #13711, #14094, #14109 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13875 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #13731, #14059, #14283 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14166 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13732, #14178 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13841 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13733, #13905, #13907, #14155, #14158, #14165, #14177 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736, #13863, #14072, #14097 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13739 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #14004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14076 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #13740, #14003, #14005 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13746 `K <- (Ca<=1, ID<=1, Si<=1.4) [RHS<=0.7]` | #13831, #13872, #14326 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13747 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #13783, #14217 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13781 `K <- (Ba<=0, Ca<=1, ID<=4, Type<=0) [RHS<=0.7]` | #13755, #13854, #13902, #13903, #13945, #13951, #13975, #14026, #14110, #14124, #14126, #14151, #14230, #14249, #14299 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13759 `K <- (Ca<=0, ID<=15, Na<=0.5, Type<=0) [RHS<=0.7]` | #14190, #14251 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13873 `K <- (Al<=0.4, Ca<=0, ID<=6) [RHS<=0.7]` | #13760, #13761, #13780, #13810, #13811, #13812, #13846, #13847, #13864, #13865, #13899, #13920, #13922, #14024, #14147, #14150, #14152, #14154, #14219, #14220, #14235, #14300, #14301, #14305, #14307, #14308, #14324 | condizione ridondante × 27 |
| RHS=K, soglia 0.7 | #13764 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13765, #13767, #13848, #14052 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13768, #13774, #13912, #14042, #14099, #14101, #14294, #14295 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #14015 `K <- (Ca<=1, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13769, #13932, #13960, #14019, #14023, #14118, #14275 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13777 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13773, #13911 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13776 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #14100 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14030 `K <- (Al<=0.2, Ca<=0, Si<=1.3) [RHS<=0.7]` | #13778, #13843, #14056, #14065, #14068 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13787 `K <- (Ba<=0, ID<=6, Mg<=0.7, Na<=1.5, Si<=0.4) [RHS<=0.7]` | #14077 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13792 `K <- (Ba<=0, ID<=7, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #14229 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13793 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #14195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13888 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13794, #13795, #14078 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13798 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14318 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13806, #13817 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13807 `K <- (Ba<=1, ID<=5, Mg<=1.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #14134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14322 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #13808 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13813 `K <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #14233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #14122, #14125 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13816 `K <- (Ba<=0, ID<=2, Si<=1.4, Type<=0) [RHS<=0.7]` | #13953, #13979, #14123 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13921 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #13820, #13898 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13823 `K <- (Al<=0.2, Ca<=1, ID<=13, Si<=0.5) [RHS<=0.7]` | #13826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13926 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=1) [RHS<=0.7]` | #13833, #13925, #13930, #14009, #14010, #14263, #14264, #14328 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13834 `K <- (Ca<=0, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #14018, #14021, #14062, #14116, #14274, #14313 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13943 `K <- (Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #13835, #13879, #13937, #14286 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13837 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13909, #14036, #14159, #14163, #14164, #14183, #14205 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13838 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=0.7]` | #13857, #13858, #13862, #13908, #13916, #14285 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13866 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #13842, #13913, #13934, #13988, #14138, #14290 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13973 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13855, #13901, #14149 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14141 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #13859, #13906, #14137, #14160, #14206 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860, #13918 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14104, #14282, #14287, #14296 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13876, #13997, #14046, #14226, #14272 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14114 `K <- (Al<=0.3, Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #13877, #14069, #14113 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13878 `K <- (Al<=0.4, Ca<=1, Si<=0.2, Type<=4) [RHS<=0.7]` | #14115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13993 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #13881, #13914 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14171 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #13904, #14161, #14170, #14179, #14211, #14213, #14244 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13924 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.3) [RHS<=0.7]` | #13927, #14008 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13928 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #13933, #14022, #14060, #14070, #14276 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13938 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #14096, #14291 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14311 `K <- (Ca<=0, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13944, #14014, #14031, #14057, #14058 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13964 `K <- (Al<=0.2, Na<=0.8, Si<=0) [RHS<=0.7]` | #14012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13967 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #14045, #14242, #14247 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14216 `K <- (Ca<=0, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13992 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14028 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #14064 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14054, #14055, #14288 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14035, #14162, #14172, #14173, #14204, #14207 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14053 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.7]` | #14174, #14203, #14212, #14248 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14310 `K <- (Ca<=0, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14061 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #14085, #14087, #14088 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14182 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14156, #14180, #14214 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14284 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #14169, #14236 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14181 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=0.7]` | #14215 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14189 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=0.7, Na<=1.1) [RHS<=0.7]` | #14185, #14188 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14254 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Na<=0.6) [RHS<=0.7]` | #14261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14373 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14329, #14454, #14458, #14698, #15033 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14900 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14955, #14956, #14957, #14961, #15193 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #14379, #14389 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14507 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #14333, #14421, #14423, #14424, #14428, #14431, #14432, #14435, #14443, #14444, #14445, #14484, #14529, #14610, #14611, #14616, #14668, #14690, #14694, #14713, #14774, #14776, #14802, #14857, #14863, #14886, #14977, #14979, #14990, #15032, #15128, #15253, #15270, #15379, #15384 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #15369 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14488, #14491, #14492, #14493, #14494, #14504, #14518, #14520, #14544, #14547, #14555, #14568, #14621, #14627, #14631, #14732, #14782, #14901, #14902, #14913, #14914, #15059, #15143, #15144, #15149, #15150, #15151, #15153, #15154, #15223, #15233, #15235, #15236, #15237, #15239, #15240, #15241, #15264, #15265, #15283, #15284, #15285, #15289, #15329, #15330, #15337, #15344, #15345, #15346, #15358 | condizione ridondante × 43; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14337 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14344, #14485, #14981, #15165, #15201, #15207, #15355 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14338 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #14501, #14623, #14625, #14726, #14976, #15041, #15331, #15343 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14339 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14633, #14701, #15076, #15339 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #15357, #15359 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14341 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #14796, #14987, #15156 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #15347 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14374 `K <- (Al<=0, Ba<=0, Mg<=1.3, Na<=0.5) [RHS<=0.6]` | #14345, #14450, #14620, #14692, #15034, #15208, #15256, #15323, #15342 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14346, #14510, #14513, #15209, #15211 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14347 `K <- (Al<=1, Ca<=1, Mg<=0.1, Na<=1.5, Type<=0) [RHS<=0.6]` | #14509, #14515, #15210 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15138 `K <- (Ca<=0, Na<=0.3, Type<=0) [RHS<=0.6]` | #14348, #14557, #14559, #15048, #15055 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14685 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14349, #14351, #14368, #14656, #14844, #15174 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14687 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14353, #14363, #14369, #14482, #14653 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14354, #14655, #15124 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14356, #14645, #14996, #15001 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14357 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14480, #14643, #14646, #15123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14358 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14366, #14414, #14481, #14599, #14647, #14838, #15173 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15003 `K <- (Ca<=2, ID<=13, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14359, #14836, #15002 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15250 `K <- (Ca<=1, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #14362, #14383, #14831, #15000 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14364, #14483, #14654, #14770 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14365, #14370, #14644, #14673, #14840 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #14371, #14417, #14560, #15053, #15102, #15145, #15146, #15257 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14372 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #14418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14375 `K <- (Al<=1.4, Ba<=0, Mg<=1.5, Na<=0) [RHS<=0.6]` | #14459, #14462, #14466, #14691, #14894, #14931, #15035, #15164, #15199, #15200 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14377 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14465, #14898 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14378 `K <- (Al<=0.2, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14702, #15065, #15163 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14380 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14402, #14412 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14826, #15175, #15180, #15287 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #14384, #14403, #14425, #14448, #14464, #15177, #15244, #15272 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14385 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.4) [RHS<=0.6]` | #14392, #14463, #14521, #14858, #15030, #15108, #15224 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14388, #14686, #15376 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14817 `K <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=0.6]` | #14390, #14407, #14408, #14409, #14410, #14413, #14819 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14841 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #14391, #14839 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14396 `K <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14393, #14411, #15047 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15012 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Na<=1.1) [RHS<=0.6]` | #14394, #15009, #15010, #15021 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14395 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14416, #14818 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14589 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #14397, #14398, #14399, #15016, #15017, #15018, #15228 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14582 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #14400, #14401, #14814, #14822, #14823, #14825, #15019, #15028, #15116, #15117, #15119, #15169, #15178 | condizione ridondante × 13 |
| RHS=K, soglia 0.6 | #14406 `K <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Na<=1.1, Si<=1.5) [RHS<=0.6]` | #14404, #15044, #15046 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14848 `K <- (Al<=1, Ca<=1, ID<=9, Mg<=0.1, Na<=1.5, Type<=0) [RHS<=0.6]` | #14405, #14579, #14597, #15045 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #15013 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=0.6]` | #14415, #14771 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14717 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14722, #14723, #14942, #15036, #15091 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14422 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #14460, #15386 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14427 `K <- (Ca<=1, ID<=4, Mg<=0.3, Na<=1.5) [RHS<=0.6]` | #14426, #14429, #14675, #14766, #15232, #15245 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14671 `K <- (Ca<=1, ID<=3, Na<=0.8, Si<=1.5) [RHS<=0.6]` | #14430, #14467, #14590, #15280 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14473, #14593, #14676, #14680, #15025, #15368 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14434 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #15027 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14436 `K <- (Ca<=2, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14574, #14682, #14872 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14587 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.3) [RHS<=0.6]` | #14437, #14585, #14851, #14918, #15011, #15023, #15267 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14438 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #14800, #14803, #14924, #15079 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14562 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #14439, #14543, #14793, #14892, #14926, #15051, #15064, #15067, #15069, #15099, #15141, #15351 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14440 `K <- (Al<=0.7, Ba<=0, Si<=0, Type<=2) [RHS<=0.6]` | #14567, #14795, #14905, #15063, #15066, #15068, #15070, #15092, #15140, #15142 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15084 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14514, #14541, #15221 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15365 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.4) [RHS<=0.6]` | #14446, #14468, #15008 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14888 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #14447, #15081, #15367 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14452 `K <- (Al<=0, Ba<=1, Ca<=1, Na<=1.4, Type<=0) [RHS<=0.6]` | #14455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14453, #14457, #14659, #14660, #14697, #15311 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14461 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #14536, #14565, #14790, #14922 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14522 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #14469, #14591, #14820, #14821, #14835, #15105, #15106, #15109, #15126, #15167, #15229 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14470 `K <- (Al<=1.4, Ba<=0, ID<=13, Na<=0) [RHS<=0.6]` | #14471, #14580, #14592, #14672, #14678, #14815, #14860, #14884, #15026, #15118, #15168, #15360, #15361, #15373 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14472, #14812, #15024 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14474 `K <- (Al<=0.2, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14476 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #14577, #14608, #14649, #14864, #14879 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14846 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14523 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #14478, #14581, #14594, #15107 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14479 `K <- (Al<=1.4, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #14595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14486 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #14566, #14806, #15148, #15336 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14487 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #14537, #14725, #14797, #15077, #15147, #15234, #15238, #15281, #15290 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #14489 `K <- (Ca<=0, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=0.6]` | #14490, #14519, #15058 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14496 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14550, #14607, #14943, #14947, #14950, #14984, #14986, #15038, #15039, #15101, #15212, #15310 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #14808 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #14498, #14505, #14951, #14983, #14985, #15307, #15308 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14499 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14626 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14500, #14729, #14787, #15155 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #15220 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14503, #14906, #15338 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14506 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15222 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14508 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Si<=0.4, Type<=3) [RHS<=0.6]` | #15296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15301 `K <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14511, #14743, #14755, #15325, #15326 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15303 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=0.6]` | #14512, #14516, #15300, #15302, #15304 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #14517 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.9, Type<=1) [RHS<=0.6]` | #15189, #15213 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14989 `K <- (Al<=0.1, Ca<=0, Na<=0.2) [RHS<=0.6]` | #14524, #14525, #14526, #14578, #14615, #14619, #14674, #14693, #14756, #14775, #14799, #14856, #14859, #14866, #14919, #14920, #14978, #15112, #15114, #15115, #15127, #15132, #15205, #15231, #15242, #15251, #15271, #15277, #15279, #15380, #15382 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14710 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #14531, #14854, #14867 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14711 `K <- (Ca<=1, ID<=1, Si<=0.3) [RHS<=0.6]` | #14532, #15082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #15061, #15062, #15071 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #15083 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.7, Type<=0) [RHS<=0.6]` | #14538, #14540, #15181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14539 `K <- (Ba<=0, Mg<=0.1, Na<=1.1, Si<=0.8, Type<=0) [RHS<=0.6]` | #14558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14545, #14754, #14786, #15198, #15216, #15219 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14548 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #15316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14663, #15217 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14794 `K <- (Ba<=1, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14728 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14792 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14733, #15073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15333 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #14554, #14798 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15332 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14556, #14749, #14779, #15215 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14563 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #14907, #15052, #15350 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954, #14960 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14575 `K <- (Al<=0.8, ID<=3, Mg<=1.5, Na<=0.2) [RHS<=0.6]` | #15372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14576 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #14833, #14834, #14845, #15111 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14583 `K <- (Al<=0, Ba<=0, ID<=15, Mg<=1.3) [RHS<=0.6]` | #14849, #15095, #15226, #15269 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14584 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14586 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14816, #15225 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #15022, #15029, #15278 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15295 `K <- (Al<=1, Ca<=1, ID<=8, Mg<=0.2, Na<=1.5) [RHS<=0.6]` | #14596, #14598, #14757, #14847, #14991 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14993 `K <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #14600, #14758, #14767, #14769 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14602 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #15160, #15161, #15378, #15385 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14606 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #14604, #14940 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14609 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #14703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14617 `K <- (Al<=0, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=0.6]` | #14741, #14742, #14932, #15078, #15093, #15188, #15299 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #15255 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #14624, #14695, #14777 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15349 `K <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14630, #14730 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #14968, #15204, #15322 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14916 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #14635 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15246 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14638, #14666, #14764, #14995, #15247, #15291 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14642, #14824, #14997, #15020, #15120, #15170, #15292 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14670 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14640 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14667 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #14641, #15206, #15248 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14650 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14651, #14869 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14652 `K <- (Al<=0.8, Ca<=3, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657, #14658 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15354 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14664 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15340 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14665, #14970, #15320 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14880, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14684 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14881, #15363 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14837, #14874, #15176 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15121 `K <- (Al<=0.7, Ba<=0, Ca<=2, ID<=6, Na<=0.3) [RHS<=0.6]` | #14689, #14828, #14998, #15014, #15171 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14958 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14699, #14700, #14959 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14705 `K <- (Ba<=0, Fe<=0, ID<=4, Na<=0.2, Si<=1.5) [RHS<=0.6]` | #14706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14712 `K <- (Ca<=2, ID<=1, Si<=0.2) [RHS<=0.6]` | #15098, #15252 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14715 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #14714, #15087, #15134, #15135, #15136, #15182, #15190 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14719 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #14716, #15086, #15133, #15137, #15183, #15191 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14941 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.6]` | #14720, #14949, #15089 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15187 `K <- (Al<=0.7, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.5, Type<=1) [RHS<=0.6]` | #14735, #14737, #14738, #15184, #15185 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15186 `K <- (Al<=1, Ba<=0, Mg<=0, Na<=1.2, Si<=1.5, Type<=1) [RHS<=0.6]` | #14736 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14850 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15075 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #14744, #14750 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14745, #14747, #14778, #14783, #15194, #15214, #15218 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14780 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14746, #14781, #15192 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15315 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #14748, #14963, #15195 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14752, #14753, #15196, #15197 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14760 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14759, #14992, #14994 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15249 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #14761, #14762, #14763, #14765, #15227, #15275, #15293, #15294 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14768 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14785 `K <- (Al<=0.7, Ca<=3, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #15074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14788 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14791 `K <- (Ba<=0, Na<=1.3, Si<=0, Type<=0) [RHS<=0.6]` | #14807, #15288 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #14804, #15297, #15305, #15306 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14923, #14930, #15298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14809 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.3) [RHS<=0.6]` | #14944, #15309 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #15259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15005 `K <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14829, #15004 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15366 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #14842, #14889 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14843 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15131 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #14861, #14999 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14865 `K <- (Al<=0, Ca<=2, ID<=15, Na<=0.5) [RHS<=0.6]` | #15049, #15230, #15243, #15273 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14876 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #15110, #15370 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14878 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14883 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #15374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14885 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #15377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14938, #14953, #15037 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14964, #14975, #15312 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15352 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #14909, #15356 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15042 `K <- (Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14911, #15103, #15328 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14912 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15054, #15254, #15258 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15113 `K <- (Al<=0, Ca<=1, ID<=13, Type<=0) [RHS<=0.6]` | #14917 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14925 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #15085 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14928 `K <- (Al<=0.8, Ba<=0, Mg<=0.4, Na<=1.3, Si<=0.4) [RHS<=0.6]` | #15094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15090 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=0.6]` | #14929, #14935 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14937 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.1) [RHS<=0.6]` | #14933, #14936 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14934 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14939, #14971, #15088 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14946 `K <- (Al<=1, Ba<=0, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #14948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14962 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15318 `K <- (Al<=0.5, Ca<=3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14966, #14967, #15319 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14972 `K <- (Al<=0.5, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.3) [RHS<=0.6]` | #14974, #15040 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14988 `K <- (Al<=0, Ca<=1, Na<=0.2) [RHS<=0.6]` | #14980 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15031 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #15125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15057 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #15260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #15072 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #15202 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15268 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #15274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15353 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15324 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15387 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #15442, #15663 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15388 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #15391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15390 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #15506, #15569 | sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15392 `K <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #15435, #15503, #15526, #15530, #15595 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15654 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15394, #15429, #15457, #15522, #15545, #15599, #15615, #15624 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.5 | #15419 `K <- (Ca<=1, ID<=8, Mg<=1.5, Na<=0) [RHS<=0.5]` | #15395, #15423, #15430, #15432, #15444, #15448, #15450, #15456, #15460, #15468, #15474, #15484, #15494, #15498, #15502, #15508, #15521, #15544, #15548, #15572, #15589, #15610, #15620, #15626, #15628, #15642, #15655, #15659 | a parità di distanza, si tiene la prima nell'ordine del file × 16; condizione ridondante × 12 |
| RHS=K, soglia 0.5 | #15420 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15396, #15428, #15433, #15434, #15495, #15591, #15611, #15612 | condizione ridondante × 8 |
| RHS=K, soglia 0.5 | #15649 `K <- (Al<=0.5, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15532, #15539, #15619, #15622, #15630 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15398 `K <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15401 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #15476, #15477, #15480, #15515, #15587, #15607, #15609, #15636 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15402 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #15558, #15580, #15588, #15604, #15608, #15634 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15403 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #15407, #15467, #15471, #15553, #15554 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15446 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #15404, #15405, #15408, #15410, #15411, #15413, #15416, #15417, #15418, #15421, #15424, #15426, #15427, #15437, #15438, #15439, #15445, #15447, #15449, #15452, #15458, #15462, #15465, #15469, #15470, #15487, #15493, #15500, #15501, #15504, #15505, #15509, #15512, #15513, #15517, #15519, #15524, #15536, #15542, #15546, #15552, #15570, #15576, #15586, #15598, #15613, #15639, #15641, #15652, #15664, #15666 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15667 `K <- (Al<=0, Ca<=1, ID<=15, Si<=0.3) [RHS<=0.5]` | #15409, #15511 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15412 `K <- (Al<=0, Ba<=0, Mg<=0, Type<=0) [RHS<=0.5]` | #15436, #15440, #15451, #15473, #15527, #15593, #15594, #15596 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15414 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #15415, #15441, #15443, #15453, #15488, #15489, #15497, #15499, #15520, #15537, #15538, #15621, #15647, #15648 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15486 `K <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0) [RHS<=0.5]` | #15422, #15431, #15560, #15581 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15602 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #15425, #15578 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15656 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15454, #15528, #15600 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15455 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #15491, #15510, #15638, #15657 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15603, #15635 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15464 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #15605, #15633 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15485 `K <- (Ca<=0, ID<=1, Mg<=0) [RHS<=0.5]` | #15466, #15472, #15483, #15492, #15496, #15525, #15551, #15562, #15568, #15573, #15582, #15584, #15592, #15601, #15614, #15643, #15644, #15645 | condizione ridondante × 18 |
| RHS=K, soglia 0.5 | #15507 `K <- (Al<=0.9, Ca<=0, ID<=1) [RHS<=0.5]` | #15514, #15518, #15523, #15529, #15541, #15543, #15550, #15561, #15567, #15571, #15574, #15583, #15585, #15597, #15606, #15632, #15640, #15646, #15660, #15665 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15516 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #15556, #15579 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15653 `K <- (Al<=0.5, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15531, #15547, #15618, #15625, #15629 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15668 `K <- (Al<=0, Ca<=1, ID<=6, Si<=0.9) [RHS<=0.5]` | #15669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15671 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #15676, #15680, #15689, #15691, #15693, #15696, #15700, #15702, #15705, #15708, #15716, #15719, #15726, #15729, #15733, #15739, #15743, #15754, #15758, #15762, #15766, #15774, #15782, #15794, #15807, #15823, #15828, #15837, #15839, #15842, #15850, #15864, #15867 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15672 `K <- (Al<=0, ID<=8, Na<=0.1) [RHS<=0.4]` | #15673, #15674, #15677, #15686, #15690, #15692, #15694, #15697, #15701, #15703, #15706, #15709, #15718, #15720, #15727, #15730, #15731, #15734, #15742, #15745, #15753, #15757, #15760, #15764, #15769, #15773, #15779, #15792, #15793, #15795, #15796, #15800, #15808, #15818, #15827, #15836, #15838, #15840, #15843, #15853, #15868, #15869, #15870, #15871, #15877, #15881, #15882, #15883 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.4 | #15678 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15675, #15681, #15699, #15789, #15809, #15811, #15819, #15848 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15761 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #15685, #15791, #15810 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #15688 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #15778, #15814, #15856 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #15732 `K <- (Ca<=0, ID<=1, Mg<=0, Type<=0) [RHS<=0.4]` | #15704, #15717, #15725, #15728, #15750, #15756, #15759, #15763, #15765, #15771, #15775, #15785, #15804, #15815, #15825, #15829, #15844, #15857, #15884, #15885, #15886 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15875 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #15721, #15797, #15803, #15872 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #15736 `K <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.4]` | #15722, #15723, #15724, #15768, #15805, #15820, #15822, #15826 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #15873 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.4]` | #15735 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15737 `K <- (Al<=0.1, Ba<=0, ID<=14, Mg<=0, Si<=0.7, Type<=0) [RHS<=0.4]` | #15770, #15806, #15821, #15824 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15740 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #15847, #15851 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15772 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #15876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15776 `K <- (Ca<=2, Na<=0, Si<=0.1, Type<=0) [RHS<=0.4]` | #15813, #15833 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #16006 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #15887, #15889, #15890, #15896, #15897, #15898, #15901, #15902, #15904, #15906, #15907, #15909, #15913, #15915, #15916, #15919, #15920, #15922, #15923, #15925, #15926, #15930, #15931, #15932, #15934, #15936, #15937, #15940, #15941, #15948, #15953, #15957, #15961, #15970, #15972, #15980, #15982, #15994, #15998, #16002, #16004, #16005, #16017, #16019, #16024, #16028, #16035 | condizione ridondante × 47 |
| RHS=K, soglia 0.3 | #15888 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #15908, #15921, #15947 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #15894 `K <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #15895, #15929, #15986 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15899 `K <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15928, #16026 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.3 | #16007 `K <- (Ba<=1, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15900, #15918 | sbilanciata × 2 |
| RHS=K, soglia 0.3 | #15905 `K <- (Al<=0, Ba<=0, ID<=15, Mg<=0, Type<=0) [RHS<=0.3]` | #15924, #16038 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15912 `K <- (Al<=0, Ba<=0, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #15933, #15984 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #16016 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15917, #15983, #16009, #16032 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #16034 `K <- (Al<=0, ID<=4, Na<=0.5, Si<=1.1) [RHS<=0.3]` | #15938, #15942, #15950, #15955, #15959, #15962, #15973, #15988, #15997, #16008, #16037 | condizione ridondante × 11 |
| RHS=K, soglia 0.3 | #16036 `K <- (Ca<=0, ID<=1, Na<=0.1) [RHS<=0.3]` | #15939, #15946, #15952, #15956, #15960, #15967, #15971, #15974, #15981, #15985, #15996, #16003, #16010, #16015, #16018, #16021, #16027, #16033 | condizione ridondante × 18 |
| RHS=K, soglia 0.3 | #16020 `K <- (Ba<=1, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #15958, #16022, #16031 | sbilanciata × 3 |
| RHS=K, soglia 0.3 | #15991 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #15975, #15976, #16014 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16039 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #16040, #16041, #16042, #16047, #16048, #16049, #16051, #16052, #16056, #16057, #16058, #16059, #16060, #16061, #16062, #16063, #16064, #16065, #16066, #16067, #16068, #16069, #16071, #16072, #16073, #16074, #16075, #16076, #16078, #16079, #16080, #16081, #16082, #16083, #16084, #16085, #16090, #16091, #16093, #16094, #16096, #16097, #16098, #16100, #16101, #16102, #16104, #16105, #16106, #16108, #16109, #16110, #16113, #16116, #16117, #16122, #16125, #16126, #16127, #16128, #16134, #16138, #16141, #16143, #16144, #16145, #16146, #16147, #16148, #16149, #16150, #16151, #16152, #16153, #16154, #16155, #16159, #16160, #16161, #16164, #16165, #16166, #16167, #16168, #16177, #16178, #16179, #16182, #16183, #16184, #16185, #16186, #16189, #16192, #16194, #16195, #16196, #16197, #16203, #16211, #16216, #16227, #16230, #16236, #16239, #16241, #16243, #16247, #16249, #16251, #16253, #16255, #16257, #16258, #16262, #16263, #16264, #16267, #16268, #16270, #16274, #16275, #16276, #16277, #16281, #16285, #16287, #16288, #16289, #16290, #16291, #16292 | condizione ridondante × 124; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.2 | #16077 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0) [RHS<=0.2]` | #16043, #16050, #16086, #16092, #16103, #16111, #16114, #16118, #16123, #16129, #16136, #16139, #16142, #16158, #16163, #16171, #16198, #16206, #16214, #16219, #16233, #16244, #16280, #16284, #16286 | condizione ridondante × 25 |
| RHS=K, soglia 0.2 | #16187 `K <- (Ca<=0, Na<=0, Si<=0.2, Type<=0) [RHS<=0.2]` | #16046, #16107, #16112, #16115, #16119, #16124, #16132, #16137, #16140, #16162, #16169, #16201, #16208, #16217, #16225, #16279, #16293 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16259 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16053, #16099, #16190, #16238, #16245, #16272 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16209 `K <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.2]` | #16130, #16133, #16170, #16175, #16176, #16202, #16205, #16224, #16232 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16215 `K <- (Al<=0, Ca<=0, Mg<=0, Na<=0.3) [RHS<=0.2]` | #16180, #16181, #16200, #16207, #16220, #16229, #16231, #16237, #16240, #16242, #16246, #16248, #16250, #16252, #16254, #16256, #16278 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.1 | #16294 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #16295, #16298, #16303, #16304, #16308, #16315, #16318, #16319, #16320, #16321, #16322, #16329, #16337, #16338, #16341, #16343, #16352, #16353, #16354, #16355, #16356, #16357, #16369, #16370, #16371, #16378, #16384, #16388, #16394, #16399, #16400, #16409, #16410, #16413, #16414, #16415, #16416, #16417, #16418 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0 | #16422 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #16423, #16425, #16427, #16428, #16432, #16434, #16435, #16437, #16439, #16441, #16447, #16453, #16454, #16457, #16458, #16460, #16462, #16469, #16471, #16472, #16473, #16474, #16476, #16477 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 11 | #16484 `Ca <- (Type<=15) [RHS<=11]` | #16479, #16481, #16482, #16483 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #16489 `Ca <- (Ba<=0) [RHS<=10]` | #16490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16491 `Ca <- (Al<=0.6) [RHS<=9]` | #16504 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16502 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16493, #16494, #16503, #16505, #16507 | condizione ridondante × 5 |
| RHS=Ca, soglia 9 | #16496 `Ca <- (Mg<=1.5, Na<=1.5) [RHS<=9]` | #16497, #16498, #16499, #16501 | sbilanciata × 4 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16510, #16519, #16520, #16524, #16530, #16533 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16535 `Ca <- (K<=1.3, Si<=1) [RHS<=8]` | #16512, #16515, #16536 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16528 `Ca <- (Al<=0.9, Si<=1.5) [RHS<=8]` | #16513 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16514, #16516, #16521, #16527, #16537, #16538 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16539 `Ca <- (Al<=0.4, ID<=15, Na<=0.7) [RHS<=7]` | #16558, #16559 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16540 `Ca <- (Al<=0.6, ID<=12, Na<=0.7) [RHS<=7]` | #16594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16610 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16542, #16544, #16548, #16573, #16584, #16586, #16602, #16608, #16614, #16628 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16546 `Ca <- (Mg<=1.5, Na<=0.6) [RHS<=7]` | #16585, #16627 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16611 `Ca <- (K<=1.2, Na<=1.5, Si<=1.5) [RHS<=7]` | #16549, #16561 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16557 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #16551, #16554, #16600 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16552, #16556, #16612 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #16587 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #16565 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16591 `Ca <- (K<=0.4, Na<=0.5, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16572 `Ca <- (Al<=1.5, Si<=0.7, Type<=4) [RHS<=7]` | #16578, #16603 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16574 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #16577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16575 `Ca <- (ID<=13, K<=0.3) [RHS<=7]` | #16576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16579 `Ca <- (K<=1.5, Na<=0) [RHS<=7]` | #16589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16596 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #16598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16609 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16618 `Ca <- (Al<=0.5, ID<=15, K<=0.2) [RHS<=7]` | #16620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16683 `Ca <- (Al<=0.1, Si<=1.1, Type<=4) [RHS<=6]` | #16630, #16756 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16808 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #16632, #16633, #16674, #16751, #16752, #16754 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16771, #16810 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16686, #16765 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16671 `Ca <- (Al<=0.2, Ba<=0, Si<=1.1) [RHS<=6]` | #16639, #16699, #16733, #16766, #16793 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16640 `Ca <- (Al<=0.7, K<=0.1, Si<=1.1) [RHS<=6]` | #16757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #16641, #16647 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16720 `Ca <- (Al<=1, Mg<=1.5, Si<=0.2) [RHS<=6]` | #16648, #16678, #16716, #16812 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16649, #16803 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16650 `Ca <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=6]` | #16709, #16711, #16712, #16786 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16788 `Ca <- (Al<=1.5, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=6]` | #16651, #16654, #16657, #16659, #16661, #16663, #16722, #16723, #16734, #16762 | sbilanciata × 9; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16653 `Ca <- (Al<=1.5, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=6]` | #16738, #16739, #16741, #16780 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16655 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #16680, #16758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16656 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16777 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #16658, #16664, #16773, #16778 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16665, #16666, #16763, #16774 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16770 `Ca <- (K<=1.3, Na<=0.5, Si<=1) [RHS<=6]` | #16662 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16775 `Ca <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=6]` | #16667, #16764 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16672, #16682, #16725, #16783 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16748 `Ca <- (Al<=0.7, Na<=1.5, Si<=1.5, Type<=0) [RHS<=6]` | #16673, #16749 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16735 `Ca <- (Al<=1.5, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #16675, #16736, #16740, #16742, #16781 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #16676 `Ca <- (ID<=4, Na<=1.5) [RHS<=6]` | #16689, #16790 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16731 `Ca <- (ID<=15, K<=1, Na<=1, Si<=1.5) [RHS<=6]` | #16677, #16693, #16710, #16729, #16730 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16761 `Ca <- (Mg<=1.5, Na<=0.6, Si<=1.2) [RHS<=6]` | #16694, #16714, #16776 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16695, #16721, #16726, #16732, #16744, #16782 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16701 `Ca <- (Al<=0.1, ID<=15, Si<=1.5) [RHS<=6]` | #16791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16704 `Ca <- (Al<=0.6, ID<=15, Si<=0.4) [RHS<=6]` | #16707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16802 `Ca <- (Al<=1, ID<=11, Na<=1.5, Si<=1.5) [RHS<=6]` | #16708 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16728 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16737 `Ca <- (Al<=0.8, Ba<=0, Na<=0.5, Si<=1.5) [RHS<=6]` | #16747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16794 `Ca <- (Al<=0.7, K<=0.3, Si<=1.5, Type<=0) [RHS<=6]` | #16745, #16796 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16746 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16800 `Ca <- (Al<=0.7, K<=0.3, Si<=1.1, Type<=4) [RHS<=6]` | #16750, #16767, #16789 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16753 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16798 `Ca <- (Al<=0.3, K<=0.5, Si<=1.1, Type<=4) [RHS<=6]` | #16768, #16769, #16799 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16854 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #16814, #17113 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16817, #16960 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16818 `Ca <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=5]` | #17116, #17192 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16952 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #16819 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16821 `Ca <- (Al<=0.1, ID<=15, Na<=0.6) [RHS<=5]` | #17091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16832 `Ca <- (Al<=0.4, Na<=1.3, Si<=0.1) [RHS<=5]` | #16822, #16831, #17041 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17057 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #16824 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #16827, #16846, #16847, #16866, #17003, #17007 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #17076 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16932 `Ca <- (K<=1.2, Na<=0.8, Si<=0.1) [RHS<=5]` | #16830, #16853, #16917, #16943, #16992, #17019 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16836, #16838, #16871, #16872, #16883, #16884, #16907, #16908, #16910, #16911, #16926, #16955, #16999, #17000, #17001, #17002, #17013, #17014, #17015, #17016, #17017, #17056, #17075, #17094, #17098, #17107, #17175, #17197, #17198, #17199 | condizione ridondante × 30 |
| RHS=Ca, soglia 5 | #16904 `Ca <- (Al<=0.5, Mg<=1.5, Type<=1) [RHS<=5]` | #16837, #17096, #17097, #17196 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #17059, #17072 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16842 `Ca <- (Mg<=1.5, Si<=1.4, Type<=1) [RHS<=5]` | #16901, #16905, #17092, #17143, #17160, #17168 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16843 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #16870, #16886, #16906, #16909, #16924, #17106, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17154 `Ca <- (Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=5]` | #16844, #16921, #17031 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16997 `Ca <- (Al<=1, Mg<=1.5, Na<=0.3) [RHS<=5]` | #16845, #16897, #16898, #17125, #17159 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17178 `Ca <- (Ba<=0, ID<=12, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16850, #16851, #16852 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16856, #16874, #16877, #16974, #16976, #16977, #16981, #17128, #17131, #17132 | condizione ridondante × 10 |
| RHS=Ca, soglia 5 | #17118 `Ca <- (ID<=15, K<=0.4, Na<=0.2) [RHS<=5]` | #16857, #17127, #17195 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16859 `Ca <- (Al<=0.5, K<=0.1, Na<=1.1, Type<=0) [RHS<=5]` | #16887 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16860, #16862 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17184 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #16863, #17045, #17147 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16925 `Ca <- (Al<=0.9, K<=1, Mg<=1.5, Si<=0.6) [RHS<=5]` | #16869, #17109 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #16873, #16878, #17100, #17172 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16875 `Ca <- (Al<=0.8, ID<=15, K<=1.3, Na<=0.4, Si<=0.6) [RHS<=5]` | #16975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17187 `Ca <- (ID<=15, Na<=1, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17010, #17089 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17050 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #16888, #17051 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17053 `Ca <- (K<=0.3, Na<=0.4, Si<=1.5, Type<=0) [RHS<=5]` | #16889 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16971 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16890, #16892, #16967, #16969, #16970, #17049, #17052 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16933 `Ca <- (K<=0.4, Na<=1.5, Si<=0) [RHS<=5]` | #16893, #16922, #17004 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #17047 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17124, #17126, #17170, #17181, #17182 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17071, #17171, #17173 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16899, #16930, #16946, #16994, #17156 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #16902 `Ca <- (Al<=1.5, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #17121, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16947 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.5) [RHS<=5]` | #16903, #16998 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17024 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #16912, #17133 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17021 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #16913, #17134 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16914 `Ca <- (Al<=0.4, Na<=0.9, Si<=0.7, Type<=1) [RHS<=5]` | #17135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17018 `Ca <- (Al<=0.3, K<=1.2, Na<=1.5, Si<=0.5) [RHS<=5]` | #16915, #17136 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16916 `Ca <- (Al<=0.3, Na<=1.5, Si<=1.5, Type<=0) [RHS<=5]` | #16972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17006 `Ca <- (Al<=0.4, K<=0.5, Si<=0) [RHS<=5]` | #16918, #17020 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16920 `Ca <- (Al<=0.5, Na<=0.9, Si<=0.3, Type<=1) [RHS<=5]` | #17140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16993 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #16923, #16929, #17033 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16927 `Ca <- (Al<=1.5, ID<=10, Mg<=1.5) [RHS<=5]` | #16958, #17099, #17101, #17103 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #16957, #16991, #17037, #17038 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17032 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #16995, #17022, #17029 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16937 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #17030 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16941 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #16938, #16940, #17027, #17035, #17036, #17039, #17042 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16939, #16948, #16956, #17034, #17095, #17145 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16945 `Ca <- (K<=0.3, Na<=0.4, Si<=1.4) [RHS<=5]` | #16944, #17070 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #17104 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17163 `Ca <- (Mg<=1.5, Na<=0.9, Si<=1.4, Type<=2) [RHS<=5]` | #16954, #17093, #17105, #17144, #17146, #17165, #17169, #17176 | sbilanciata × 8 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16959 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16990, #17054 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16962 `Ca <- (Al<=0.5, ID<=15, K<=0.1) [RHS<=5]` | #16973, #17055 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16979 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16985, #17193 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17011 `Ca <- (ID<=15, K<=0.4, Si<=0.3) [RHS<=5]` | #16988, #17191 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17008 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #17040, #17043, #17112 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17023 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #17026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17044, #17139 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17065 `Ca <- (K<=0.3, Si<=0, Type<=4) [RHS<=5]` | #17046, #17081 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17060 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #17078 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17061 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #17110, #17148 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17062 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #17102 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #17141, #17142 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17079 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #17137 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17158 `Ca <- (Mg<=0, Na<=0.6, Si<=1.2) [RHS<=5]` | #17108 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17117 `Ca <- (ID<=15, K<=0.1, Na<=0.7) [RHS<=5]` | #17129 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130, #17185 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17155 `Ca <- (Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=5]` | #17167 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17204 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Na<=1.5) [RHS<=4]` | #17205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17364 `Ca <- (K<=0.2, Na<=0, Si<=1.4) [RHS<=4]` | #17206, #17220, #17499, #17577 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17208 `Ca <- (Al<=0.8, Na<=0.7, Si<=0) [RHS<=4]` | #17285, #17363, #17610 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17346, #17476 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17211 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #17594 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17212 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #17366, #17432, #17536 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17213 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #17514 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17273, #17275, #17323, #17328, #17336, #17448, #17457, #17460, #17558, #17565, #17617, #17619, #17649, #17667 | condizione ridondante × 14 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17216 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #17284, #17332, #17356, #17557, #17560, #17609, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17217 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.3, Type<=2) [RHS<=4]` | #17254, #17422, #17471, #17548 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17575, #17606, #17645 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287, #17477, #17516 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17439 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.9) [RHS<=4]` | #17223, #17437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17224, #17515 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17225, #17359, #17613, #17674 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17657 `Ca <- (Ba<=0, ID<=15, Na<=0.5, Si<=0.3) [RHS<=4]` | #17226, #17229, #17237 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17404 `Ca <- (Al<=0.2, ID<=15, Na<=1.2, Si<=0.5) [RHS<=4]` | #17227, #17228 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17626 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Si<=1) [RHS<=4]` | #17230, #17259, #17317, #17394, #17520 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17503 `Ca <- (Al<=0.1, ID<=15, K<=0.2, Na<=1.5) [RHS<=4]` | #17231, #17260, #17396, #17407, #17632 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17658 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17369 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #17238, #17368, #17475, #17478, #17486 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17240, #17262, #17263, #17265, #17266, #17267, #17268, #17397, #17398, #17399, #17400, #17583 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17403 `Ca <- (Al<=0.1, ID<=11, Na<=0.3, Si<=1.4) [RHS<=4]` | #17241, #17316, #17408, #17502 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17243 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17245 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #17334, #17393 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17638 `Ca <- (Ba<=0, Mg<=1.5, Si<=1.4, Type<=2) [RHS<=4]` | #17246, #17278, #17342, #17445, #17459, #17461, #17464, #17467, #17468, #17529, #17531 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17247, #17249, #17250, #17456, #17465, #17466, #17532 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17637 `Ca <- (Ba<=2, Mg<=1.2, Si<=1.4, Type<=2) [RHS<=4]` | #17248, #17276, #17280, #17283, #17321, #17326, #17333, #17338, #17339, #17443, #17444, #17450, #17451, #17469, #17501, #17510, #17530, #17543, #17544, #17555, #17556, #17561, #17564, #17669, #17671, #17672 | condizione ridondante × 18; sbilanciata × 8 |
| RHS=Ca, soglia 4 | #17601 `Ca <- (Al<=1.2, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=4]` | #17252, #17274, #17277, #17322, #17324, #17325, #17563, #17654 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253, #17257, #17424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17255, #17376, #17388, #17416, #17549, #17603, #17644 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17256, #17425, #17428, #17472, #17474 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17401 `Ca <- (Al<=0.6, ID<=12, Na<=1.5, Si<=0.3, Type<=0) [RHS<=4]` | #17269, #17271 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17582 `Ca <- (ID<=15, K<=0.3, Na<=1.5, Si<=0.3) [RHS<=4]` | #17270, #17272, #17402, #17584, #17585, #17635 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17521 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=4]` | #17279, #17473 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17281 `Ca <- (Ba<=2, K<=1.5, Mg<=0, Na<=1.4, Si<=1.1) [RHS<=4]` | #17511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17559 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=4]` | #17282, #17327, #17357, #17449, #17458, #17527, #17528, #17652 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17484 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #17286, #17299, #17352, #17485 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17301, #17302, #17492 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17345, #17354, #17355, #17493 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17303, #17304, #17306, #17347, #17487 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17350 `Ca <- (Al<=0.3, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17291, #17293, #17305 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17294 `Ca <- (Al<=0.3, K<=0.3, Na<=1.3, Si<=0.9, Type<=0) [RHS<=4]` | #17298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297, #17488, #17495 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17498 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=4]` | #17300, #17500 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17308, #17662 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17309 `Ca <- (ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=4]` | #17656 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17313 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #17315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17374 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #17314 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17419, #17427, #17602, #17620 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17579 `Ca <- (ID<=15, K<=0.3, Na<=1.1, Si<=1.4) [RHS<=4]` | #17329, #17580, #17581 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17611 `Ca <- (Al<=1.2, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=4]` | #17330, #17446, #17545, #17598, #17615, #17636 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17335 `Ca <- (K<=0.8, Mg<=0.7, Si<=1.5, Type<=4) [RHS<=4]` | #17447, #17470, #17666 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17358 `Ca <- (Al<=0.9, K<=0.4, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17337, #17360, #17362, #17668 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17391, #17604, #17640 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17384 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]` | #17341, #17344, #17361, #17380, #17381, #17382, #17462, #17553, #17605, #17641, #17642, #17643, #17646, #17647, #17655, #17670 | condizione ridondante × 9; sbilanciata × 7 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17370, #17429, #17519, #17533 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17517 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #17371, #17480 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17483 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17546 `Ca <- (K<=0.2, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=4]` | #17375, #17379 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17385 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17653 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=4]` | #17387, #17562 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17629 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.5) [RHS<=4]` | #17395, #17627 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17537 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #17405 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17406 `Ca <- (Al<=0.1, ID<=15, Na<=0.4, Si<=1.1) [RHS<=4]` | #17504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17542 `Ca <- (Al<=1, ID<=11, Si<=0) [RHS<=4]` | #17410, #17412, #17413, #17665 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17411 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17623 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #17414, #17415, #17418, #17622, #17639 | sbilanciata × 5 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17417, #17421 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17426 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6) [RHS<=4]` | #17621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588, #17634 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17479 `Ca <- (Al<=0.3, K<=0, Na<=1.3, Si<=0.4) [RHS<=4]` | #17481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17574 `Ca <- (ID<=15, K<=0, Na<=0.7) [RHS<=4]` | #17506, #17572, #17587 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17507 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.1) [RHS<=4]` | #17633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17534 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #17512, #17591 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17538 `Ca <- (Al<=0.7, ID<=15, Si<=0) [RHS<=4]` | #17541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17550 `Ca <- (K<=1.3, Mg<=0, Na<=0.9, Type<=2) [RHS<=4]` | #17551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17566 `Ca <- (ID<=15, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17578 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17586 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17592 `Ca <- (Al<=0.1, Ba<=0, Na<=1.5, Si<=0.1) [RHS<=4]` | #17596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17593 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #17673 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18396 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #17681, #17741, #17847, #18632, #19015, #19016 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18630 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1.3) [RHS<=3]` | #17682, #19009 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17683 `Ca <- (Al<=1.3, ID<=5, Mg<=1, Na<=1.5, Si<=1.5) [RHS<=3]` | #18930 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17992 `Ca <- (Al<=0.8, ID<=14, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17684, #17686, #17959, #18293, #18298, #18301, #18302, #18304, #18508, #18512, #18705, #18706, #18707, #18708, #18716, #18859, #18860, #19104 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18492 `Ca <- (ID<=13, K<=0.9, Mg<=1, Na<=1.3) [RHS<=3]` | #17685, #18286, #18292, #18299, #18493, #18496, #18503, #18715, #18760, #18763, #18863 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18857 `Ca <- (ID<=1, K<=0.3, Na<=1.5) [RHS<=3]` | #17687, #17963, #18480, #18490, #18753 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18338 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.8, Na<=0.3) [RHS<=3]` | #17688, #18070, #18099, #18210, #18330, #18334, #18339, #18565, #18773, #18793 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18346 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17689, #17696, #17701, #18209, #18790 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17690, #17692, #17693, #17781, #17782, #17788, #18012, #18029, #18213, #18241, #18242, #18316, #18329, #18336, #18514, #18687, #18942, #18948, #19042 | condizione ridondante × 19 |
| RHS=Ca, soglia 3 | #18405 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17691, #17699, #18555 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #17694, #18120, #18269, #18353, #18415, #18730, #18943, #18996, #19086 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #17918 `Ca <- (Al<=0, Mg<=1.5, Si<=0.8) [RHS<=3]` | #17695, #17723, #18257, #18452, #18453, #18688, #18981, #19080, #19081, #19135 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17697 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #18276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17700 `Ca <- (Al<=1.4, Ba<=2, Mg<=0.3, Na<=0) [RHS<=3]` | #18994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17702 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #18349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17703 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17705, #17965, #18581, #18755 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #18307, #18308, #18309, #18583, #18585, #18592 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17707 `Ca <- (Ba<=0, ID<=13, Mg<=1.5, Si<=1.1) [RHS<=3]` | #18590, #18591 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17708 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #18481, #18726, #18891 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17710 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #18849 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18491 `Ca <- (ID<=13, K<=1.4, Mg<=1.5, Na<=0.4) [RHS<=3]` | #17711, #18472, #18475, #18502, #19103 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17712, #17713, #17773, #17774, #17775, #17990, #17994, #18495, #18504, #18762, #18957 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #17714, #18494, #18761, #18887 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #18607, #18997 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #17892, #17913, #17917, #18138, #18150, #18166, #18180, #18222, #18249, #18252, #18255, #18978, #18982, #18985, #18993, #18998, #19074, #19089, #19090 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17717 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #17794, #18980, #18990, #18991 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17793, #18077, #18173, #18184, #18955, #18983, #18989 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #19137 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.5, Type<=2) [RHS<=3]` | #17722 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18666 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #17726 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19095 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #17727, #17728 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18663 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #17729, #17731, #17732, #17733, #19097 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19098 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746, #18311, #18728 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18721 `Ca <- (Al<=0.5, ID<=15, Si<=0) [RHS<=3]` | #17735, #17736, #17747, #17748, #17858, #17998, #18003, #18264, #18667, #18672, #19007, #19099 | condizione ridondante × 12 |
| RHS=Ca, soglia 3 | #19100 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #17737, #17742, #17743, #18668 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #17738, #18637, #18671, #19102 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17739 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.4, Si<=0.5) [RHS<=3]` | #18729 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19019 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Si<=0.7) [RHS<=3]` | #17740, #17846, #18001, #18377, #18665 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #17852, #17854, #17856, #18155, #18284, #18371, #18372, #18385, #18386, #18388, #18389, #18871, #18881 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18162, #18164, #18364 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #17753, #17849, #17850, #17851, #17853, #18004, #18373, #18383, #18384, #18879 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #17754 `Ca <- (ID<=15, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #18880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17755 `Ca <- (ID<=15, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #18890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18263 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #17756, #18007, #18374, #18488, #18889 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17974 `Ca <- (Al<=1.2, ID<=7, Mg<=0.9, Na<=1.3) [RHS<=3]` | #17757, #18501, #19004 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17907 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17899, #17901, #18243 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17761, #17877, #18752, #18951 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18598 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #17763, #17768, #17880, #17908, #17909 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17765 `Ca <- (Al<=0.1, K<=0, Na<=1.5, Type<=0) [RHS<=3]` | #17894, #18358 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17766 `Ca <- (Al<=0.3, K<=0, Na<=1.4, Type<=0) [RHS<=3]` | #17893, #17895, #18360 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17767 `Ca <- (Al<=0.1, K<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #17865, #17866, #17898, #17900 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17769, #17770, #17771, #17776, #17777, #17975, #17981, #17995, #18300, #18303, #18473, #18507, #18511, #18711, #18712, #18713, #18718, #18861, #18865, #19032, #19111, #19112 | condizione ridondante × 22 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17772, #18291, #18703, #18709 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18515 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #17783, #17787, #18028, #18244, #18521, #19122 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18174 `Ca <- (K<=0.4, Mg<=1.5, Si<=0.2, Type<=4) [RHS<=3]` | #17785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17789, #19124 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18819 `Ca <- (K<=1.1, Mg<=0.3, Na<=0.9, Si<=1) [RHS<=3]` | #17795, #17958, #18113, #18114 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18683 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.8, Type<=2) [RHS<=3]` | #17796, #17798, #17800, #17929, #18895, #18898 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17797, #17799, #17806, #17935, #18018, #18019, #18031, #18044, #18064, #18893, #18896, #18897 | condizione ridondante × 12 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17823, #18062 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18557 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1.5, Si<=1.5) [RHS<=3]` | #17802, #17824, #17952, #18549, #18566 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17803 `Ca <- (Ba<=2, Mg<=0.1, Na<=1.5, Si<=1.4, Type<=1) [RHS<=3]` | #18192, #18194, #18900, #18961 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18021 `Ca <- (Al<=0.5, K<=0.6, Mg<=1.5, Na<=0.7, Si<=1.5) [RHS<=3]` | #17804, #18052, #18094, #18130, #18195, #18767, #18901, #18928 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17805, #17926, #18148, #18149, #18247, #18447, #18461, #18517, #19040 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18170 `Ca <- (K<=1.3, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #17807, #18147, #18151, #18458, #18624, #18682, #19034, #19121, #19134 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18816 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=3]` | #17808, #17818, #17957, #18406, #18417, #18567, #18831 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18826 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=3]` | #17809, #17822, #18057, #18124, #18125, #18920 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17810 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.6, Si<=1, Type<=3) [RHS<=3]` | #17821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19039 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #17811, #17924, #17930, #17945, #17946, #17947, #18086, #18527, #18543, #18551, #18552, #18554, #18919 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #18402 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=3]` | #17812 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18833 `Ca <- (K<=1.1, Mg<=1.5, Na<=1.2, Si<=0.1) [RHS<=3]` | #17813, #17815, #18139, #18146, #18178, #18179, #18253, #18836 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17814, #17950, #18167, #18248, #18404, #18440, #18463, #18464, #18519, #18830, #19035 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18250 `Ca <- (Al<=0.9, K<=1.1, Mg<=0.4, Si<=0.1) [RHS<=3]` | #17816, #18137, #18256, #18807, #18834 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #17817, #18266, #18648 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18820 `Ca <- (K<=0.5, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=3]` | #17819, #17820, #18061, #18110, #18144, #18426, #18427, #18428, #18438, #18439, #18832, #18915, #18924 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18172 `Ca <- (K<=0.5, Mg<=0.9, Si<=1.1, Type<=1) [RHS<=3]` | #17825, #17829, #17831, #17832, #17833, #18103, #18104, #18127, #18135, #18136, #18142, #18171, #18181, #18185, #18441, #18907 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #17826, #18335, #18350, #18779, #18925, #19041 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18827 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.4, Si<=1) [RHS<=3]` | #17827, #17828, #18039, #18043, #18102, #18802 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18344 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #17830, #17932, #17942, #17943, #18115, #18216, #18410, #18424, #18425, #18432, #18546, #18547, #18559, #18560, #18742, #18780, #18824 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18804 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.2, Si<=0.9) [RHS<=3]` | #17834, #17923, #17938, #17939, #18048, #18085, #18089, #18430, #18431, #18437, #18623, #18625 | condizione ridondante × 12 |
| RHS=Ca, soglia 3 | #18002 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #17835, #18380, #19020 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17836, #17842, #17843, #17844, #17860 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17837 `Ca <- (Al<=0.5, ID<=12, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17848, #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19024 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Si<=0.3) [RHS<=3]` | #17838, #17839, #17840, #18368, #18390 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17841, #19033, #19113 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18884 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #17845, #18282, #18635, #19067, #19068 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17855 `Ca <- (Al<=0.6, ID<=12, K<=1.5, Na<=1.5, Si<=0.1) [RHS<=3]` | #18387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18482 `Ca <- (ID<=14, K<=0.5, Si<=0) [RHS<=3]` | #17857, #17859, #18008, #18483, #18872, #18886, #19030, #19031 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18219 `Ca <- (Al<=0.6, Na<=0.2, Si<=0.4, Type<=0) [RHS<=3]` | #17861 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #17889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18233 `Ca <- (Al<=0.2, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17868 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18608 `Ca <- (K<=0.1, Na<=1.5, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18359, #18618 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18237 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17872 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17873 `Ca <- (Al<=0.3, K<=0.2, Na<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17874, #17878, #17879, #17888, #17897, #18611 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18574 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #17883 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18323 `Ca <- (Al<=0.4, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #17884 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17885 `Ca <- (Al<=0.9, K<=1.3, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #18655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17887 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18610 `Ca <- (K<=0.3, Na<=1.4, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #18609, #18615 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17896, #18235, #18362 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17905, #17906, #18616 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #17903, #18236, #18619 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18223 `Ca <- (Al<=0.5, Na<=1.5, Si<=0.1, Type<=0) [RHS<=3]` | #17910, #18230 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #17911, #18617 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18015, #18056, #18986, #19075, #19084, #19133 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17914 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #18265, #19091 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18805 `Ca <- (K<=0.6, Mg<=1.5, Na<=1.1, Si<=1) [RHS<=3]` | #17919, #17956, #18084, #18098, #18429, #18803 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #17920, #17921, #18014, #18024, #18027, #18190, #18199, #18200, #18204, #18206, #18322, #18622, #18626, #18686, #18694, #18771, #18906, #18913, #18958, #18963, #18967, #18968, #19045, #19048, #19051, #19062 | condizione ridondante × 25; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17925, #17951, #18058, #18116, #18140, #18444, #18846 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18815 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.5, Si<=0.5) [RHS<=3]` | #17927, #18059, #18118, #18182, #18823, #18829, #19130 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18524 `Ca <- (Al<=1.5, Ba<=1, Mg<=0, Na<=1.2, Si<=1.3) [RHS<=3]` | #17928, #18526, #18536, #18548, #18918 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #17934, #18100, #18442, #18601 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18197 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=1.3, Type<=2) [RHS<=3]` | #17936, #18096, #18217, #18903 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18840 `Ca <- (K<=0.9, Mg<=1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17937, #18030, #18053, #18054, #18055, #18063, #18109, #18126, #18153, #18436, #18810, #18812, #18828 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18746 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=3]` | #17940, #18333, #18345, #18409, #18748, #18782, #18783, #19060, #19061 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #17941 `Ca <- (Ba<=0, K<=1.5, Mg<=1.2, Na<=1.5, Si<=0.6) [RHS<=3]` | #17944, #18553 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17948, #17949, #18060, #18117, #18141, #18434, #18445, #18446, #18923, #18927 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #18843 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #17953 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954, #18069, #18564 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18674 `Ca <- (K<=1.2, Mg<=1.5, Na<=0) [RHS<=3]` | #17955, #18270, #18271, #18272, #18474, #18550, #18602, #18738, #18739, #18740, #18750, #18775, #18776, #18777, #18778, #18944, #18945, #19052, #19053, #19054 | condizione ridondante × 20 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18419, #18597 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17961 `Ca <- (ID<=14, K<=0.2, Na<=0.1, Type<=1) [RHS<=3]` | #18287, #18699 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18852 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #17962, #18499 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19105 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #17964, #18467 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19002 `Ca <- (Al<=0.1, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #17966, #17985, #18381, #19005, #19069, #19070 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977, #18697, #18698, #18714, #18869 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18468 `Ca <- (ID<=6, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=3]` | #17969, #18498 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #17971, #18305, #18394, #18470, #18471, #18584 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18874 `Ca <- (ID<=12, K<=0.2, Na<=0.2, Si<=1) [RHS<=3]` | #17972, #17976, #18163, #18395, #18500, #18638, #18878 | sbilanciata × 5; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17973 `Ca <- (Al<=0.5, ID<=8, Mg<=1.5, Na<=0.3) [RHS<=3]` | #18294 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17980 `Ca <- (Al<=0.9, ID<=15, Mg<=0.3, Na<=1.1) [RHS<=3]` | #17984, #17986, #18506, #18696, #18700, #18864 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17982, #18161, #18288, #18289, #18710, #19071 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #18290, #18295, #18296, #18701, #18702, #18704, #18858 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17989 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.7) [RHS<=3]` | #17988, #18160, #18280, #18281, #18509, #18510, #18717, #18862 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17997 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #18376, #19006 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #18005, #19023, #19026, #19028 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18456 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #18009, #18866 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19047 `Ca <- (Al<=0.2, Ba<=1, K<=1, Mg<=0.6, Na<=1.5) [RHS<=3]` | #18011, #18088, #18203, #18535, #18537, #18620, #18685, #18908, #18964, #18966, #19050 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18035 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.5, Na<=0.9, Si<=0.9) [RHS<=3]` | #18013, #18041 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18809 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=3]` | #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18105, #18106, #18131, #18133, #18152, #18169, #18751, #18769, #18788, #18841, #18842, #18962, #19119, #19127 | condizione ridondante × 17; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18354 `Ca <- (Al<=0.3, K<=1, Mg<=0.6, Na<=1) [RHS<=3]` | #18022, #18207, #18328, #18331, #18774, #18799, #18902, #19046, #19064 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18023, #18196, #18681, #18768, #18905, #18914 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #18026, #18049, #18090, #18108, #18457, #18678, #18684, #18693, #18910, #19037, #19038 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18032 `Ca <- (Al<=1.3, K<=0.9, Mg<=1.5, Na<=1, Si<=0.8) [RHS<=3]` | #18040, #18045, #18071, #18097, #18101, #18183, #18187, #18459, #18621, #18627 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #19094 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=3]` | #18033, #18075, #18318, #18947, #18949 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18680 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #18034, #18545, #19129 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18036, #18037, #18066, #18072, #18123, #18132, #18789, #18821 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18175 `Ca <- (K<=0, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=3]` | #18038, #18129, #18733, #18822, #19126 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18042 `Ca <- (Al<=0.4, K<=1.3, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #18690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #18046, #18047, #18074, #18112, #18128, #18168, #18433, #18435, #18460, #18689, #18917, #18921, #18922, #18926, #19118, #19128, #19131, #19132 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18067 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=3]` | #18443, #18563 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18068, #18532, #18533, #18801, #19066 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18745 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.5, Type<=4) [RHS<=3]` | #18073, #18781, #19059 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18817 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #18076, #18111, #18407, #18531 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18939 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.3, Type<=1) [RHS<=3]` | #18078, #18938, #18977, #19116, #19123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18673 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18079, #18121, #18122, #18558, #18845, #18992 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18952 `Ca <- (Al<=0.9, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=3]` | #18080, #18081, #18995, #19000 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18541 `Ca <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1.5, Si<=1.5) [RHS<=3]` | #18083, #18087, #18091, #18092, #18093, #18095, #18894, #18899, #18911, #18912 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #18974 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #18107, #18676, #18692, #18976, #18984, #19114 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18212 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.3, Na<=1.3, Type<=1) [RHS<=3]` | #18134, #18143, #18795, #18796 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18154 `Ca <- (ID<=15, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18876 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=3]` | #18156, #18158 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #18157, #18159, #18283, #18875 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #18165 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18176 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #18462, #19125 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18932 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #18188, #18208, #18787, #18956 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18766 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18765 `Ca <- (Al<=0.3, K<=0.9, Mg<=1, Na<=1.5, Type<=1) [RHS<=3]` | #18191, #18772, #18800, #18965 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18651, #18784, #18959 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18791 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.5, Na<=1.3, Type<=1) [RHS<=3]` | #18198, #18201, #18770, #18792, #18904, #19120 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18202 `Ca <- (Al<=0.3, Ba<=2, Mg<=0, Na<=1.3, Type<=4) [RHS<=3]` | #18534, #19049 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18315 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #18205, #18317, #19043 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18794 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #18211, #18798 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #18214, #19063 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18215 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.2, Na<=1, Type<=3) [RHS<=3]` | #18652, #18691, #18960, #19044, #19065 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18218 `Ca <- (Al<=0.8, Na<=1, Si<=0, Type<=0) [RHS<=3]` | #18225, #18664, #18835 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18448 `Ca <- (Al<=0.3, Mg<=1, Na<=0.1) [RHS<=3]` | #18220, #18594, #19072 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #19073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #18658 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #18363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18240 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18520 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #18246, #18513, #18518, #18523, #18677 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18259 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #18568, #18570 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18260 `Ca <- (K<=0, Na<=1.5, Si<=0) [RHS<=3]` | #18757, #19107 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #18578 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18262 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #18479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18268, #18653 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #19058 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18351 `Ca <- (Al<=1, K<=0.1, Mg<=0.2, Na<=1.3) [RHS<=3]` | #18275, #18352, #18744 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18277 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=3]` | #18340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18341 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.3, Na<=0.6) [RHS<=3]` | #18278, #18342 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19003 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=3]` | #18285, #18369 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18297 `Ca <- (ID<=4, K<=0.6, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=3]` | #18306, #18929 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19096 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=3]` | #18312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19101 `Ca <- (Ba<=0, ID<=12, Na<=0.8, Si<=0.2) [RHS<=3]` | #18313 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18320 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.6) [RHS<=3]` | #18946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18735, #18797 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18743 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #18326, #19055, #19056, #19057 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18332 `Ca <- (Al<=1.1, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18454 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0) [RHS<=3]` | #18337, #18950 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18343 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18348, #18935, #19083, #19087, #19088 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18357 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18365 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #18400, #19013 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18413, #18561, #18562 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18411 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #18556 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18418 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #18593, #18595, #18613 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937, #19076 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18476 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #18582, #18636, #18695, #19012 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18478 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #18477, #18645, #18888, #19025, #19029 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18484 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #18487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18628 `Ca <- (Al<=0.9, ID<=15, K<=0, Na<=0.7) [RHS<=3]` | #18497, #18641, #18642, #18647, #18870, #18883 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #19078 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #18516, #19093 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18522 `Ca <- (Al<=0.5, Ba<=2, Mg<=1.5, Na<=0.3, Si<=0.3) [RHS<=3]` | #18656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18525 `Ca <- (Al<=0.8, Ba<=1, Mg<=0, Na<=1.4, Si<=1.4) [RHS<=3]` | #18539, #18540 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18731 `Ca <- (K<=1.3, Mg<=0, Na<=1.3, Type<=1) [RHS<=3]` | #18528, #18530, #18542 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18529 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=1.2, Si<=1) [RHS<=3]` | #18544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18538 `Ca <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=1.5, Si<=0.7) [RHS<=3]` | #18916 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18572 `Ca <- (Al<=0.1, K<=0, Na<=1.2, Si<=0.5) [RHS<=3]` | #18576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18587 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.5, Na<=1.1) [RHS<=3]` | #18586, #18649 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18764 `Ca <- (Ba<=0, ID<=13, K<=1.5, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18588, #18650 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18589 `Ca <- (Al<=1, Ba<=0, ID<=15, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18727 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18603 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #18931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #19008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18631 `Ca <- (Al<=0.1, ID<=15, K<=0, Na<=1.5) [RHS<=3]` | #19010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18640 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.4) [RHS<=3]` | #18882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18644 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8) [RHS<=3]` | #19017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19117 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Si<=0.7, Type<=3) [RHS<=3]` | #18679, #18909 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18734 `Ca <- (K<=1.5, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=3]` | #18940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #18785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18971 `Ca <- (Mg<=0.2, Na<=1.5, Si<=0) [RHS<=3]` | #18808, #18973, #19022 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18853 `Ca <- (ID<=13, K<=0.2, Na<=0) [RHS<=3]` | #18856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18854 `Ca <- (ID<=14, K<=0.1, Na<=0.1) [RHS<=3]` | #18885 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18979 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #18936, #19115 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18953 `Ca <- (Al<=0.8, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=3]` | #18988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #19914, #21154 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19142 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #20891 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #21057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21268 `Ca <- (ID<=4, K<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #19144, #19746, #20168, #20931, #21398 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20895 `Ca <- (Al<=0.1, ID<=8, K<=0, Na<=1.5) [RHS<=2]` | #19145, #19415, #21401 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21405 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.7) [RHS<=2]` | #19146, #19150, #19419, #19430, #21461 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19147, #20606, #20957 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21411 `Ca <- (Al<=0.2, ID<=15, K<=0, Si<=0.7) [RHS<=2]` | #19148, #19429, #19720, #19723, #21410 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21407 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #19151 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19154 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #19403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19155, #19156, #19416, #19437, #19636, #21039, #21385 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20631 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #19157, #19209, #19618, #19619, #19659, #19660, #20419, #20989 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19159 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=0.3, Si<=1.2) [RHS<=2]` | #19226, #21041, #21160 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181, #21283 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19161, #19200, #19653, #19705, #19709, #19710, #20423, #20424, #20450, #21420, #21522, #21561 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #19631 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=0.4) [RHS<=2]` | #19162, #20793, #21424 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19163, #21419 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21374 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=1) [RHS<=2]` | #19164, #19166, #19626, #19717, #19725, #19727, #19730, #19732, #19734, #19735, #21021, #21386, #21388, #21521 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19165 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.2) [RHS<=2]` | #19167, #19168, #19287, #19288, #19289, #19291, #19292, #19293, #19294, #19307, #19308, #19309, #19311, #19313, #19315, #19664, #19676, #19677, #19678, #19679, #19681, #19682, #19684, #19689, #19691, #19696, #19699, #19700, #19701, #19702, #19703, #21285, #21288, #21292, #21293, #21294, #21296, #21299, #21300 | condizione ridondante × 37; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19169 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19240, #19256, #19314, #19680, #19690 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19170 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19296, #19297, #19298, #19299, #19303, #19316, #19319, #19320, #19683, #19685, #19686, #19687, #21297 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #20454 `Ca <- (Ba<=0, ID<=14, Mg<=0.7, Na<=1.4, Si<=1.3) [RHS<=2]` | #19171, #19232, #19237, #19239, #19241, #19242, #19243, #19244, #19246, #19255, #19257, #19258, #19259, #19260, #19603, #19604, #19605, #19606, #19610, #19612, #19613, #20390, #20458, #20463, #20465, #20466, #21295, #21306 | condizione ridondante × 23; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19172 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=1.3) [RHS<=2]` | #19180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #19174, #20815 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19663, #20416, #20630, #20816 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19642 `Ca <- (Al<=0.5, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=2]` | #19176, #20470 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19177 `Ca <- (Al<=0.8, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #20471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19178, #19712, #19715, #20472, #21370 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19295, #21016, #21164 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19182 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #20523, #20528, #21430 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19184 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #19189, #20330, #20671, #21348, #21444 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #20524, #20560 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20564 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.3) [RHS<=2]` | #19186, #19490, #19527, #19553, #19563, #20056, #20057, #20058, #20718, #20720, #20721, #20728, #20749, #20762, #20925 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #19187, #19345, #19346, #19349, #19350, #19354, #19355, #19356, #19357, #19796, #19834, #19835, #19836, #19858, #19862, #19870, #19906, #19924, #19936, #19991, #20320, #20345, #20380, #20381, #20386, #20389, #20504, #20507, #20715, #20716, #20761, #20766, #20771, #20978, #21134, #21321, #21325, #21481, #21495, #21537 | condizione ridondante × 40 |
| RHS=Ca, soglia 2 | #19188 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Na<=0) [RHS<=2]` | #20342, #20415, #20928 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19190, #19998 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19192 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.3, Na<=0) [RHS<=2]` | #19425, #19514, #19544, #19545, #19790, #19846, #19879, #20294, #20590 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #20513 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19193, #19492, #19515, #19996, #20341, #20352, #20407, #20571, #20582, #20688, #20927, #21098, #21133, #21144, #21327, #21457, #21475 | condizione ridondante × 12; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19194 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=0) [RHS<=2]` | #19550, #19571, #19775, #20288, #20355, #20358, #20364, #20404, #21510 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #19262, #21376 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19336 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #19196, #19726, #19728, #20417, #21173, #21329 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19197 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=1.1) [RHS<=2]` | #19261, #20110, #20112, #20114, #20116, #20395, #20396, #20794 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20392 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #19198, #20654, #20843, #21145, #21516 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19199 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Si<=0) [RHS<=2]` | #19334, #19504, #19584, #19745, #19774, #19789, #19807, #19876, #20158, #20227, #20360, #20493, #20541, #20831, #21149, #21331 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #19201 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #20789, #21423 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21509 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #19202, #19233, #19276, #19277 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20487 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #19203, #19406 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19205, #19711, #21379 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19207, #19215, #19216, #19317, #19665, #20780, #20913, #20985, #20997, #20998, #20999, #21017, #21085, #21087, #21165, #21179 | condizione ridondante × 16 |
| RHS=Ca, soglia 2 | #20642 `Ca <- (ID<=10, K<=1.3, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19208, #19649 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19214 `Ca <- (ID<=15, K<=0.6, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #19210, #20992, #21009, #21010, #21075, #21084 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19211, #19614, #19617, #19623, #20448, #20547, #20633, #20814, #20879, #20912, #20933, #20993, #21073, #21413 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #20640 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #19212, #20639, #20652, #21006, #21078 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19213, #19223, #19225, #21035, #21094, #21303 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #19217, #19290, #20455, #20784, #20994, #21007, #21074, #21081 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #21043 `Ca <- (Al<=1.3, ID<=15, K<=1.1, Mg<=0.4, Na<=0.3) [RHS<=2]` | #19218, #19219, #19227, #19305, #21024, #21044, #21045, #21089, #21090, #21302 | sbilanciata × 6; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19634 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19220, #20432, #21015, #21023, #21163, #21170 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20646 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #19221, #20632 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19640 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #19222, #19639, #21029, #21030, #21032, #21034, #21168 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21262 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #19224, #19409, #19411 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21026 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1.3, Na<=0.5) [RHS<=2]` | #19228, #21012, #21082, #21093 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20914 `Ca <- (Fe<=0, ID<=13, K<=0.5, Si<=0) [RHS<=2]` | #19231, #19265, #19270, #19918, #20367, #20368, #20398, #20399, #20598, #20599, #20601, #20604, #20605, #20903, #21158, #21159, #21506 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #20468 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Na<=1.4, Si<=0.2) [RHS<=2]` | #19234 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20792 `Ca <- (Al<=0.2, Ba<=1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #19235 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20444 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19236, #19602 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21072 `Ca <- (Ba<=1, ID<=15, K<=1.5, Mg<=0, Na<=0.8) [RHS<=2]` | #19238, #19675, #20449, #20783, #20987, #20990, #21284 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20460 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #19245, #19247, #19607 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19248, #19250, #19252, #19253, #19254, #19608, #20453, #20456, #20457, #20785 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20461 `Ca <- (Ba<=0, ID<=10, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19249, #19609 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20459 `Ca <- (Ba<=0, ID<=14, Mg<=0.7, Na<=0.4, Si<=1.4) [RHS<=2]` | #19251, #20796, #20799, #20800, #20813, #21092 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19263 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #19473, #20473, #20764 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19269 `Ca <- (Ba<=1, Fe<=0, ID<=9, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #19268, #20443 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19564 `Ca <- (Al<=1.3, K<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=2]` | #19271 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19566 `Ca <- (Al<=1.3, K<=0, Na<=0.4, Si<=0.3, Type<=2) [RHS<=2]` | #19272 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19568 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #19273, #19761 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20823 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #19274, #19657 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20835 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #19275, #19589, #19658 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19279 `Ca <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0) [RHS<=2]` | #19493, #20569, #20958 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #19280, #20496, #21282, #21512 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19281 `Ca <- (Ba<=1, ID<=1, Mg<=1.5, Na<=0.3) [RHS<=2]` | #20497, #21281, #21513 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19282 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #20821, #21259, #21277 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21056 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #19284, #19655, #19740, #19741, #19742, #20422, #21391, #21418, #21422, #21558, #21560, #21562 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #21377 `Ca <- (Al<=0.5, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #19285, #19706, #21559, #21563 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19286 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #21286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19688 `Ca <- (Al<=0.8, ID<=10, K<=0.4, Mg<=1.3, Na<=1.5, Si<=1.5) [RHS<=2]` | #19300, #19301, #19302, #19318, #21298 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20431 `Ca <- (ID<=9, K<=0.6, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19304, #20421, #20427, #20429, #20430 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19306 `Ca <- (ID<=15, K<=1.1, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #19694, #19695, #20628, #20629 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #19310, #19312, #19668, #19670, #19693, #19697, #19698, #20995, #21002, #21008, #21080 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19326 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #20837, #20878 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19327 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Type<=2) [RHS<=2]` | #19597, #20832 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19328 `Ca <- (Al<=0.5, K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #21323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19330 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #20773 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19333 `Ca <- (ID<=9, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #19331, #20635 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19337 `Ca <- (ID<=10, K<=1.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19729 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20387 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19338, #19342, #20836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20854 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19821 `Ca <- (Al<=0.6, K<=0.8, Mg<=1.4, Na<=1.2, Si<=0.2) [RHS<=2]` | #19340, #19380, #19384, #19769, #19819, #19820, #19823, #19863, #20009, #20077, #20089, #20200, #20204, #20222, #20223, #20226, #20286, #20857, #21189 | condizione ridondante × 13; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #20361 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #19341, #19343, #19353, #19358, #19468, #19485, #19576, #19590, #19767, #19768, #19817, #19878, #19883, #19884, #19930, #19931, #19939, #19940, #19994, #20128, #20289, #20362, #20375, #20481, #20556, #20557, #20732, #20748, #20865, #21147, #21367, #21492, #21525, #21552, #21554 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 2 | #19772 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=1.4, Si<=0.1) [RHS<=2]` | #19344, #19377, #20225, #20233, #20234, #20235, #20860, #20982, #21192 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #20100, #20866, #20873, #21243, #21244, #21257 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19348, #19351, #19352, #20708, #20723, #20724 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20553 `Ca <- (Ba<=0, Mg<=0, Na<=1.5, Si<=0.2) [RHS<=2]` | #19360, #20623, #20777, #21429 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19546 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #19362, #20081, #20095, #20596 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20067 `Ca <- (Al<=0.6, Ba<=1, K<=0.9, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #19363, #19364, #19373, #20026 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20326 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #19365, #19367, #20333, #20662, #21182, #21194, #21197, #21198, #21199, #21200 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21196 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=1.5, Si<=0.5, Type<=2) [RHS<=2]` | #19366, #21224 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19557 `Ca <- (Ba<=0, K<=1.5, Mg<=0.5, Na<=0.8, Si<=0.9) [RHS<=2]` | #19368, #19369, #19370, #19371, #19491, #20756, #21183 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19374, #19375, #19379, #20059 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19556 `Ca <- (Ba<=0, K<=0, Mg<=1.4, Na<=1.3, Si<=1.1) [RHS<=2]` | #19378, #19519, #19538, #19559, #19561, #20008, #20102, #20587, #20588, #20592, #20856, #20867 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20071 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #19381 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19382, #19385, #19386, #19771, #19780, #19782, #20012, #20025, #20212, #20219, #20224, #20377, #20729, #21191, #21215, #21221, #21528 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19822 `Ca <- (Al<=1.1, K<=1, Mg<=1.4, Na<=1.2, Si<=0.1) [RHS<=2]` | #19383, #19387, #20079, #20290, #21187, #21536 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20687 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19388, #19389, #20028, #20033, #20036, #20090, #20091, #20092, #20094, #20673, #20677, #20750, #21209, #21241 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20125 `Ca <- (K<=0.8, Mg<=0.7, Na<=1.3, Si<=1.1, Type<=0) [RHS<=2]` | #19390, #20124, #20138, #20140, #20159, #20189, #20190, #20191, #20243, #20244, #20263, #20309, #20314, #20315, #20318, #20574, #20589, #20594 | condizione ridondante × 14; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21337 `Ca <- (Al<=0.9, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9, Type<=3) [RHS<=2]` | #19391, #20075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392, #20030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21184 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.7, Na<=1.5, Si<=0.7, Type<=3) [RHS<=2]` | #19393, #19394, #20052 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19847 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #19840, #19841, #19843, #19849, #19850, #19894, #20015, #20206, #20295, #20296, #20297, #20298, #20312 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #19472 `Ca <- (Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.4, Type<=0) [RHS<=2]` | #19396, #20597, #21255, #21256 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19397, #19407, #20498, #20529, #20960, #21515 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19399, #19400, #19413, #19423, #19440, #19692, #19724, #20176, #20179, #20941, #21004, #21036, #21308 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #21408 `Ca <- (Al<=0.8, ID<=15, K<=0, Si<=0.3) [RHS<=2]` | #19401, #19448, #20942 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21471 `Ca <- (Al<=0.4, ID<=14, K<=0.1, Na<=0.8, Type<=1) [RHS<=2]` | #19402, #21465 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19446 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19404, #21470 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21267 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19408, #20532 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19410, #19412, #19424, #19671, #20428, #20435 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20893 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #19414 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20890 `Ca <- (Al<=0.4, ID<=14, K<=0.1, Na<=0.1) [RHS<=2]` | #19417, #19427, #20949 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19421 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.2, Si<=1) [RHS<=2]` | #21462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19422 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19426 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #20952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21406 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #19428 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21400 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=2]` | #19431, #21409 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20892 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.3) [RHS<=2]` | #19432, #20441 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #19435, #20940 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20897 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=1) [RHS<=2]` | #19438, #20175 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21055 `Ca <- (Al<=0.1, ID<=3, Si<=1.4) [RHS<=2]` | #19441, #20500, #21390, #21412, #21416 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20645 `Ca <- (ID<=2, K<=0.1, Mg<=1.5, Na<=1.3) [RHS<=2]` | #19444, #19651, #19673, #20177, #21265 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19445 `Ca <- (Al<=1.1, ID<=7, K<=0, Na<=1.4, Si<=1) [RHS<=2]` | #20178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19447, #20647 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21058 `Ca <- (K<=1.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=2]` | #19449, #19486, #19941, #19979, #20120, #20160 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21355 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19470, #19942, #19943, #19944, #20325, #21357, #21427, #21546 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19452, #19475, #19478, #19921, #19960, #19961, #19980, #20130, #20146, #20150, #20327, #20917, #21062, #21136, #21313 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19453 `Ca <- (Ba<=1, Mg<=0, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #20916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19454 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #21225, #21226, #21227, #21242, #21253 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #19455, #20184, #20581 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19496 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=2]` | #19456, #19806 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20920 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #19457, #19462, #20334, #20336, #20575, #20701, #20727, #21201, #21222, #21339, #21437 | sbilanciata × 7; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19458 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.1, Type<=2) [RHS<=2]` | #19459, #21203, #21204 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19484 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #19460, #19976 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19461 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19476, #19477, #19479, #20338, #21251, #21252, #21254 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19463, #19510, #19562, #20552, #20578, #20919, #20923, #21112, #21114, #21450 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19501 `Ca <- (Ba<=1, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=2]` | #19464, #19792 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21328 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #19465, #20351 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19890 `Ca <- (Al<=0.8, K<=1, Mg<=0.3, Na<=0.2, Si<=1.4) [RHS<=2]` | #19467, #19480, #19495, #19554, #19881, #19900, #20217, #20259, #20579, #21236, #21237, #21238 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19499 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.3, Si<=1.1) [RHS<=2]` | #19469, #19500, #19521, #20022, #20023, #20709 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21354 `Ca <- (Al<=0.8, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #20322, #21425 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19474 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #19483, #20339 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20922 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #19481, #20337, #20593, #21342 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19487, #19542, #19547, #20739 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19488 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #19513, #20099, #20591, #20595, #20704, #20743, #21233 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19497 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19498 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.3) [RHS<=2]` | #20020 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21477 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887, #19983, #21500 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19800 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #19503, #20267, #20694, #21230 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20408 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #19505 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19522 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.4, Si<=1) [RHS<=2]` | #19506, #20019, #20045, #20103, #20583 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20744 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.6, Na<=1, Si<=0.7) [RHS<=2]` | #19507, #19525, #19526, #19532, #19548, #20044, #20060, #20078, #20085, #20087, #20664, #20706, #20707, #20711, #20713, #20725, #20741, #20742, #21180, #21223, #21231, #21235 | sbilanciata × 13; condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19508 `Ca <- (Ba<=0, K<=0.5, Mg<=1.5, Na<=1, Si<=0.4) [RHS<=2]` | #20040, #20737 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19875 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19511, #19555, #19791, #19793, #19797, #20299, #20580, #20691 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19516, #19533, #19551, #20055, #20080, #20563, #20726, #20755 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19517 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Si<=1.4) [RHS<=2]` | #20921, #21341, #21349, #21436, #21451, #21454 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #20035, #20041, #20043, #20049, #20050, #20072, #20082, #20083, #20106, #20107, #20585 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20558 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #19520, #19535, #20703, #20926, #21125 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19523 `Ca <- (Ba<=0, K<=1.5, Mg<=0, Na<=1.5, Si<=0.4) [RHS<=2]` | #19524, #20104, #20668, #20753 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19528, #19529, #19530, #19839, #19848, #20343, #20722, #21131, #21246 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #19531, #20331, #21213, #21346, #21347, #21350, #21438, #21443 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19534, #20765 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #19536, #20344, #21132, #21449 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19537 `Ca <- (Ba<=0, K<=0, Mg<=0.5, Na<=1.4, Si<=1.5) [RHS<=2]` | #20051, #20062, #20084, #20088, #20096, #20101, #20109, #21335, #21432 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018, #21435 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #20736, #20740 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19543 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.7, Si<=0.7) [RHS<=2]` | #20086, #20738, #20757, #21234 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19552 `Ca <- (Ba<=1, K<=1, Mg<=0.7, Na<=0.1, Si<=1.1) [RHS<=2]` | #20576 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19558 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=0.4, Si<=1.5) [RHS<=2]` | #19911, #20700 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20518 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19560, #19880, #19905, #19932, #19978, #19981, #19982 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19565 `Ca <- (Al<=1.2, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #19588, #19593 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19569 `Ca <- (Al<=0.4, K<=0, Na<=0.7, Si<=0.3, Type<=2) [RHS<=2]` | #19766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20938 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #19572, #20403, #20545, #20546, #20840, #20841, #20907 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20554 `Ca <- (Ba<=0, Mg<=0.5, Na<=1.5, Si<=0) [RHS<=2]` | #19579, #19877, #19928, #20567, #20627, #20747, #20861, #20969, #20971, #20973, #20984, #21361, #21426, #21553 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19580 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #19583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20830 `Ca <- (Al<=0.5, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #19581 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20848 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #19599, #19601, #20139, #20141, #20319, #20849, #21116, #21129 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20477 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #19600, #21541 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #19611, #21301 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #20335, #20751, #20929, #21071 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19616 `Ca <- (ID<=15, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19661, #20369, #20474, #20991 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #19662, #20988 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #20798, #21003, #21013, #21020, #21162 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20452, #20483, #20790, #21507 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #21014, #21025, #21033 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #21011, #21161 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21463 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19638 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #21028, #21167 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #21018, #21031, #21169 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19644 `Ca <- (Al<=0.8, ID<=6, Mg<=1.3, Na<=0.2) [RHS<=2]` | #21040 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19645 `Ca <- (Al<=0.8, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20445, #20484, #21508 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #21038, #21172 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19650 `Ca <- (Al<=0.1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #19743, #20494, #20495, #20939, #21397 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20820, #20894, #20898 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #19654, #19747, #20486, #21266, #21396 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21001 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=2]` | #19666, #19667, #20170, #20437, #20781, #21000, #21287 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19708 `Ca <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.4, Si<=0.2) [RHS<=2]` | #19669, #19672, #19674 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19704, #19714, #20425, #21380, #21519 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19707 `Ca <- (Al<=1.3, ID<=15, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #20004, #20853, #20996, #21077, #21330 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21389 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #19713 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21402 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #19716, #19719, #21404 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19721 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Mg<=1.4, Si<=1.1) [RHS<=2]` | #19722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20953 `Ca <- (Ba<=0, ID<=12, K<=0.1, Na<=1.2, Si<=0.4) [RHS<=2]` | #19738 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19739 `Ca <- (Al<=0.3, Ba<=0, ID<=15, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #20608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19752 `Ca <- (Al<=0.7, K<=1.3, Mg<=0, Na<=0.4, Si<=1.5) [RHS<=2]` | #19997, #19999, #20186, #20659, #20666, #20676, #21097 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #19753, #20660 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #20001 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19755 `Ca <- (Al<=0.7, K<=1.2, Mg<=0, Na<=0.6, Si<=1.4) [RHS<=2]` | #20194 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20615 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19756, #21478, #21496, #21497 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19757 `Ca <- (Al<=1.3, K<=1.2, Mg<=0.2, Na<=0.2, Si<=0.5) [RHS<=2]` | #19812, #20695 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20510 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19759, #19811, #19891, #20260, #20262, #20522, #21101, #21102, #21106, #21119 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19908 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19760, #20003, #21135 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20517 `Ca <- (Al<=1.1, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19763, #20503 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20371 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19770, #19801, #19803, #20221, #20236, #21190 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19773, #19882 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19777 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.8, Si<=0.3) [RHS<=2]` | #19873, #20010, #20201, #20205, #20283, #20291, #20300, #20301, #21526 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21534 `Ca <- (Al<=0.8, K<=1.3, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #19778, #19783, #19861, #19874, #20011, #20066, #20202, #20284, #20285, #20287, #20292, #20293, #20964, #20976, #20977, #21193, #21205 | condizione ridondante × 10; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19779, #19784, #19860, #19864, #20024, #20203, #20211, #21206, #21533, #21535, #21549 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19781 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19824, #19867 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21532 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Si<=0.3, Type<=2) [RHS<=2]` | #19785, #20014, #20061, #20213, #20859, #20868, #21550 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20384 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20370, #21207 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19788, #20232, #21529 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19794, #19971 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690, #20719 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19798 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #19809, #20218, #20692 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19799 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20063 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20698 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.1, Na<=1.5, Si<=0.1) [RHS<=2]` | #19802, #19893, #20657, #20696 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #20230, #21220 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20656 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #19808, #20658, #20758 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19838 `Ca <- (Al<=0.6, K<=1, Mg<=0.5, Na<=0.6, Si<=1.4) [RHS<=2]` | #19810, #19854, #19888, #20207, #20208, #20210, #20216, #20261, #20303, #21208 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19830 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #19813, #19832, #20271, #20272, #20274, #20275 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19814 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=2]` | #19923, #19965, #20258 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19815 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #20197, #20199, #20273 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19816, #19885, #20196, #20209, #21103, #21113 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19898 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=2]` | #19818, #19896, #19901, #19902, #20016, #20017, #20093, #20270, #20304, #20305 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21527 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #19827, #20031, #20863 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19828 `Ca <- (Al<=0.8, K<=0, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #19865, #19866, #20302, #21530, #21540 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20388 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19829, #21557 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19964 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3, Si<=1.5, Type<=3) [RHS<=2]` | #19833, #20053, #20255, #20714 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19837 `Ca <- (Al<=0.5, K<=1, Mg<=0.9, Na<=0.2, Si<=1.5) [RHS<=2]` | #19842, #21245 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19845 `Ca <- (Al<=0.3, K<=0.5, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19844, #20215, #21212, #21248 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19851 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.6, Si<=1.4) [RHS<=2]` | #19852, #19853, #19904, #19966, #20306, #21186 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19856 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=2]` | #19859 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19857 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #20220, #20231, #21216 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19868 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #20268 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20269 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19871, #20378, #20965, #21503 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19872 `Ca <- (Al<=0.9, K<=1, Mg<=1.5, Na<=0.4, Si<=0.4) [RHS<=2]` | #19897, #20046, #20276 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19889, #20350, #21118 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19892, #20228, #20229, #20730, #20733, #20734, #20745, #20966, #21188 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #19895, #21434 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19927 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.5, Si<=1.2, Type<=3) [RHS<=2]` | #19903, #19935, #19955, #20760 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20613 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19909, #21485, #21494 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21484 `Ca <- (Al<=0.1, Mg<=0.2, Na<=1.5, Si<=0.1) [RHS<=2]` | #19912, #19968, #19969, #19970, #20321 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21479 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.6, Si<=0.2) [RHS<=2]` | #19913, #19937, #19995, #21369 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21311 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #19920, #19967 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20135 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.3, Si<=0.6, Type<=0) [RHS<=2]` | #19922, #20131, #20142, #20144 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21063 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=0) [RHS<=2]` | #19926 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20379 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #19929, #20405, #20622, #20746, #20774, #20842, #20962, #20970, #20972, #20980, #21258, #21392, #21489, #21498 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #19933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Si<=0, Type<=4) [RHS<=2]` | #20968 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20148 `Ca <- (K<=0.5, Mg<=0.7, Na<=1, Si<=1.3, Type<=0) [RHS<=2]` | #19946, #19948, #19950, #19952, #20143, #20147, #20151, #20162, #20248, #20249, #20252, #20254, #20264, #20265, #20278, #20279, #20310, #20311, #20317 | condizione ridondante × 11; sbilanciata × 8 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19951, #19959, #20245, #20246, #20247, #20251, #20277, #21185 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19949 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.4, Si<=1.4, Type<=0) [RHS<=2]` | #19984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21109 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #19953, #20253 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19957 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #19956, #20118, #20250, #21108 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19958 `Ca <- (Al<=0.2, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #20237, #20256, #20257 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21068 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #19962, #19972, #19977, #20154 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19963 `Ca <- (Al<=0.2, Mg<=0.8, Na<=0.4, Si<=1.5, Type<=0) [RHS<=2]` | #20307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19974 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19973, #19975 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21146 `Ca <- (K<=1.3, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129, #20555, #21150, #21476 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20000 `Ca <- (Al<=0.5, Ba<=1, K<=1.3, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=2]` | #20002, #21214 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20981 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #20005 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21442 `Ca <- (Al<=1.1, Ba<=1, K<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #20006, #20858, #20869 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20007 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.7) [RHS<=2]` | #20013, #20855 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20686 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.5) [RHS<=2]` | #20021, #20034, #20105, #20710, #21210, #21240 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21211 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=4) [RHS<=2]` | #20029, #20076, #21250 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20509 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #20032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20410 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #20037, #20717 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #20038, #20042, #21229 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21320 `Ca <- (Al<=0.1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=2]` | #20054 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20974 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=2]` | #20064, #20862, #20864, #20870, #20874, #20979, #20983 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21249 `Ca <- (Al<=0.8, Ba<=1, Mg<=0, Na<=1.5, Si<=0.7, Type<=4) [RHS<=2]` | #20068, #20070, #21195 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20681 `Ca <- (Al<=0.5, Ba<=1, Mg<=0, Na<=1.5, Si<=0.7) [RHS<=2]` | #20069 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20073 `Ca <- (Al<=0.4, Ba<=1, K<=1.3, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=2]` | #20098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21232 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.2, Na<=1.5, Si<=0.6, Type<=4) [RHS<=2]` | #20074, #20097 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21439 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #20108, #21340, #21343, #21345, #21453 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21366 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20621, #20626, #20851, #21356, #21428, #21523, #21551 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21059 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #20121, #20123, #20126, #20188 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21099 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #20122, #20187, #21121 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20132 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #20134, #20137, #20192, #20193 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #20133, #20282, #21128 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #20145, #20149, #20155, #20156, #20266, #20316, #21120, #21124, #21127, #21140 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20152, #21122, #21138 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20161 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #20280, #20281, #21110, #21130 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #20163, #21067, #21126, #21139 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21261 `Ca <- (ID<=12, K<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20164, #21274 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20165 `Ca <- (ID<=12, K<=0.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #20169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20530 `Ca <- (Al<=0.7, ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20166, #20172, #20533, #20543 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20531 `Ca <- (Al<=0.8, ID<=12, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #20167, #20534, #20535, #20537, #20539 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20173 `Ca <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.3, Type<=1) [RHS<=2]` | #20609 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20838 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.1) [RHS<=2]` | #20174, #20542, #20888 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20180 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6, Type<=0) [RHS<=2]` | #20436, #20438, #21079 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #20198 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21100 `Ca <- (Al<=1.3, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #20238, #21332, #21336 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21524 `Ca <- (Al<=1.3, K<=0.4, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #20239, #20852 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20240 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.3, Si<=1.5, Type<=0) [RHS<=2]` | #20241, #20242 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21317 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #20308, #21107 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20323 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #20324, #20625, #21539, #21543, #21545, #21547 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20675 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=0.3, Si<=1.5) [RHS<=2]` | #20332, #20665, #21181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20514 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #20340, #20413, #20519, #21318, #21448 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20346 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #21455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20670 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Si<=1.5) [RHS<=2]` | #20347, #20672, #21456 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20348 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20383 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Si<=0.1) [RHS<=2]` | #20385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20400 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #20393, #21083 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #20602, #20779, #21505 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #21338, #21440, #21441 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #21445, #21447 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #20418, #20420, #20426, #20433, #21027 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21381 `Ca <- (Al<=0.8, ID<=5, Mg<=1.5, Si<=0.2) [RHS<=2]` | #20447 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21421 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #20451, #21289, #21520 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20469 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=2]` | #20462, #20475, #20791, #20812, #20817, #20818, #21095, #21096 | sbilanciata × 8 |
| RHS=Ca, soglia 2 | #20485 `Ca <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #20538 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #21514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21054 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #20501, #20634 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21486 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Si<=1.5) [RHS<=2]` | #20505, #21319 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20512 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20506, #21104, #21105, #21452 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20616 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #20508, #20620, #21322 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20544 `Ca <- (Ba<=0, ID<=12, Na<=0.4, Si<=0.2, Type<=1) [RHS<=2]` | #21394 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20549 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.6) [RHS<=2]` | #20562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20551 `Ca <- (Ba<=0, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #20674, #20689, #20705, #20752, #20768, #20776, #21217, #21218, #21219 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #20685, #20702, #20754, #20924 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20584 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=1, Si<=1.5, Type<=1) [RHS<=2]` | #20586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20607 `Ca <- (Ba<=0, ID<=15, K<=0.1, Na<=0.8, Si<=1, Type<=1) [RHS<=2]` | #21178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20637 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #21414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20641 `Ca <- (ID<=7, K<=1.1, Mg<=1.3, Na<=0.4) [RHS<=2]` | #20651, #21171 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20648 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20655 `Ca <- (ID<=13, K<=0.3, Si<=0) [RHS<=2]` | #20930, #21270 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20661 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #20678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20699 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #20680, #20682, #20693 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21359 `Ca <- (Al<=0.1, Mg<=1.3, Si<=0.3, Type<=1) [RHS<=2]` | #20683 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21480 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20684 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20763 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.3) [RHS<=2]` | #21202 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20778 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #21504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20839 `Ca <- (Ba<=1, ID<=14, K<=0.1, Na<=0) [RHS<=2]` | #20787, #20889, #21042, #21086 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20788 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20795, #21076 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21019 `Ca <- (Al<=0.2, ID<=15, K<=1.5, Mg<=1.5, Na<=0.3) [RHS<=2]` | #20803, #21166 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20806 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20804, #21091 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20808 `Ca <- (Al<=0.5, Ba<=0, ID<=10, Mg<=0.8, Na<=0.7) [RHS<=2]` | #20809, #20810 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20819 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.3, Na<=1.3) [RHS<=2]` | #21291 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21051 `Ca <- (Al<=0.4, ID<=15, Si<=0) [RHS<=2]` | #20846, #21053, #21383 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #20850 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20963 `Ca <- (Al<=0.1, Ba<=1, Mg<=1.3, Si<=1, Type<=1) [RHS<=2]` | #20871, #20872 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21151 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.5, Si<=0) [RHS<=2]` | #20875, #20876, #21152, #21488, #21491 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20899 `Ca <- (Al<=0.4, ID<=8, K<=0, Na<=1.4) [RHS<=2]` | #21264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20900 `Ca <- (Al<=0.4, ID<=2, K<=0, Na<=1.5) [RHS<=2]` | #21417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20943 `Ca <- (Ba<=0, ID<=15, K<=0, Na<=1.4, Si<=0.8) [RHS<=2]` | #20947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20950 `Ca <- (Ba<=0, ID<=10, K<=0.1, Na<=0.7, Si<=1) [RHS<=2]` | #20945, #20946, #20955, #20956 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #21070, #21123, #21137, #21326 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21115 `Ca <- (Al<=1.3, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #21433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #21263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #21280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21290 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=2]` | #21309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21307 `Ca <- (Ba<=0, ID<=15, K<=0.9, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #21304, #21305 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21431 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #21334 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21363 `Ca <- (Al<=0.1, Mg<=1, Si<=1.3, Type<=0) [RHS<=2]` | #21362, #21364, #21548 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21517 `Ca <- (Al<=0.8, ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21567 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #23192, #23252, #23559 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23207, #23222, #23560 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #23197, #23221, #23244, #23551, #23758 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23182 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21573, #21839 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #21840, #22130 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21584, #21708, #21841, #22131, #22242 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21576 `Ca <- (Al<=0.2, ID<=3, Mg<=1.5, Na<=0.4, Si<=0.9) [RHS<=1]` | #21703, #22067, #23487 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22096 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21577, #21596, #21631, #21670, #21743, #21756, #21916, #22267, #23081, #23706 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21578 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=1]` | #21716, #22064 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23122 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #21579, #22065, #23048 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21580 `Ca <- (Al<=0.5, ID<=13, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21581, #22066 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21582 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #21843 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21618 `Ca <- (Al<=0.6, ID<=11, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=1]` | #21583, #21844, #22093, #22986, #23030 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21585 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21721, #21750, #21848, #22188, #22223, #23066, #23598 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21586 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #23494 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21587 `Ca <- (Al<=0.2, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #21629, #21853, #22255 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21588 `Ca <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #21654, #21842, #22132, #23374 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21590 `Ca <- (Al<=0.4, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #21591, #21616, #22070, #22991, #23059 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21592 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #21593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21595 `Ca <- (Al<=0.5, ID<=9, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=1]` | #22075, #22980, #23063 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22996 `Ca <- (ID<=8, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.8) [RHS<=1]` | #21604, #22073, #22184 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21608 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #21620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22104 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #21611, #22987, #23065, #23178, #23281, #23462 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22105 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #21612, #23045, #23488 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21615 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #21613, #22190 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21614 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #23049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21617 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #21851 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21619 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #21624, #21625, #23091 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21621 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #23055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21622 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #22990, #23092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23125 `Ca <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.1) [RHS<=1]` | #21623 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21626 `Ca <- (Al<=0.5, ID<=8, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #22974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23077 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21628, #21749 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23701 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.2) [RHS<=1]` | #21630, #21907, #21929, #23147, #23703 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21632, #21908, #21910, #21919, #21932, #21940, #21964, #22044, #22286, #22291, #22344, #22352, #23035, #23037, #23424, #23490, #23511 | condizione ridondante × 17 |
| RHS=Ca, soglia 1 | #23361 `Ca <- (ID<=15, K<=0.1, Si<=0, Type<=0) [RHS<=1]` | #21633, #21924, #23699 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21634, #21642, #21931, #21955, #21962, #22137, #22345, #22371, #22816, #23512 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #23700 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #21635, #21905, #21911, #21927 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21637 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21906, #22343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23711 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #21639, #21904, #21944, #21946, #23123, #23722 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21643 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #21863, #22332, #22932, #22963, #22965, #23169, #23267, #23623, #23799 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23378 `Ca <- (K<=0, Si<=0, Type<=0) [RHS<=1]` | #21645, #21859, #21860, #23145, #23305, #23481, #23570 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21647 `Ca <- (Ba<=0, ID<=7, Mg<=0, Si<=0.2) [RHS<=1]` | #23056, #23612, #23617, #23622 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23477 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #21650, #21951, #21956, #22017, #22268, #22288, #22289, #22306, #22342, #22477, #22522, #22553, #22578, #22746, #22775, #23112, #23579, #23681, #23682, #23683, #23712, #23727, #23797, #23807, #23808 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #23691 `Ca <- (Ba<=0, ID<=15, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #21652, #21683, #23371, #23376 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21653 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21657 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #21655, #21656, #21665 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21658 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21764, #21768 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21660 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #21675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21662 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0.3, Si<=1.5) [RHS<=1]` | #21661, #23367 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21663 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #21664, #21685, #21715, #21766 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21667 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=1]` | #22350, #22353, #22354, #22355, #22357, #22358, #23366, #23368, #23370, #23496, #23497, #23498, #23499, #23501, #23508 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #21680 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21668, #21748, #21762, #21765, #23084 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21672 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=1.3, Si<=0.8) [RHS<=1]` | #21673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23283 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #21678, #21745, #23360, #23696 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22106 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21679, #21794, #21796, #23064, #23089, #23134, #23285, #23382, #23581, #23694, #23803 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21761, #21763, #21770 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21684 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #22326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21686 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1]` | #21712, #23375 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23723 `Ca <- (Al<=0.7, ID<=1, K<=0.4, Si<=0.9) [RHS<=1]` | #21689, #21965, #21966, #21968, #22110, #22112, #22284, #22341, #22366, #22367, #22368, #23187, #23693, #23730, #23876, #23879, #23880, #23881 | condizione ridondante × 16; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22744 `Ca <- (K<=0, Mg<=1.5, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #21690, #22139, #22140, #22244, #22266, #23418, #23423, #23425 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #21706, #23273, #23286, #23356, #23428, #23443, #23447, #23463, #23465, #23688 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #21693 `Ca <- (ID<=4, K<=1.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #23097, #23429 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21694 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=1, Type<=0) [RHS<=1]` | #22995, #23431 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21695 `Ca <- (ID<=15, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #21815, #21822, #21830, #22225, #22957, #23162, #23163 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #23183 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23168 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #21697, #22117, #22138, #22249, #22265, #22287, #22967, #22979, #23426, #23439 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #23175 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #21698, #21699, #23025, #23171, #23176, #23177 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21700 `Ca <- (ID<=5, K<=1.3, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #22296, #23018 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #21701, #23435 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22107 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #23141, #23181, #23489 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21704 `Ca <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #21705, #21809, #22134, #22135, #22136 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22724 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=1.4, Si<=0.2) [RHS<=1]` | #21707, #22961, #22962, #22966, #23148, #23149, #23798 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23057 `Ca <- (Ba<=1, ID<=13, Mg<=0.7, Na<=0.2, Si<=0.2) [RHS<=1]` | #21709, #22186 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21717 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #21719, #21723 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21728 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.1) [RHS<=1]` | #21722, #21729, #23157, #23304, #23646, #23647, #23677 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21724, #21725, #21726, #21730, #21781, #23653 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #23516 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21731, #21739, #22063, #23615, #23672 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23278 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1]` | #21736, #23279 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23082 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=1]` | #21737, #21738, #21759, #21777, #22089 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22091 `Ca <- (Ba<=0, ID<=15, Mg<=1, Na<=0.8, Si<=0.4, Type<=0) [RHS<=1]` | #21740, #22069, #23642, #23675, #23676 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21746 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #21741, #21747, #21760 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21771 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #21742, #22086 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23068 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=0.1, Si<=0.8) [RHS<=1]` | #21744, #22072, #22074, #23042, #23075 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21752 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #23599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23078 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #21753 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21754 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23080 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #21755, #21778 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23613 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #21772, #21774, #22087, #23608, #23669 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21773 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #21779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22078 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21775, #22080, #22081, #23685, #23687 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22084 `Ca <- (Ba<=0, ID<=5, Mg<=0.9, Na<=1.5, Si<=1.1, Type<=0) [RHS<=1]` | #21776, #22088 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23602 `Ca <- (Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #21780, #23606, #23655 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22040 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #21785 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21790 `Ca <- (Al<=0.2, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1]` | #23038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23384 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #21791, #23093, #23280, #23458 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21795 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #22100, #23173, #23577 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21798 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21953, #23140, #23185 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22970 `Ca <- (ID<=3, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=1]` | #21800 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23437 `Ca <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.4, Na<=1) [RHS<=1]` | #21801 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22114 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #21802, #22293, #22972 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22994 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.1, Si<=0.6) [RHS<=1]` | #21803, #22077, #22151 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21805 `Ca <- (ID<=5, K<=1.1, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21825, #21829, #22232, #22958, #23164 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21806 `Ca <- (ID<=6, K<=1.1, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21807, #21808, #21816, #22216, #23152 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22220 `Ca <- (Al<=1.5, ID<=10, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #21810, #22209, #22214, #22360, #23873 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #21813 `Ca <- (ID<=15, K<=0.4, Mg<=1, Na<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #21811, #21812, #21818, #21823, #23650 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21814 `Ca <- (ID<=15, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23454 `Ca <- (K<=0.1, Mg<=1.4, Na<=0, Type<=0) [RHS<=1]` | #21817, #22759, #22762, #23588, #23603 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21819, #22178, #22191, #22196, #22222, #22976, #22992, #22997, #23004 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22219 `Ca <- (Al<=0.9, ID<=8, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21821, #22165, #22169, #22199, #22217 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #23020 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #21824, #23007 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22763 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #21826, #22875 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23011 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1.4, Si<=1.5) [RHS<=1]` | #21827, #22205, #22235, #23024 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21828 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23420 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21831, #21834, #22215, #22238, #23161 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21832 `Ca <- (ID<=15, K<=1.2, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21835 `Ca <- (ID<=15, K<=1.3, Mg<=1, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #22174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22068 `Ca <- (Ba<=1, ID<=15, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #21845, #22955 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23131 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #21846 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22981 `Ca <- (ID<=15, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.1) [RHS<=1]` | #21847, #23111, #23114 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21849 `Ca <- (Al<=0.8, ID<=8, Mg<=1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #21850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21857 `Ca <- (ID<=8, K<=1.3, Mg<=0, Si<=0.1) [RHS<=1]` | #22260 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21862 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #22319, #22988, #22989, #23621, #23624 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21864 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #22323, #22971 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23261 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #21866, #21877, #21878, #21880, #21883, #21886, #21895, #21897, #21902, #22605, #22635, #22708, #22714, #23199, #23209, #23212, #23321, #23322, #23339, #23536, #23631, #23743, #23754 | condizione ridondante × 23 |
| RHS=Ca, soglia 1 | #21869 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #22470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23133 `Ca <- (Al<=0.2, ID<=15, Na<=0.2, Si<=0) [RHS<=1]` | #21870, #21875, #21887, #21893, #21898, #21952, #22016, #22393, #22502, #22527, #22569, #22586, #22781, #23094, #23317, #23388, #23479, #23578, #23776, #23814 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21871 `Ca <- (Al<=1, Ba<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=1]` | #22592, #23340 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21872 `Ca <- (Al<=1.5, Ba<=0, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #23236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21873 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #22380, #22389, #22425, #22601, #22602, #22722 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #23312 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22942 `Ca <- (Al<=0, K<=0.1, Mg<=1.3, Si<=0.5) [RHS<=1]` | #21881, #21894, #21900, #22441, #22442, #22443, #22444, #22458, #22459, #22780, #22822, #22823, #22824, #22833, #22944, #22945, #23256, #23343, #23396 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21882 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=1.4) [RHS<=1]` | #23344 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22609, #22610 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21885 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.5) [RHS<=1]` | #23737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21889, #22467, #22473 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21890 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22005, #22462 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22427 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #21891, #22421, #22789 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22423 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #21892, #22618, #22791 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #21899, #22009, #22466, #22474, #22481, #22512, #22706, #22840, #22851, #22888, #22890, #22891, #23862 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #21901 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=1, Si<=0.3) [RHS<=1]` | #22710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23728 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #21915, #21918, #21920, #21921, #21922, #21959, #21960, #22128, #22143, #23036 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #23572 `Ca <- (ID<=2, K<=0, Na<=1.4, Si<=1.5) [RHS<=1]` | #21923, #21958, #23702, #23708, #23709, #23729 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23714 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #21930, #21961, #21963 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23719 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #21938, #21954 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23575 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #21941, #22773, #22999 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23126 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.9) [RHS<=1]` | #21945, #23379, #23697 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23120 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #21957 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23731 `Ca <- (Al<=0.7, ID<=1, K<=1.3, Si<=0.4) [RHS<=1]` | #21967, #23385 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22596 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=1.5, Na<=0.8, Si<=0.3) [RHS<=1]` | #21969, #22600 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23314 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.5, Si<=0.6, Type<=1) [RHS<=1]` | #21970, #21972, #22004 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23315 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=1]` | #21971 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23223 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.4, Si<=0.6) [RHS<=1]` | #21973, #23191, #23539 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974, #23553 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23248 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.4, Si<=0.7) [RHS<=1]` | #21975, #22645, #22701 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22700 `Ca <- (Al<=1.5, Ba<=0, K<=0, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=1]` | #21976 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22697 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #22628, #22642, #22678, #22713 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22643 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21978, #22002, #22691 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22650 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21979, #22625, #22661 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22651 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #21980, #23328 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22704 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #21983 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21996 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.5, Na<=0.7, Si<=1, Type<=1) [RHS<=1]` | #21984, #21994, #21995 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23747 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #21985, #21986, #22657, #22664, #22668, #22689, #23761 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23626 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=1.5, Type<=1) [RHS<=1]` | #21987, #21997, #22001, #23628 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22660 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.6) [RHS<=1]` | #21988, #21989, #22680 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22682 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.5) [RHS<=1]` | #21990, #22659, #22676 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23752 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #21998, #23523 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23210 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=1.1) [RHS<=1]` | #21999, #22000, #22623, #22630, #22631, #22719, #23208, #23330, #23331, #23332 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22617 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.1, Si<=0.2) [RHS<=1]` | #22003 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22006, #22428, #22540, #22779, #22886, #22904, #23198, #23541, #23819 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #23206 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.8) [RHS<=1]` | #22007, #22008, #22688, #22718, #22720, #23200, #23327, #23337, #23549 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22010 `Ca <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #22580, #22859 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22012 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22550, #22581 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #23408, #23534, #23554, #23555 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22020 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22579, #22765 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22023 `Ca <- (Ba<=1, K<=0, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22025 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #22030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22042 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #22043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #22048, #22382, #22391, #22450, #22487, #22489, #22505, #22506, #22536, #22894, #23825, #23858, #23871 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #23288 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #22052, #22257, #22599, #22633 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22053 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #23590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22925 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #22060 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22062 `Ca <- (Ba<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.4, Type<=0) [RHS<=1]` | #22959 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #23686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23692 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #22082, #22083, #23372, #23373 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22108 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #22098, #23051, #23445, #23446 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22103 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #23095, #23186, #23442, #23456, #23457 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22113 `Ca <- (ID<=2, K<=0.4, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #22369, #22370, #23882 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22115 `Ca <- (ID<=5, K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #22294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22116 `Ca <- (ID<=5, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22119 `Ca <- (ID<=15, K<=0.5, Mg<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #22118, #22121, #22122 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22359, #22361, #22362, #22363, #23874, #23877, #23878 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22124 `Ca <- (ID<=7, K<=1.3, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #23015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23003 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #22125, #22978, #23001 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22329 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.4, Si<=0.2) [RHS<=1]` | #22126, #22152, #22248, #22310, #22365, #23649 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22133 `Ca <- (Al<=0.5, ID<=15, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22277 `Ca <- (Al<=0.4, ID<=11, K<=1.3, Mg<=1, Si<=0.1) [RHS<=1]` | #22142, #22278, #22279 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23415 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #22146, #22226, #22233 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22147 `Ca <- (Al<=0.2, ID<=11, K<=0.1, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #22150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22148, #22229, #22251, #22252, #22253 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22153 `Ca <- (Al<=0.2, ID<=7, K<=1.3, Mg<=0.9, Na<=0.8, Si<=1.5) [RHS<=1]` | #22250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #22154, #22155, #22157, #22158 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22160 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #23495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22161 `Ca <- (Al<=0.5, ID<=12, K<=1.3, Mg<=0, Na<=0.2, Si<=0.9) [RHS<=1]` | #22164, #23156 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23421 `Ca <- (Al<=0.5, ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22162, #22163, #22180, #22237, #22239 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22166 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #22170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22224 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22168, #23155 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23021 `Ca <- (ID<=7, K<=0.4, Mg<=0, Na<=1.5, Si<=0.5) [RHS<=1]` | #22171, #22982, #22984, #23022 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23166 `Ca <- (ID<=7, K<=0, Mg<=0, Na<=1.5) [RHS<=1]` | #22173, #23440 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22175 `Ca <- (Al<=0.3, ID<=15, K<=1.3, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #23493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22176 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1, Na<=0.4, Si<=0.5) [RHS<=1]` | #22177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22760 `Ca <- (K<=0.3, Mg<=0, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #22181 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23000 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #22182, #23012 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23008 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #22183, #22200 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22311 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #22185, #22218, #22245, #23158 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22985 `Ca <- (ID<=10, K<=1.3, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #22187 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23050 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #22194, #23060, #23061 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23005 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #22195 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23029 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #22197 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23013 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.4) [RHS<=1]` | #22198, #22207, #22211, #23006 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22317 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=0.7, Si<=0.3) [RHS<=1]` | #22208, #22331 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22312 `Ca <- (Al<=0.7, ID<=4, K<=1.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #22210, #23014 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22230 `Ca <- (Al<=0.3, ID<=8, K<=1.3, Mg<=1, Na<=1.5, Si<=0.4) [RHS<=1]` | #22212, #23154 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22274 `Ca <- (Al<=0.5, ID<=15, K<=1.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22213 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22977 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #22221 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22228 `Ca <- (Al<=0.3, ID<=7, K<=1.3, Mg<=1, Na<=1.5, Si<=0.5) [RHS<=1]` | #22231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22234 `Ca <- (Al<=0.5, ID<=15, K<=0.3, Mg<=0, Na<=0.3, Si<=1.5) [RHS<=1]` | #22241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23017 `Ca <- (ID<=8, K<=0, Mg<=1.5, Na<=1.3, Si<=0.1) [RHS<=1]` | #22240 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22309 `Ca <- (Al<=0.3, ID<=15, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22246 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22328 `Ca <- (Al<=0.5, ID<=8, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22247 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22276 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=1]` | #22254 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22330 `Ca <- (Al<=0.2, ID<=4, K<=1.3, Mg<=1.5, Si<=0.4) [RHS<=1]` | #22256, #23441 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22259 `Ca <- (Al<=1.5, ID<=10, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #22264, #22307, #23503 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22261 `Ca <- (Al<=0.5, ID<=15, K<=0, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22272 `Ca <- (Al<=0.1, ID<=10, K<=0.5, Mg<=0.9, Si<=1.3) [RHS<=1]` | #22269, #22270, #22271, #22281, #22333, #22336, #22337, #22349 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22273 `Ca <- (Al<=0.2, ID<=13, K<=1.3, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22348 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22280 `Ca <- (Al<=0.4, ID<=15, K<=0.4, Mg<=1, Si<=0.1) [RHS<=1]` | #22322, #23002 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22298 `Ca <- (Al<=0.1, ID<=10, K<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22300, #22302 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22299 `Ca <- (Al<=0.1, ID<=7, K<=1.3, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #22303 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23721 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.2) [RHS<=1]` | #22308 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23028 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #22316, #23616 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22321 `Ca <- (Al<=0.7, ID<=6, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #23032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22324 `Ca <- (Al<=0.5, ID<=2, K<=1.3, Mg<=0.2, Si<=0.4) [RHS<=1]` | #22325, #23023 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23460 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #22346, #22347, #23464, #23591, #23592, #23610, #23660 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22351 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Mg<=1.3, Si<=0.8, Type<=0) [RHS<=1]` | #23502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22364 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #23678 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22461 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #22373, #22493 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22538 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=1.5, Si<=0.1) [RHS<=1]` | #22374, #22906 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22375 `Ca <- (Al<=0.2, K<=1.3, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #22454, #23816 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22378 `Ca <- (Al<=1.3, K<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22381 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Na<=0.8, Si<=0.2) [RHS<=1]` | #22398, #22638, #23812 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22384 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #22593 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22915 `Ca <- (K<=0.4, Mg<=1, Si<=0, Type<=0) [RHS<=1]` | #22392, #22394, #22396, #22397, #22402, #22410, #22430, #22432, #22440, #22465, #22513, #22519, #22521, #22523, #22525, #22529, #22539, #22560, #22568, #22570, #22604, #22747, #22749, #22782, #22950, #23201, #23342, #23637, #23732, #23810, #23849, #23866 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23789 `Ca <- (Al<=0.6, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=1]` | #22403 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832, #23522 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22559 `Ca <- (Al<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1, Type<=3) [RHS<=1]` | #22408, #22558 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22439 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #22409, #22437, #22438, #22456, #22850, #22889, #23861 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #22611 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #22414 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22415 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #22575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22419 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #22418, #22480, #22717, #22790 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22503 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.1, Na<=1.5, Si<=0.1) [RHS<=1]` | #22420, #22532, #23860 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22509 `Ca <- (Al<=0.4, K<=0.1, Mg<=1, Na<=1.5, Si<=0.1) [RHS<=1]` | #22424, #22486, #22510, #22535, #22699, #23857, #23869, #23870 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22429 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #22514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22447 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #22434, #22702, #22827 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22446 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22435, #22445, #22449, #22492, #22825, #22826, #22829 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22828 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22452, #22517, #22880, #23547 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22526 `Ca <- (Al<=0.1, K<=0.8, Mg<=0.7, Na<=1.5, Si<=0.2) [RHS<=1]` | #22455, #22723, #22907 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22463 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #22515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22464, #23234 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22475 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22469, #23235 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22934 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #22471, #22485 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23546 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22476 `Ca <- (Al<=0.7, K<=1.3, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #23196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22478 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22484, #23238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22482 `Ca <- (Al<=0.6, K<=1.3, Mg<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #22511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22936 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #22488, #22507, #23811 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22491 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22530, #22658, #23226 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22498 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22501 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #23564, #23565 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23254 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #22516, #22537, #23243, #23251, #23563 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22948 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #22531, #22533, #22534 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23794 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22543, #22565, #22567, #22589, #23227, #23543 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22546 `Ca <- (Al<=0.1, Mg<=1.4, Na<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #23851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22547 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #23389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22914 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #22561, #22572, #22585, #22588, #22745, #22748, #22750, #22947, #22951, #23247, #23266, #23402, #23413, #23635, #23636, #23784, #23785, #23833, #23838, #23850, #23859 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #22921 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #22562, #22564, #23787, #23795 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #22566, #22587, #23190 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22935 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #22571, #22731, #23202, #23264, #23348, #23403, #23568, #23777, #23778, #23792 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22574 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22576 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #22898, #23818 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22577 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23771 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22591, #23193 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22594 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.3) [RHS<=1]` | #23313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22595 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Na<=1.5, Si<=0.6) [RHS<=1]` | #22603, #22693, #22703, #22716 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22597 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=1]` | #23329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22598 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=1]` | #22655, #22721, #23347, #23349 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23738 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1]` | #22607, #22634, #22654, #23324, #23325, #23326, #23333 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23760 `Ca <- (Al<=0.1, Ba<=1, K<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #22608, #22629, #22639, #23633, #23759 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22733 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #22612 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22666 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.5, Si<=0.3) [RHS<=1]` | #22613, #23335 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22614 `Ca <- (Al<=0.6, Ba<=1, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #22649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22616 `Ca <- (Al<=1.3, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22648, #22698 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22619 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #22646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22620 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #22663, #22670, #22677, #22705 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22656 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8) [RHS<=1]` | #22621, #22681 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22622 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.3, Si<=1.3) [RHS<=1]` | #22641, #22653, #22673 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23230 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3, Si<=0.4) [RHS<=1]` | #22624 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22626 `Ca <- (Al<=0.2, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=1]` | #22636, #23318, #23320, #23537 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23233 `Ca <- (Al<=0.4, Ba<=0, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22637 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22647, #23245 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23750 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22652, #22675, #22685 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23231 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22665 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22669, #22674 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23749 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22671, #22672, #22684 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22679 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=1]` | #22686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23144 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #22683, #23237 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23736 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22687 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23733 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.3, Na<=0.1) [RHS<=1]` | #22696 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23392 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #22709, #23334 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22712 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #22715, #23345, #23346 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22727, #22730, #22743, #22770, #22795, #22897, #22903, #23452, #23453, #23467 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22729 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #22728, #22785, #22882, #22895 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #22732, #22737, #22841, #22846, #23471 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22734 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22788, #22834, #22864, #23520 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22738 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22741, #22896 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22754 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #22739, #22764, #22881 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878, #23470 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22771 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.3, Si<=1.2, Type<=0) [RHS<=1]` | #22742, #22766, #22772, #22873, #22877, #22899, #22900, #22901, #22902 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23834 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #22752, #22819, #22821, #22852, #22856, #22857, #23848 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22858, #22884, #22911, #23863, #23865 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22755 `Ca <- (K<=1.3, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22870 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22768 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #22792, #22871, #22872, #22876, #22879 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22778 `Ca <- (Al<=0.8, Ba<=0, Fe<=0, ID<=1, Si<=0.4) [RHS<=1]` | #23268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22784 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #23545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22786 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22820 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #22787, #22847 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22892 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22793, #22794, #22845, #22866 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23845 `Ca <- (Al<=0.1, K<=0.4, Mg<=1.1, Si<=0.9, Type<=0) [RHS<=1]` | #22796, #22799, #22800, #22807, #22808, #23846 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23475 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #22797, #22806, #22918, #23474, #23528 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23473 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22801, #22802, #22804, #22805, #22917, #23524, #23525, #23527, #23567 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23832 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1]` | #22809 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22813 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=0.4, Si<=0.9, Type<=0) [RHS<=1]` | #22814, #22815, #23532 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23469 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #22817, #22818, #23872 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22885 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.1, Na<=1.5, Si<=0.7, Type<=0) [RHS<=1]` | #22830, #22831 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837, #23538, #23566 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22836 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23521, #23531 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23837 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.8, Si<=1.3, Type<=0) [RHS<=1]` | #22838, #23826, #23835 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22842 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23517 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22843, #23552 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23813 `Ca <- (Al<=0.7, K<=0, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=1]` | #22853, #22854 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23472 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #22861 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22863 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #23557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22887 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #23562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22910 `Ca <- (K<=0.1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #23829 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22913 `Ca <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #23132, #23316, #23480, #23638, #23796 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22949 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1]` | #23293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22956 `Ca <- (Ba<=1, ID<=15, K<=1.3, Mg<=0, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #23160, #23644 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22969 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=1]` | #23031 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23432 `Ca <- (Al<=0.3, ID<=2, K<=0.5, Mg<=0.3, Na<=1.5) [RHS<=1]` | #22983, #23434 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23364 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #23026, #23574, #23713 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23027 `Ca <- (ID<=6, K<=1.3, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #23088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23052 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #23083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #23053, #23679, #23684, #23690 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23085 `Ca <- (Ba<=0, ID<=7, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #23609 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23101 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #23630, #23744 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23106 `Ca <- (Al<=0.1, K<=0.1, Si<=0, Type<=0) [RHS<=1]` | #23414 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23129 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #23582, #23585, #23800 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23165 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #23569 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23484 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #23172, #23188 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23184 `Ca <- (ID<=5, K<=0, Mg<=0.4, Na<=1.4) [RHS<=1]` | #23438 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #23211, #23216, #23217, #23218, #23232, #23246, #23412, #23548 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #23215 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #23533 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23764 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #23225, #23770 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #23229, #23544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23271 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1]` | #23433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23282 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #23284, #23359 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23319 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #23540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23720 `Ca <- (Al<=0.7, ID<=2, K<=0.1, Si<=0.4) [RHS<=1]` | #23365, #23576 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23395 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #23820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23407 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.1, Si<=0.7, Type<=0) [RHS<=1]` | #23397, #23411, #23823, #23856 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23755 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #23400, #23632 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23401 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23406 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #23404, #23405, #23530, #23542, #23840, #23841, #23844, #23855 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23409 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23410 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #23852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23491 `Ca <- (Al<=0.5, Ba<=1, ID<=15, K<=0, Mg<=1.5, Si<=0.4) [RHS<=1]` | #23510, #23514, #23586, #23640, #23641 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23492 `Ca <- (Al<=0.5, Ba<=0, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #23500, #23513, #23671, #23674 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23505 `Ca <- (Al<=0.5, Ba<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #23506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23518 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #23519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23535 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #23550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23611 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23607, #23670 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23614 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #23656, #23657, #23659, #23666 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23625 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #23627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23742 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=1) [RHS<=1]` | #23629 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23648 `Ca <- (Al<=1.5, Ba<=0, ID<=15, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #23654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23651 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=1]` | #23652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23662 `Ca <- (Al<=0.9, Ba<=0, ID<=11, K<=0.2, Mg<=1, Na<=0.8, Si<=0.6) [RHS<=1]` | #23661, #23664, #23665 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23773 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #23809 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23802 `Ca <- (Ba<=0, ID<=15, Na<=0.1, Si<=0) [RHS<=1]` | #23839, #23864 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23842 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #23843, #23867 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23854 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #23868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24104 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #23890, #23942, #24028 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #23896 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #23951, #23959, #24222 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #23925 `Ca <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24006, #24169, #24260 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23929 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #23958, #24464, #24471 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24111 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #23930, #23952, #24321, #24428 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #23933 `Ca <- (Al<=0.1, ID<=3, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=0]` | #24268, #24500 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #23940 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #24361, #24443, #24473 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24489 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #23953, #24329 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24177 `Ca <- (Al<=0.4, ID<=11, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #23969 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24179 `Ca <- (Al<=0.2, ID<=14, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #23970, #24198 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23971 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #23972, #24012, #24013, #24016, #24018, #24019, #24020, #24025, #24026, #24035, #24056, #24057, #24058, #24059, #24060, #24061, #24062, #24063, #24071, #24077, #24079, #24080, #24082, #24094, #24096, #24097, #24101, #24123, #24137, #24138, #24143, #24205, #24206, #24207, #24213, #24215, #24218, #24269, #24275, #24276, #24277, #24278, #24279, #24280, #24324, #24326, #24327, #24330, #24337, #24355, #24360, #24375, #24385, #24387, #24402, #24411, #24445, #24446, #24450 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 0 | #23973 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #24027, #24039, #24098 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24067 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #24004, #24075, #24178 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24029 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #24136, #24151, #24204, #24403, #24410, #24433, #24437 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24037 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #24343 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24281 `Ca <- (ID<=1, K<=1.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #24069, #24282, #24478, #24482 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24083 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #24400, #24492 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24407 `Ca <- (ID<=15, K<=0, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #24119, #24197, #24440 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24224 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #24124, #24128, #24130, #24160, #24171, #24289, #24317 | condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #24209 `Ca <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #24127, #24173, #24174, #24200, #24297, #24496 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24217 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.7) [RHS<=0]` | #24133 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24134 `Ca <- (Al<=0.6, ID<=3, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #24175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24212 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #24135, #24142, #24214, #24226 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 0 | #24140 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0]` | #24147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24221 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #24141 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24417 `Ca <- (ID<=10, K<=0.4, Mg<=0.2, Na<=0.1, Si<=0) [RHS<=0]` | #24144, #24188, #24302, #24303, #24331 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #24404 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #24149, #24150, #24431 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #24157 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #24158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24161 `Ca <- (Al<=0.1, ID<=15, K<=0, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #24183, #24350, #24359 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #24423 `Ca <- (ID<=10, K<=0, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #24189, #24287, #24316 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24447 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #24225, #24235, #24452 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24228 `Ca <- (Al<=0.2, ID<=2, K<=0.5, Mg<=0.1, Si<=0.2) [RHS<=0]` | #24412, #24415 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24285 `Ca <- (ID<=6, K<=0, Na<=0.3, Si<=0) [RHS<=0]` | #24406, #24414, #24416, #24418, #24419, #24442, #24460, #24461, #24463 | condizione ridondante × 9 |
| RHS=Ca, soglia 0 | #24322 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #24323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24335 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #24372 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24345 `Ca <- (Ba<=0, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #24347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24352 `Ca <- (Ba<=0, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #24392 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24377 `Ca <- (Al<=0.3, Ba<=0, ID<=14, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24379 `Ca <- (Al<=0.3, Ba<=0, ID<=15, K<=0.4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24432 `Ca <- (ID<=3, K<=0, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=0]` | #24438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24483 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #24486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24504 `Ba <- (Ca<=15) [RHS<=3]` | #24502, #24503, #24505, #24506, #24507, #24508, #24510 | sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24511 `Ba <- (Al<=1.2, ID<=15, Na<=0.6) [RHS<=2]` | #24841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24546, #24564 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24815 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #24514 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24951 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #24515, #24541, #24730 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24598, #24642 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24518, #24722, #24895 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24944 `Ba <- (Al<=0, Si<=0) [RHS<=2]` | #24521 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24870 `Ba <- (Al<=0.1, Ca<=3, K<=0.5) [RHS<=2]` | #24523, #24524, #24525, #24529, #24678, #24690, #24691, #24843, #24848, #24885, #24887, #24897, #24958 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24893 `Ba <- (Al<=0.1, K<=0.6, Na<=1.4) [RHS<=2]` | #24530, #24531, #24533, #24534, #24898 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24603 `Ba <- (K<=1.1, Na<=0.2, Type<=4) [RHS<=2]` | #24532, #24601 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24891 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24540 `Ba <- (Al<=0.1, Na<=1.5, Type<=0) [RHS<=2]` | #24637, #24932 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24542 `Ba <- (Al<=0, Na<=1.5, Type<=1) [RHS<=2]` | #24543, #24636, #24739, #24888, #24930, #24933 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24641, #24905 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24547 `Ba <- (Al<=0, Si<=1.5, Type<=1) [RHS<=2]` | #24857 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24548 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #24856 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24549 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=2]` | #24613, #24692, #24833, #24907 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24836 `Ba <- (K<=1, Mg<=1.3, Na<=1, Si<=1.5) [RHS<=2]` | #24550, #24629, #24631, #24679, #24829, #24834, #24864, #24875, #24876, #24879 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24556 `Ba <- (Ca<=1, K<=0.8, Na<=1, Si<=0.3) [RHS<=2]` | #24551, #24681, #24718 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24552, #24630, #24765, #24830, #24873, #24878, #24880, #24881 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24561, #24605, #24669, #24688, #24693, #24694, #24717, #24825, #24865, #24913 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24554 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #24563, #24946 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24557 `Ba <- (Ca<=1, K<=0.7, Na<=1.2, Si<=0.5) [RHS<=2]` | #24558, #24628, #24827 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24559 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24565 `Ba <- (Al<=0, Mg<=1.5, Si<=0.9) [RHS<=2]` | #24643, #24704 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566, #24582 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24745 `Ba <- (Al<=0.2, K<=0.6, Na<=1.5, Si<=0.9) [RHS<=2]` | #24567, #24579, #24701, #24792 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24568 `Ba <- (Al<=0.5, K<=0.8, Na<=1.5, Si<=0.6, Type<=3) [RHS<=2]` | #24664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24799 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #24569, #24703, #24769 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24710 `Ba <- (Al<=0.6, K<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #24570 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24849 `Ba <- (Al<=0.6, Ca<=3, K<=0.6, Si<=0.5) [RHS<=2]` | #24571 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24572 `Ba <- (Al<=0.5, K<=1, Na<=1, Si<=1.5, Type<=3) [RHS<=2]` | #24581, #24584, #24585, #24791, #24794 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24712 `Ba <- (Al<=0.1, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #24573 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24775 `Ba <- (K<=1.2, Na<=0.6, Si<=1.4, Type<=4) [RHS<=2]` | #24574, #24587, #24595, #24780 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24607, #24702, #24768 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24915 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24577, #24592, #24700, #24715, #24770, #24772 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24708 `Ba <- (Al<=0.6, K<=0.7, Si<=0.6, Type<=4) [RHS<=2]` | #24578, #24590 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24589, #24793, #24795, #24796 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24779 `Ba <- (K<=1.3, Na<=0.3, Si<=1.4, Type<=4) [RHS<=2]` | #24586 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24766 `Ba <- (K<=1.3, Na<=0.9, Si<=1.5, Type<=3) [RHS<=2]` | #24588, #24776 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24591 `Ba <- (Al<=0.6, K<=1.3, Na<=1.5, Si<=0.1, Type<=4) [RHS<=2]` | #24596, #24597 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24855 `Ba <- (Al<=0.6, Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24593, #24666 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24667, #24676 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24760 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #24599, #24673 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24759 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #24600, #24665, #24668, #24709, #24757, #24854 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24602 `Ba <- (K<=1.3, Na<=0.1, Type<=4) [RHS<=2]` | #24774 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24807 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #24606, #24787, #24808, #24817, #24820 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24800 `Ba <- (K<=0.3, Si<=1.5, Type<=4) [RHS<=2]` | #24608, #24675, #24773 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24609, #24771, #24777 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24725 `Ba <- (Ca<=3, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24610, #24644, #24920 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24611 `Ba <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=2]` | #24728, #24786 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24929 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=2]` | #24612, #24616, #24847, #24861, #24903, #24935 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24649, #24671 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24747 `Ba <- (Al<=0.2, K<=0.7, Na<=1.3, Si<=0.2) [RHS<=2]` | #24619, #24743 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24620 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #24650, #24672 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24670, #24755 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24622 `Ba <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.7) [RHS<=2]` | #24662 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24624 `Ba <- (Al<=0.8, Ca<=4, Na<=0, Si<=1.5) [RHS<=2]` | #24845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24627, #24635, #24706, #24731, #24740, #24789, #24790, #24819, #24837, #24868, #24886, #24908, #24910, #24911, #24934 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24632 `Ba <- (Ca<=1, ID<=15, Si<=1.5) [RHS<=2]` | #24713, #24923 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24798 `Ba <- (K<=1.3, Si<=0.2, Type<=1) [RHS<=2]` | #24638 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24639, #24645, #24647, #24801, #24832, #24921 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24902, #24918 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24826 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=2]` | #24646, #24874 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24937 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24651, #24863 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24654 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #24652, #24657, #24783, #24948 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24781 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24656 `Ba <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=2]` | #24945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24867 `Ba <- (Mg<=1.5, Si<=0) [RHS<=2]` | #24658, #24723, #24917 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24938 `Ba <- (Ca<=2, Na<=0, Si<=1.5) [RHS<=2]` | #24659, #24821, #24866, #24941 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24683 `Ba <- (Al<=0.6, Ca<=2, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24661, #24853, #24860 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24846 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.5) [RHS<=2]` | #24674, #24705, #24741, #24746, #24748 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24716 `Ba <- (Ca<=2, K<=0.7, Na<=1.5, Si<=1.5, Type<=4) [RHS<=2]` | #24677, #24714 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24732 `Ba <- (Al<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #24680, #24909 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24928 `Ba <- (Al<=0.2, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #24682, #24904 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24685 `Ba <- (Al<=0.2, K<=0, Type<=2) [RHS<=2]` | #24872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24901 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #24689 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24695, #24877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24696 `Ba <- (Al<=0.7, K<=1.3, Mg<=0.9, Na<=0.6) [RHS<=2]` | #24906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24697 `Ba <- (Al<=1.3, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24698 `Ba <- (Al<=1, K<=0.7, Si<=1.2, Type<=1) [RHS<=2]` | #24711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24707 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #24762, #24859 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24724 `Ba <- (Ca<=0, Si<=1.3) [RHS<=2]` | #24942 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24729, #24738, #24844, #24884, #24926 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24735 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24749, #24750 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24751 `Ba <- (Al<=0.2, K<=1.3, Na<=0.7, Si<=0.7) [RHS<=2]` | #24753, #24754 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24763 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #24842, #24892 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24767 `Ba <- (K<=0.7, Na<=1.4, Si<=1.5, Type<=4) [RHS<=2]` | #24784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24782, #24803 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24852 `Ba <- (Ca<=3, ID<=15, K<=0.1) [RHS<=2]` | #24785, #24818, #24840 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24824 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24811 `Ba <- (Al<=1, ID<=15, Si<=1.2) [RHS<=2]` | #24812, #24943 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24828, #24831, #24862, #24882, #24959 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24900 `Ba <- (Al<=0.4, K<=0.1, Na<=1.5) [RHS<=2]` | #24890 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24919 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=2]` | #24949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24960 `Ba <- (Al<=0.8, ID<=8, Na<=0) [RHS<=1]` | #24961, #25017, #25094, #25611, #25743, #25777, #25920 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25713, #25740, #25802 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #24965, #25151, #25498, #25610, #25924 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25816 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #25084, #25226 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25788 `Ba <- (Ca<=1, Na<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #24967, #25077, #25125, #25636, #25725 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25254 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25468, #25476, #25569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #24971, #25239, #25483, #25881 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24996 `Ba <- (Ca<=2, ID<=15, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24972, #25069, #25118, #25245, #25264, #25423, #25487, #25538, #25617, #25694, #25699 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #24973 `Ba <- (Al<=0.4, ID<=15, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #25135 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25488 `Ba <- (Al<=0.8, ID<=6, Na<=0.4, Si<=1.4) [RHS<=1]` | #24974, #25115, #25248, #25888 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25113 `Ba <- (Al<=0.8, ID<=7, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24975, #25114, #25489 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24978 `Ba <- (Al<=0.7, ID<=15, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #24976, #25716 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977, #25158 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24979, #24980 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #25374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25377 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #24983, #25605, #25915 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24986 `Ba <- (Al<=0.5, Na<=0.6, Si<=0) [RHS<=1]` | #25275, #25288, #25289, #25314, #25322, #25375, #25577, #25606, #25836, #25911, #25913 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24987 `Ba <- (Al<=0, Na<=0, Si<=1) [RHS<=1]` | #25045, #25046, #25201, #25202, #25216, #25217, #25402, #25404, #25416, #25438, #25453, #25751, #25756, #25895 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #24990, #25291, #25493, #25554, #25700, #25776 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25111 `Ba <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24991, #25479, #25887 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25696 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25102 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #24993, #25059, #25233, #25258, #25470, #25543, #25567, #25689, #25692, #25807, #25880 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25741 `Ba <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #24995 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24997, #25023, #25076, #25082, #25085, #25126, #25127, #25285, #25516, #25517, #25600, #25603, #25720, #25726, #25728 | condizione ridondante × 15 |
| RHS=Ba, soglia 1 | #25595 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #24998, #25000, #25001, #25002, #25120, #25184, #25196, #25197, #25198, #25203, #25209, #25210, #25212, #25214, #25218, #25220, #25224, #25317, #25332, #25333, #25338, #25339, #25340, #25341, #25342, #25343, #25345, #25346, #25347, #25350, #25351, #25352, #25353, #25355, #25356, #25360, #25362, #25363, #25364, #25380, #25381, #25382, #25383, #25384, #25385, #25386, #25387, #25388, #25389, #25390, #25391, #25392, #25393, #25394, #25395, #25396, #25397, #25399, #25400, #25403, #25408, #25410, #25411, #25412, #25413, #25414, #25415, #25429, #25430, #25431, #25434, #25436, #25437, #25441, #25449, #25451, #25562, #25637, #25638, #25639, #25640, #25641, #25642, #25643, #25644, #25645, #25646, #25647, #25648, #25649, #25650, #25651, #25652, #25653, #25654, #25656, #25658, #25659, #25660, #25663, #25665, #25666, #25667, #25668, #25669, #25673, #25674, #25766, #25767, #25768, #25773, #25778, #25779, #25783, #25813, #25822, #25844, #25856 | condizione ridondante × 114; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25623 `Ba <- (Ca<=0, Mg<=1.5, Na<=0.6) [RHS<=1]` | #24999, #25033, #25036, #25057, #25318, #25319, #25535, #25732 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25003, #25071, #25421, #25455, #25456, #25457, #25540, #25541, #25557, #25619, #25620, #25681, #25797, #25860, #25861, #25862 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25858 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.5) [RHS<=1]` | #25004, #25369, #25513, #25863, #25884 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005, #25529 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25006, #25545, #25566, #25688, #25885 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25690 `Ba <- (Al<=0.6, ID<=11, K<=1.3, Mg<=1, Na<=0.5) [RHS<=1]` | #25007, #25060, #25565 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25542 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #25008, #25009, #25134, #25422, #25530, #25614, #25616, #25618, #25678, #25693, #25697, #25698 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25420 `Ba <- (Ca<=2, ID<=15, K<=0.5, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25687, #25691, #25695 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25823 `Ba <- (Al<=0.1, Ca<=0, K<=0.2, Type<=3) [RHS<=1]` | #25013, #25195, #25204, #25270, #25271, #25336, #25758 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25206 `Ba <- (Al<=0.2, Ca<=0, Na<=1.3, Si<=0.9) [RHS<=1]` | #25014, #25211, #25337, #25344, #25409, #25440, #25450, #25633, #25634, #25662, #25672 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25015, #25701 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25174 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083, #25820, #25926 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25020, #25817, #25832 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25625, #25724, #25730 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25096 `Ba <- (K<=0.1, Na<=1.4, Type<=0) [RHS<=1]` | #25022, #25024, #25185, #25733, #25774, #25825, #25827 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25026 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #25428 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25027 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25130, #25131, #25132, #25138, #25139, #25140, #25426, #25427, #25685 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25889 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #25028, #25161, #25897 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25444 `Ba <- (Al<=0.7, Ca<=1, Mg<=1.5, Si<=0.4) [RHS<=1]` | #25030, #25315 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25635 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25786, #25940 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25034 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #25178 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25448 `Ba <- (Al<=0.7, Ca<=1, Mg<=0.7, Si<=0.9) [RHS<=1]` | #25035, #25042, #25043, #25320, #25321, #25814 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25929 `Ba <- (Al<=0.7, K<=1.2, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25039, #25041, #25927 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25833 `Ba <- (Al<=0.3, Mg<=1, Si<=1.5, Type<=0) [RHS<=1]` | #25040, #25227, #25461, #25831 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25462 `Ba <- (Al<=1.3, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #25044, #25939 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25621 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #25047, #25173, #25454, #25546, #25729 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25582 `Ba <- (Al<=0.9, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25078, #25081, #25354, #25587, #25589 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25050 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #25527, #25795 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25051 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #25335, #25432, #25523, #25898, #25901 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25052, #25075, #25087, #25093, #25574 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25054 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25086, #25091, #25092, #25524, #25583 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25055 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #25164, #25177 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25324, #25465, #25573, #25752, #25753, #25918, #25938 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25186 `Ba <- (Ca<=0, K<=0, Type<=5) [RHS<=1]` | #25058, #25760, #25782, #25843, #25919 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25256 `Ba <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.4) [RHS<=1]` | #25061, #25063 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25475 `Ba <- (Al<=0.7, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25062, #25260 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25871 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.5) [RHS<=1]` | #25064 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25873 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.5) [RHS<=1]` | #25065, #25066, #25067, #25872, #25876 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25262 `Ba <- (Ca<=2, ID<=11, Na<=0.2, Si<=1.5) [RHS<=1]` | #25068, #25244, #25544 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25070, #25869, #25870 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25937 `Ba <- (Al<=1, K<=0.8, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25072, #25280, #25286, #25287, #25304, #25305, #25306, #25930, #25935, #25936 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073, #25188, #25190, #25584 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25230, #25928 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25088 `Ba <- (Al<=0.6, K<=0.3, Na<=1.2, Si<=0.1, Type<=4) [RHS<=1]` | #25089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25585 `Ba <- (Al<=0.4, K<=0.3, Na<=1.3, Si<=0.1) [RHS<=1]` | #25090, #25169, #25172, #25192, #25326, #25433, #25464, #25904 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25705 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #25098, #25253, #25467, #25500, #25837, #25849, #25921 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25099 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #25234, #25471, #25877 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25100 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #25473, #25878 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25494 `Ba <- (Al<=1.2, Ca<=2, ID<=4, Na<=0.5) [RHS<=1]` | #25101, #25257, #25469, #25496 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25491 `Ba <- (Al<=0.8, ID<=7, Na<=0.4, Si<=1.3) [RHS<=1]` | #25103, #25116, #25250 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25484 `Ba <- (Al<=0.2, ID<=15, Na<=0.3, Si<=1.4) [RHS<=1]` | #25106, #25240, #25613 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25107 `Ba <- (Al<=0.4, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25482 `Ba <- (Al<=0.1, ID<=11, Na<=0.5, Si<=1.4) [RHS<=1]` | #25109, #25110, #25615 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25112 `Ba <- (Al<=0.8, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25886 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25490 `Ba <- (Al<=0.5, ID<=11, Na<=0.2, Si<=1.4) [RHS<=1]` | #25117, #25249 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25848 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #25123, #25405, #25518, #25519, #25520, #25521, #25522, #25526, #25789, #25790, #25791 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #25124 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #25525, #25581, #25661 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25868 `Ba <- (Al<=0.7, ID<=10, K<=1.3, Si<=0.8) [RHS<=1]` | #25128, #25875 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25425 `Ba <- (ID<=9, K<=1.2, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #25129, #25137, #25159 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25261 `Ba <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.2) [RHS<=1]` | #25133, #25152, #25505, #25531, #25686 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25808 `Ba <- (ID<=9, K<=1.2, Na<=0.8, Si<=0.9) [RHS<=1]` | #25136, #25424, #25809 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25142, #25143, #25144, #25274, #25279, #25282, #25284, #25290, #25302, #25309, #25466, #25604, #25609, #25931, #25932, #25933, #25941, #25943 | condizione ridondante × 18 |
| RHS=Ba, soglia 1 | #25150 `Ba <- (Al<=0.1, ID<=4, Na<=1.5, Type<=0) [RHS<=1]` | #25497, #25612 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25296 `Ba <- (Ca<=0, ID<=15, Si<=0.5) [RHS<=1]` | #25153, #25237, #25238, #25265, #25266, #25267, #25297, #25507, #25508, #25509, #25798, #25841, #25866, #25925 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25154 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25501 `Ba <- (Al<=0.7, Ca<=1, ID<=13, Si<=0.4) [RHS<=1]` | #25155, #25246, #25268 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25156 `Ba <- (Ca<=1, ID<=11, K<=0.4, Si<=0.5) [RHS<=1]` | #25514, #25801 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25157 `Ba <- (Al<=0.6, ID<=15, K<=1.3, Mg<=1, Si<=1.5, Type<=0) [RHS<=1]` | #25715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25160 `Ba <- (Al<=0.6, K<=1.3, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25163 `Ba <- (Al<=1.3, K<=0, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #25165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25176 `Ba <- (Al<=1.3, K<=1.1, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #25166, #25181, #25183, #25810 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25167 `Ba <- (Al<=0.7, K<=1.3, Mg<=0.7, Na<=1.2, Si<=0.1) [RHS<=1]` | #25902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25903 `Ba <- (Al<=0.5, Ca<=3, Mg<=1.5, Na<=1.3, Si<=0.1) [RHS<=1]` | #25168, #25180, #25418 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25175 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #25308 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25452, #25826 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25417, #25586 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25191 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25193 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #25357, #25365, #25419, #25675 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25194 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.5) [RHS<=1]` | #25762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25893 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #25199, #25200, #25208, #25213, #25334, #25406, #25439, #25785, #25894 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25205 `Ba <- (Al<=0.3, Ca<=0, Na<=1.3, Si<=0.5) [RHS<=1]` | #25348, #25349, #25769 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25593 `Ba <- (Al<=0.1, Ca<=0, Na<=1.3) [RHS<=1]` | #25207, #25407, #25435, #25561, #25664, #25723, #25759, #25764, #25846 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25215 `Ba <- (Al<=0.6, Ca<=0, Na<=1, Si<=0.2) [RHS<=1]` | #25398, #25401, #25655, #25657, #25670, #25671, #25757, #25794 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25594 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #25219, #25221, #25223, #25359, #25361, #25563, #25564, #25731, #25765, #25770, #25771, #25780, #25892 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25597 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #25222, #25772 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25229, #25231 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25313 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25232, #25818 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25259 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.5) [RHS<=1]` | #25235, #25371, #25373, #25570, #25629 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25515 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #25236, #25251, #25506, #25839 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25241 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=1.5) [RHS<=1]` | #25679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25242 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Na<=0.5, Si<=1.5) [RHS<=1]` | #25680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25485 `Ba <- (Al<=0.2, ID<=15, Na<=0.5, Si<=0.5) [RHS<=1]` | #25243 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25247, #25370, #25372 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25504 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.5) [RHS<=1]` | #25252 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25474, #25480, #25568, #25838, #25851 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25263 `Ba <- (Ca<=2, ID<=13, Na<=0.5, Si<=0.3) [RHS<=1]` | #25532 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25828 `Ba <- (Al<=0.8, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25272, #25281, #25311 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25599, #25942 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25325 `Ba <- (Al<=1.1, K<=0.4, Mg<=0.2, Si<=0) [RHS<=1]` | #25276, #25316, #25736, #25737, #25912 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25278 `Ba <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25303, #25934 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25803 `Ba <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25294 `Ba <- (ID<=15, K<=1.2, Na<=0.8, Si<=0.9, Type<=0) [RHS<=1]` | #25739, #25855, #25883 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25558 `Ba <- (ID<=15, K<=1.3, Si<=0.1) [RHS<=1]` | #25295, #25704 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25298 `Ba <- (Al<=0, Mg<=1.5, Type<=0) [RHS<=1]` | #25819 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25300 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25328 `Ba <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.5) [RHS<=1]` | #25445, #25572, #25834, #25906 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25330 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25376 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #25331, #25576, #25607 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25792 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #25358, #25793 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25528 `Ba <- (Al<=0.6, ID<=15, K<=0, Type<=0) [RHS<=1]` | #25366 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25458, #25854, #25857 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25368 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25378 `Ba <- (K<=0, Na<=1.5, Si<=0) [RHS<=1]` | #25552, #25684, #25917 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25379 `Ba <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #25608, #25738 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25446, #25631, #25763, #25821, #25845 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25799 `Ba <- (Ca<=4, ID<=8, K<=0) [RHS<=1]` | #25459, #25867 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25460 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #25865 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25553 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #25463, #25588 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472, #25502 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25486, #25853 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25775 `Ba <- (Al<=0.7, ID<=9, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1]` | #25492, #25879 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25499 `Ba <- (Al<=0.1, Ca<=0, ID<=15, Na<=1.5) [RHS<=1]` | #25859 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25503, #25852 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25510, #25874 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25537, #25539, #25556, #25922, #25923 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25547 `Ba <- (Al<=0, Mg<=1.5, Na<=0) [RHS<=1]` | #25592, #25755, #25784, #25896 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #25555, #25806 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25805 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25622 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #25812 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25627 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #25702 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25683 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #25914 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25796 `Ba <- (Ca<=3, ID<=8, K<=0.1) [RHS<=1]` | #25717, #25749 | sbilanciata × 2 |
| RHS=Ba, soglia 0 | #25945 `Ba <- (Al<=0, ID<=15, Na<=0.5) [RHS<=0]` | #25995, #26020, #26021, #26022, #26023, #26024, #26035, #26036, #26037, #26038, #26063, #26064, #26065, #26066, #26070, #26108, #26109, #26110, #26161, #26162, #26163, #26164, #26165, #26168, #26169, #26170, #26171, #26184, #26185, #26186, #26187, #26188, #26226, #26259, #26265, #26266 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25947 `Ba <- (Al<=0.3, ID<=2, Na<=0) [RHS<=0]` | #25955, #25963, #25988, #25989, #26003, #26017, #26051, #26112, #26113, #26119, #26120, #26131, #26132, #26217, #26234, #26235, #26236, #26238, #26239, #26241, #26247, #26253, #26255 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #25948, #26242, #26250 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25949 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26249 `Ba <- (Al<=0.3, ID<=2, Na<=0.5, Si<=0.1) [RHS<=0]` | #25950, #25951, #25967, #26055, #26058, #26061, #26159, #26178, #26183, #26264 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ba, soglia 0 | #26060 `Ba <- (Al<=0.3, ID<=6, K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=0]` | #25952, #26028, #26034, #26054, #26057, #26102, #26105, #26158 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #25953 `Ba <- (Al<=0.2, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #26030, #26032, #26040, #26100, #26106, #26231 | sbilanciata × 6 |
| RHS=Ba, soglia 0 | #25956 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #26212 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26193 `Ba <- (Al<=0, ID<=1) [RHS<=0]` | #25957, #25959, #25960, #25961, #25962, #25964, #25977, #25978, #25980, #25982, #25983, #25984, #25985, #25986, #25997, #25998, #25999, #26000, #26001, #26002, #26005, #26006, #26007, #26008, #26009, #26011, #26013, #26014, #26015, #26016, #26031, #26042, #26044, #26046, #26056, #26069, #26077, #26082, #26087, #26089, #26093, #26095, #26104, #26116, #26123, #26129, #26136, #26139, #26141, #26143, #26153, #26156, #26173, #26175, #26177, #26180, #26182, #26195, #26200, #26202, #26204, #26209, #26215, #26220, #26245, #26256, #26257, #26270 | condizione ridondante × 68 |
| RHS=Ba, soglia 0 | #25958 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #25973, #26090, #26098, #26137, #26150, #26214 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #26225 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #25965, #25992 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26071 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #25966, #26010, #26117, #26118, #26130 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25969 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #26147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #25979, #26081, #26128, #26145, #26149 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25972 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #25975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26152 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #25974, #26052, #26074, #26208, #26216, #26229 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25976 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #26091, #26133, #26192, #26211 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26224 `Ba <- (Al<=0, ID<=14, K<=0.3) [RHS<=0]` | #25990, #25991, #25996, #26218, #26221, #26222, #26223, #26227 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25993 `Ba <- (Al<=0.1, ID<=10, K<=0, Na<=1) [RHS<=0]` | #26050, #26176, #26219, #26271 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018, #26041, #26107, #26167, #26233 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #26004 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #26260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26012 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #26174 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26122 `Ba <- (Ca<=0, ID<=2, Si<=0.1) [RHS<=0]` | #26019, #26025, #26033, #26043, #26045, #26047, #26062, #26073, #26079, #26086, #26088, #26092, #26094, #26097, #26124, #26134, #26138, #26140, #26142, #26144, #26155, #26172, #26179, #26181, #26190, #26194, #26199, #26201, #26203, #26205, #26213, #26244, #26248, #26263 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26059 `Ba <- (Al<=0.2, ID<=8, K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=0]` | #26026, #26027, #26099, #26157 | sbilanciata × 4 |
| RHS=Ba, soglia 0 | #26029 `Ba <- (Al<=0.3, ID<=9, K<=1.5, Na<=0.5, Si<=0.1) [RHS<=0]` | #26103, #26232 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26189 `Ba <- (Al<=0, ID<=14, K<=1.3, Si<=0.5) [RHS<=0]` | #26039, #26067, #26111, #26166, #26261 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26048 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.4, Type<=0) [RHS<=0]` | #26049, #26267 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26207 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0, Si<=0.6) [RHS<=0]` | #26053, #26154, #26228, #26230 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26252 `Ba <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0]` | #26068, #26101, #26160 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #26206 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #26072, #26076, #26096, #26196, #26197 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #26151 `Ba <- (Al<=0.1, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #26075, #26125, #26191, #26198, #26268 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #26121, #26254 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 1 | #26275 `Fe <- (Ca<=15) [RHS<=1]` | #26273, #26274, #26276, #26277, #26278, #26279, #26281 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26339, #26469, #26470, #26577 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26284, #26341, #26423, #26476 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522, #26604 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26287 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #26609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26330 `Fe <- (Al<=0.4, Mg<=0.7, Si<=0.4) [RHS<=0]` | #26291, #26353, #26356, #26377, #26420, #26531, #26589, #26592 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26293 `Fe <- (Al<=1.4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26400, #26588 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26294, #26378, #26541 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26326 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #26295, #26314, #26331 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26296 `Fe <- (Al<=1.4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26397, #26587 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26537 `Fe <- (Mg<=0.1, Si<=1.2) [RHS<=0]` | #26298, #26510, #26574 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26359, #26379, #26405, #26441 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26300, #26317, #26328, #26415, #26562, #26593 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26563 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #26301, #26316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26329 `Fe <- (Al<=0.2, Mg<=1.4, Si<=1.5) [RHS<=0]` | #26302, #26303, #26308, #26309, #26310, #26371, #26406, #26414, #26419, #26425, #26558, #26615 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26513 `Fe <- (ID<=9, Mg<=0.5, Na<=1.2) [RHS<=0]` | #26304, #26305, #26338, #26340, #26346, #26396, #26426, #26460, #26461, #26471, #26512, #26516, #26536, #26556 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26311, #26462, #26552, #26580 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26427 `Fe <- (Al<=0.5, ID<=15, Na<=1.5, Si<=0.4) [RHS<=0]` | #26312, #26351, #26452, #26578 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26313, #26352 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26332 `Fe <- (Al<=0.4, Mg<=1.4, Si<=0.2) [RHS<=0]` | #26315, #26327 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26443 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #26318, #26319, #26354, #26357, #26540 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26321 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #26320, #26504 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26598 `Fe <- (Al<=0.5, Si<=0) [RHS<=0]` | #26334, #26570, #26600 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26418 `Fe <- (Al<=0.2, K<=0.7, Si<=0.8, Type<=2) [RHS<=0]` | #26335 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26468 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #26336, #26387, #26473, #26483, #26567 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26337 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26494 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #26342, #26424 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26572 `Fe <- (K<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26343, #26376, #26404, #26436, #26474, #26505, #26506, #26539 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26345, #26361, #26362, #26364, #26365, #26548, #26549, #26575 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #26347 `Fe <- (Ca<=2, ID<=8, K<=0.7, Si<=0.7) [RHS<=0]` | #26370, #26518, #26546, #26555 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26502 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #26348, #26368, #26451, #26547, #26557, #26614 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #26350 `Fe <- (Al<=0.5, ID<=9, Si<=0.7, Type<=0) [RHS<=0]` | #26428, #26431, #26582 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26360 `Fe <- (Al<=0.8, Ca<=1, Na<=0, Si<=0.7) [RHS<=0]` | #26437, #26497 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26515 `Fe <- (ID<=9, Mg<=1.5, Na<=0.8) [RHS<=0]` | #26367 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26499 `Fe <- (ID<=15, Mg<=1.5, Si<=0.1) [RHS<=0]` | #26372, #26455, #26490 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26373, #26386, #26560, #26564, #26565, #26590, #26591 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #26422 `Fe <- (Al<=0.2, ID<=13, K<=0.6) [RHS<=0]` | #26381, #26392, #26421, #26573 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26385, #26503 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26525 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Na<=1.5) [RHS<=0]` | #26388, #26390, #26416, #26530, #26532 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #26481 `Fe <- (K<=0, Mg<=1.2, Na<=1.5) [RHS<=0]` | #26389, #26448, #26559, #26566 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26498 `Fe <- (ID<=7, Mg<=0.5, Si<=1.5) [RHS<=0]` | #26391, #26496, #26500, #26613 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26393 `Fe <- (Al<=0.4, ID<=6, Mg<=1.5) [RHS<=0]` | #26435, #26485 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26395 `Fe <- (Al<=0.3, ID<=9, Mg<=1.5) [RHS<=0]` | #26430, #26583 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26464 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #26524 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26412, #26495 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26413 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #26520 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26492 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #26429 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26605 `Fe <- (Ca<=2, ID<=4, Na<=0.8) [RHS<=0]` | #26433 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26445 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #26509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26446, #26447, #26466, #26523, #26528, #26561 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26450, #26571, #26597 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26459, #26551, #26553, #26581 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26458 `Fe <- (ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26579 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26477 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #26603 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26488 `Fe <- (Al<=0.3, ID<=15, Si<=0.4) [RHS<=0]` | #26612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26493 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #26542, #26544 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26501 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #26517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26568 `Fe <- (K<=0.2, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26507 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26543 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #26511, #26545 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533, #26569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26610 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #26554 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #26621 `Type <- (Ca<=15) [RHS<=6]` | #26619, #26620, #26622, #26623, #26624, #26625, #26626 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #26629 `Type <- (Al<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26627, #26635, #26638 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 5 | #26639 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26628, #26630, #26637, #26640, #26642 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636, #26646 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #26645 `Type <- (Mg<=0.3, Na<=0.1, Si<=0.2) [RHS<=5]` | #26643 | condizione ridondante × 1 |
| RHS=Type, soglia 4 | #26649 `Type <- (Al<=1.5, K<=1.2, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26652, #26661 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26675 `Type <- (ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #26674, #26768 | sbilanciata × 2 |
| RHS=Type, soglia 2 | #26676 `Type <- (Al<=0.5, Ca<=0, ID<=15) [RHS<=2]` | #26707, #26767 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26742 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #26689, #26692, #26702, #26717, #26720, #26737, #26743, #26755, #26759 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26741 `Type <- (K<=0, Mg<=0, Na<=0) [RHS<=2]` | #26691, #26700, #26727, #26732, #26770, #26772 | condizione ridondante × 6 |
| RHS=Type, soglia 2 | #26708 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #26753 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26718 `Type <- (Al<=0, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=2]` | #26754, #26756 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26764 `Type <- (ID<=14, Mg<=1.3) [RHS<=2]` | #26726, #26765 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #26774, #26775, #26845, #26921, #26939, #26943, #27018 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26965 `Type <- (ID<=7, K<=1, Na<=0.5) [RHS<=1]` | #26776, #26981, #27007, #27072, #27099 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26966 `Type <- (ID<=8, K<=1.3, Na<=0.3) [RHS<=1]` | #26777, #26982, #27073, #27089 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26778 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #26972, #27074 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27048 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #26779, #26798, #26913, #26922, #26923, #26964, #26980, #27071, #27088 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Type, soglia 1 | #27098 `Type <- (ID<=3, Na<=0.8, Si<=1.4) [RHS<=1]` | #26780, #26898, #26899, #26957, #26961, #26968, #26971, #26983, #27006, #27075 | sbilanciata × 9; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26781 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #27057 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26782 `Type <- (Al<=0.2, ID<=15, Na<=0) [RHS<=1]` | #26984, #27059 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #27060, #27082 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26784 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #26864, #27083 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26788 `Type <- (Al<=1.5, ID<=13, Na<=0) [RHS<=1]` | #26801, #26969, #26973, #26999, #27077, #27097 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26942 `Type <- (ID<=15, Mg<=1, Si<=1.5) [RHS<=1]` | #26789, #26790, #26832, #26837, #26855, #26858, #26880, #26881, #26929, #26933, #26935, #26948, #26949, #27012, #27026 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Type, soglia 1 | #27109 `Type <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.4) [RHS<=1]` | #26791, #26792, #26805, #27020 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #27027 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Si<=0.6) [RHS<=1]` | #26793, #27061, #27105 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794, #26819 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26945 `Type <- (ID<=14, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26795 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27030 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26796, #26932, #27021 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27050 `Type <- (Al<=1.5, ID<=1) [RHS<=1]` | #26797, #26804, #26850, #26885, #26912 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #27076 `Type <- (Ca<=0, ID<=13, Na<=1.2) [RHS<=1]` | #26799, #26814, #26848, #26852, #26875, #26951, #27001, #27024 | condizione ridondante × 8 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26800, #26859, #27086 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26843 `Type <- (Ba<=0, ID<=15, Mg<=0.5) [RHS<=1]` | #26803 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26806 `Type <- (Ca<=2, ID<=8, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26812, #26820, #26830, #26853, #26924, #27000, #27085 | sbilanciata × 7 |
| RHS=Type, soglia 1 | #26823 `Type <- (ID<=15, Mg<=1.5, Na<=0.1, Si<=1.5) [RHS<=1]` | #26807, #26834, #26854, #26934 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26811 `Type <- (Ca<=2, ID<=13, Mg<=1.4, Na<=0.5) [RHS<=1]` | #26809, #26927 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26822 `Type <- (ID<=13, Mg<=1.5, Na<=0.2, Si<=1.4) [RHS<=1]` | #26810, #26856, #26931 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26857, #26930, #26936 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26817 `Type <- (ID<=15, Mg<=1.5, Na<=0.2, Si<=0.9) [RHS<=1]` | #26831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26818, #26900, #26905, #26944, #26975, #26997, #27003, #27005, #27029, #27040, #27079, #27081, #27092, #27102 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26825, #26833 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26828 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Na<=1.5) [RHS<=1]` | #26826, #26827, #26876, #26877, #26882, #27045 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26878 `Type <- (ID<=15, K<=0, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26829, #26835 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26884 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #26838, #26963, #26995, #27033 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26901, #26902 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26879, #26970, #27043 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26844 `Type <- (Ba<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26920, #26947, #27016 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26847, #26890, #26989 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26851 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #26937, #26938, #26959, #26974, #26977, #26994, #27010, #27013, #27014, #27022, #27056, #27101, #27111 | condizione ridondante × 13 |
| RHS=Type, soglia 1 | #26960 `Type <- (Al<=0, Ca<=1, ID<=15) [RHS<=1]` | #26860, #26870, #27110 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26904 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #26861, #27038, #27084 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26865 `Type <- (Al<=0.2, ID<=13, K<=0, Na<=0.7) [RHS<=1]` | #27037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26866 `Type <- (Al<=0.1, ID<=13, K<=0, Na<=1.5) [RHS<=1]` | #27036, #27054 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26926 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.7) [RHS<=1]` | #26871, #26987 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26992 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.5, Si<=1.5) [RHS<=1]` | #26872, #26873, #26993 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26915 `Type <- (Fe<=0, ID<=15, K<=0.1, Mg<=1.3) [RHS<=1]` | #26874, #26914, #27019 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26950 `Type <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26887, #27011, #27046 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #27058 `Type <- (Al<=0.1, Ca<=2, ID<=15, Na<=0.3) [RHS<=1]` | #26888 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26892 `Type <- (Al<=0.4, ID<=13, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #26889, #26891 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27108 `Type <- (Al<=0.5, Ca<=2, ID<=9, Si<=0.4) [RHS<=1]` | #26893, #27087 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27106 `Type <- (Al<=0.4, Ca<=2, ID<=13, Si<=0.4) [RHS<=1]` | #26894 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27042 `Type <- (Al<=0.1, ID<=13, K<=0.1, Si<=0.6) [RHS<=1]` | #26895 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27039 `Type <- (Al<=0.4, ID<=13, K<=0, Si<=0.4) [RHS<=1]` | #26896, #26958, #27031 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #27034 `Type <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=1]` | #26897, #26990, #27028, #27103 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26903 `Type <- (Al<=0.4, ID<=15, Si<=0) [RHS<=1]` | #26906, #26998, #27100, #27107, #27112 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908, #26917, #26918, #27067, #27069, #27070 | condizione ridondante × 7 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26911, #26954, #27015 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27064 `Type <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.5) [RHS<=1]` | #26925, #27104 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27095 `Type <- (ID<=15, Na<=0, Si<=0.3) [RHS<=1]` | #26953 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #27063 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27017 `Type <- (Al<=0, ID<=15, Mg<=1.4) [RHS<=1]` | #26986 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26991 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27080 `Type <- (Al<=0.7, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #26996, #27004 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27025 `Type <- (Ca<=1, Fe<=0, ID<=14, Mg<=1.3) [RHS<=1]` | #27023, #27066 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27093 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #27094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27278, #27316, #27325, #27410, #27436 | sbilanciata × 5 |
| RHS=Type, soglia 0 | #27114 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #27315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27317, #27412, #27438 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27117 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #27270, #27318, #27413, #27439 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27119 `Type <- (Al<=1.5, ID<=2, Na<=0.2) [RHS<=0]` | #27281, #27320, #27326, #27415, #27441 | sbilanciata × 5 |
| RHS=Type, soglia 0 | #27120 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #27123, #27242 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27121 `Type <- (Al<=0.2, ID<=15, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0]` | #27287 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27268 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27127 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27131 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27133 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #27158, #27256, #27391 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27134 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27142, #27160, #27274 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27141 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #27140, #27147 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27149 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #27307 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27150 `Type <- (ID<=7, K<=0, Mg<=0, Na<=1.5) [RHS<=0]` | #27184, #27185, #27196, #27382, #27384 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27151 `Type <- (ID<=9, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #27154, #27218, #27283, #27291, #27350, #27355, #27381 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27313 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #27152, #27253, #27336, #27402, #27423 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27153 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.4) [RHS<=0]` | #27155, #27195, #27199 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27156 `Type <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27159 `Type <- (ID<=3, K<=0.4, Mg<=0, Na<=1.5) [RHS<=0]` | #27430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27417 `Type <- (Al<=0.1, ID<=10, K<=0, Mg<=0) [RHS<=0]` | #27163, #27214, #27215, #27216, #27220, #27286, #27299, #27378, #27420 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27428 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #27165, #27311 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27186 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #27309, #27387, #27388 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27187 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #27389 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27189 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #27197 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27193 `Type <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.7) [RHS<=0]` | #27206, #27208, #27249, #27250, #27373 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27194 `Type <- (Ca<=1, ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #27289, #27292, #27296 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27198 `Type <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #27248, #27295, #27330 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27409 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #27201 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27374 `Type <- (Ca<=1, ID<=14, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #27207 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27209 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #27353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27251 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #27213 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27419 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #27219 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27221 `Type <- (Al<=1.5, ID<=9, K<=0, Mg<=0, Na<=0.5) [RHS<=0]` | #27234, #27290, #27376 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27222 `Type <- (Al<=0.6, ID<=11, K<=0, Mg<=0, Na<=0.4) [RHS<=0]` | #27285 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27424 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #27227, #27229, #27230, #27244 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27228 `Type <- (Al<=0.4, ID<=5, K<=0, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27293, #27303, #27306, #27386 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27241 `Type <- (Al<=0.4, ID<=6, K<=0, Na<=0.7, Si<=0.1) [RHS<=0]` | #27304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27254 `Type <- (Ca<=1, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | #27255, #27425, #27426, #27427 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #27261 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #27365 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27267 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27297 `Type <- (Al<=0.8, ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=0]` | #27284 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27314 `Type <- (ID<=2, K<=0, Na<=1.4) [RHS<=0]` | #27429 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27321 `Type <- (Ca<=2, ID<=1, K<=0.4, Si<=0.9) [RHS<=0]` | #27346, #27392 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27322 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #27347, #27399 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27338 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #27349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27348 `Type <- (ID<=6, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #27385 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27367 `Type <- (Al<=0.3, ID<=8, Mg<=0.2, Si<=0) [RHS<=0]` | #27398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 24501 | `Ba <- (Mg<=1.5) [RHS<=3]` | 2066 |
| 24508 | `Ba <- (Fe<=15) [RHS<=3]` | 3477 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 59.58%; il minimo è 59.58%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 12961 regole riduce il termine quadratico di circa **4.5 volte** ((27445/12961)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6975 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_1/soglia_15/rfd_potate_glass_107_1_soglia_15.csv`
