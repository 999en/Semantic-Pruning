# Potatura semantica delle RFD — glass_107_4, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_107_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 10446 |
| RFD rimosse | 16999 |
| Riduzione | 61.9% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 10446 |
| Cluster con più di una RFD | 3879 |
| Cluster da una sola RFD | 6567 |
| RFD con donor set vuoto (non fuse) | 4810 |
| Stima del fattore quadratico (iniziali/finali)^2 | 6.90x |

## Lettura del risultato

La riduzione è 61.9% (16999 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 3879 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=5. Cluster di 11 regole; rappresentante scelta: #16907 `Ca <- (K<=1, Mg<=1.5, Si<=1.5, Type<=4) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16907 | `Ca <- (K<=1, Mg<=1.5, Si<=1.5, Type<=4) [RHS<=5]` | 4 | 666 | 0.7064 | 0.0000 | **rappresentante** |
| 16908 | `Ca <- (K<=1, Mg<=1.2, Si<=1.5, Type<=4) [RHS<=5]` | 4 | 620 | 0.8004 | 0.0691 | sbilanciata (somma distanze 0.8004 contro 0.7064) |
| 17000 | `Ca <- (Ba<=2, K<=1.1, Mg<=1.5, Si<=1.5, Type<=4) [RHS<=5]` | 5 | 634 | 0.7068 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #17000 ha 5 attributi LHS contro 4 di #16907, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 21 regole; rappresentante scelta: #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 22938 | `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | 4 | 5 | 0.6000 | 0.0000 | **rappresentante** |
| 22949 | `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1]` | 4 | 5 | 0.6000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 23292 | `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | 4 | 4 | 3.8000 | 0.2000 | sbilanciata (somma distanze 3.8000 contro 0.6000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #22938 ha la somma di distanze minima (0.6000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #23292 (3.8000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #14 `Na <- (Ba<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #12, #349 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #325 `Na <- (Ca<=0, ID<=7, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #13, #47, #49, #142, #155, #179, #180, #184, #193, #202, #251, #255, #260, #281, #282, #287, #326, #333 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #19 `Na <- (Al<=0.4, Ca<=0, K<=0.3, Mg<=1.4, Type<=0) [RHS<=1.5]` | #37, #64, #69, #70, #72, #84, #86, #90, #118, #119, #126, #127, #129, #187, #190 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #238 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Type<=0) [RHS<=1.5]` | #20, #21, #29, #63, #74, #79, #80, #117, #120, #192, #240 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #236 `Na <- (Al<=0, Ca<=3, Mg<=0.1, Type<=1) [RHS<=1.5]` | #22, #374 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #23 `Na <- (Al<=0, Ca<=4, K<=0.2, Mg<=1.5, Type<=1) [RHS<=1.5]` | #34, #379, #381 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #24 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #108, #110, #377 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #25, #96, #98 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #26 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #311 `Na <- (Al<=0.1, Ca<=0, K<=0.1, Type<=0) [RHS<=1.5]` | #27, #195 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #28, #196, #197, #382 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #237 `Na <- (Al<=0, Ca<=4, Mg<=0.3, Type<=0) [RHS<=1.5]` | #32, #33, #38, #239, #321, #380 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #209 `Na <- (Al<=0.7, Ca<=0, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #35, #81, #116, #191, #301 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #36 `Na <- (Al<=1.2, Ca<=1, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #88 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #44 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8, Type<=0) [RHS<=1.5]` | #39, #43 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #138 `Na <- (Al<=0.9, Ca<=1, ID<=15, Mg<=1.3, Si<=0.7, Type<=0) [RHS<=1.5]` | #40, #136, #140 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #137, #264, #266 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #199 `Na <- (Ca<=1, ID<=15, Mg<=1.3, Si<=0.5, Type<=0) [RHS<=1.5]` | #42 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #154 `Na <- (Al<=0.3, Ca<=0, ID<=15, Mg<=1.3, Si<=1.1) [RHS<=1.5]` | #45, #48, #50, #143, #144, #156, #171, #181, #246, #262, #263, #271, #275, #279, #280, #283, #288, #289 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.5 | #256 `Na <- (Ca<=1, ID<=6, K<=0.4, Mg<=0.3, Si<=1) [RHS<=1.5]` | #46, #173, #273, #285 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #141 `Na <- (Al<=0.9, Ca<=1, ID<=9, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.5]` | #51 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #373 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #220 `Na <- (ID<=1, K<=0.1, Si<=1) [RHS<=1.5]` | #53 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #219 `Na <- (ID<=15, K<=0, Si<=0.1) [RHS<=1.5]` | #54 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #75 `Na <- (Al<=0.7, Ca<=0, Mg<=0.5, Si<=0.9, Type<=1) [RHS<=1.5]` | #56, #57, #62, #121, #123, #124, #130 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #208 `Na <- (Al<=0.9, Ca<=0, Mg<=0.4, Si<=0.2) [RHS<=1.5]` | #58, #59, #60, #76, #78, #97, #107, #125, #128, #232, #233, #303 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #320 `Na <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #61 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #210 `Na <- (Al<=0.7, Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=1.5]` | #65, #66, #67, #106, #109, #302, #304, #305, #307, #309 | condizione ridondante × 10 |
| RHS=Na, soglia 1.5 | #71 `Na <- (Al<=0.4, Ca<=2, Mg<=0.7, Si<=0.4, Type<=0) [RHS<=1.5]` | #68, #114, #115 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #361 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Type<=1) [RHS<=1.5]` | #85, #188 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #89, #147, #308 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #216 `Na <- (Ca<=0, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #91, #92, #189, #235 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #364 `Na <- (Ca<=1, K<=0, Mg<=0.2, Type<=1) [RHS<=1.5]` | #94 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #100, #102, #265, #267 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #353 `Na <- (Al<=0.9, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.5]` | #101, #241, #242, #243, #291 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #103, #131, #348, #358, #370 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #352 `Na <- (Al<=0.9, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.5]` | #105 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #113 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #152 `Na <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0.3, Si<=0.9) [RHS<=1.5]` | #133, #269, #270, #277 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #169 `Na <- (Al<=0.2, Ca<=2, ID<=15, Mg<=0.2, Si<=0.9) [RHS<=1.5]` | #134 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #204 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1.5]` | #135, #278 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #139 `Na <- (Al<=0.8, Ca<=1, ID<=4, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.5]` | #272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #162 `Na <- (Al<=0.3, Ca<=1, ID<=11, Mg<=1.3, Si<=0.8) [RHS<=1.5]` | #153, #174, #276 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #372 `Na <- (ID<=15, Mg<=1.3, Si<=0.2, Type<=0) [RHS<=1.5]` | #157 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #342 `Na <- (Al<=0.2, ID<=13, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #341 `Na <- (Al<=0.3, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #160, #161, #336 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #164, #165, #167, #170, #177, #245 | condizione ridondante × 7 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #166 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #168, #175, #253 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #176, #203, #257 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #178, #258, #259, #286 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #254 `Na <- (Ca<=1, ID<=15, K<=0.9, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #183, #200, #248, #268 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #185 `Na <- (ID<=8, Si<=0.1, Type<=0) [RHS<=1.5]` | #290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #212 `Na <- (Al<=0, K<=0, Si<=1.4, Type<=1) [RHS<=1.5]` | #312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #343 `Na <- (Al<=0.3, ID<=15, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #214 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #218 `Na <- (ID<=7, K<=0.5, Si<=0.1) [RHS<=1.5]` | #292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #224 `Na <- (Al<=0.9, Ca<=1, Fe<=0, ID<=5, Mg<=1.5, Si<=0.9) [RHS<=1.5]` | #228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #274, #284 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #250 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.5]` | #247, #249 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #297 `Na <- (Al<=0, Ca<=3, K<=0.4, Si<=0.1) [RHS<=1.5]` | #369 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #340 `Na <- (Al<=0.9, ID<=11, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #365 `Na <- (Al<=0.7, Ca<=0, Fe<=0, Mg<=1, Si<=0.6, Type<=3) [RHS<=1.5]` | #367, #368 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #387 `Na <- (Al<=0.4, Ca<=0, ID<=15, K<=0.3, Mg<=0.5) [RHS<=1.4]` | #384, #389, #412, #416, #420, #452, #478, #491, #498, #504, #638, #677 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #432, #553, #610, #661 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #571 `Na <- (Ca<=0, ID<=2, K<=0.1) [RHS<=1.4]` | #388, #390, #391, #392, #400, #403, #428, #458, #462, #499, #502, #503, #508, #509, #637, #639, #640, #676, #679 | condizione ridondante × 19 |
| RHS=Na, soglia 1.4 | #625 `Na <- (Al<=0, ID<=13, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #393, #396, #418, #422, #548, #549, #556, #621, #626, #627, #628, #629, #653, #654, #681, #682, #683 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1.4 | #651 `Na <- (Al<=0.1, Ca<=0, ID<=13, Mg<=0.7) [RHS<=1.4]` | #394, #395, #401, #419, #423, #424, #482, #489, #500, #616, #620, #652, #655 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #397 `Na <- (Al<=0.2, Ca<=3, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #550, #551, #552 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.4 | #399 `Na <- (Al<=0.3, Ca<=0, ID<=10, K<=0.4, Mg<=1.4) [RHS<=1.4]` | #413, #417, #450, #457, #484, #497, #501, #678 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #477 `Na <- (Al<=0.7, Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #407, #410, #488, #496 | sbilanciata × 4 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #408, #415, #447, #561, #562, #563, #612, #613, #614, #622 | condizione ridondante × 10 |
| RHS=Na, soglia 1.4 | #414 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #409, #487 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #472 `Na <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1.4]` | #425, #630, #656, #657 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #510 `Na <- (Ca<=1, ID<=13, K<=0, Mg<=1.5) [RHS<=1.4]` | #429, #445, #463, #507 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #433, #434, #436, #437, #470, #490, #544 | condizione ridondante × 7 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #439, #475, #481 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #494 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #440, #442, #474, #492 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #543 `Na <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1.4]` | #444, #455, #460, #485, #545, #555, #569 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #446 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.4]` | #448, #449, #476, #495 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #451 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.9) [RHS<=1.4]` | #453, #486 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #542 `Na <- (Al<=0.8, ID<=7, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #454, #461, #554 | sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #464 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Si<=1, Type<=0) [RHS<=1.4]` | #465, #466 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #600 `Na <- (Al<=0, Mg<=0.4, Si<=0.5, Type<=1) [RHS<=1.4]` | #468 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #473 `Na <- (Al<=0, ID<=10, Si<=0.5) [RHS<=1.4]` | #684 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #634 `Na <- (Al<=0.1, ID<=13, Mg<=0.3, Si<=1) [RHS<=1.4]` | #479, #540, #568, #618, #633, #680 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #541 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=1.1) [RHS<=1.4]` | #483 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #575, #581, #690, #696 | condizione ridondante × 5 |
| RHS=Na, soglia 1.4 | #513 `Na <- (Ca<=1, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #515 `Na <- (Ca<=0, K<=0.3, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #517, #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #526 `Na <- (Al<=0, ID<=15, Si<=0.5, Type<=0) [RHS<=1.4]` | #636, #642 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #584 `Na <- (Al<=0.4, Ca<=2, K<=0.1, Mg<=0, Si<=1) [RHS<=1.4]` | #528 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #532 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #576 `Na <- (Al<=0.5, Ca<=0, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #533, #539, #579, #582 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #570 `Na <- (Al<=0, Ca<=5, Si<=0.4, Type<=1) [RHS<=1.4]` | #601, #665 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #574, #578 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #580 `Na <- (Al<=0.1, Ca<=0, K<=0.5, Mg<=1.3, Si<=0.7) [RHS<=1.4]` | #662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #700 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #597 `Na <- (Al<=0.1, Mg<=0, Si<=1, Type<=0) [RHS<=1.4]` | #608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #598 `Na <- (Al<=0, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #635 `Na <- (Al<=0.1, ID<=10, Mg<=0.6, Si<=1) [RHS<=1.4]` | #617 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #619 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #666 `Na <- (Al<=0, Ca<=5, K<=0.4, Si<=0.5, Type<=1) [RHS<=1.4]` | #694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #686 `Na <- (Al<=0, K<=0.3, Mg<=0.4, Si<=1.2, Type<=1) [RHS<=1.4]` | #702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #688 `Na <- (Al<=0.2, K<=0, Mg<=0.7, Si<=1, Type<=0) [RHS<=1.4]` | #697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730, #834 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #708 `Na <- (Al<=0, Ba<=0, Mg<=0, Si<=1) [RHS<=1.3]` | #711, #712, #713, #727, #728, #734, #735, #891, #896, #918, #919, #923, #933, #981, #1034 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Na, soglia 1.3 | #973 `Na <- (Al<=0.1, Ca<=4, ID<=5, K<=0) [RHS<=1.3]` | #709, #846, #974, #1038 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #710 `Na <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #831, #850 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #864 `Na <- (Ca<=0, ID<=2, K<=0.1, Si<=1.1) [RHS<=1.3]` | #714, #715, #716, #717, #740, #751, #756, #767, #768, #769, #772, #777, #781, #948 | condizione ridondante × 14 |
| RHS=Na, soglia 1.3 | #720 `Na <- (Ca<=1, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9, Type<=0) [RHS<=1.3]` | #718, #722 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #719 `Na <- (Ca<=2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #750 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=0.3, Si<=1) [RHS<=1.3]` | #721, #737, #739 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #784 `Na <- (Al<=0.7, Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #723, #787 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #922 `Na <- (Ca<=1, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #724, #753, #763, #774, #809, #851, #941, #942, #943, #945, #947 | condizione ridondante × 11 |
| RHS=Na, soglia 1.3 | #736 `Na <- (Ca<=1, ID<=8, K<=0, Mg<=1.5, Si<=0.9) [RHS<=1.3]` | #745, #748 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #836 `Na <- (Al<=0.7, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #738, #845 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #747 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #757 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.3]` | #758, #760 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #858 `Na <- (Al<=0.1, Ca<=0, K<=0.4, Si<=0.2) [RHS<=1.3]` | #759, #762, #764, #806, #811, #859, #879, #880, #881, #897, #958, #963, #984, #985 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #920 `Na <- (Al<=0, Mg<=0.1, Si<=1, Type<=1) [RHS<=1.3]` | #761 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #765 `Na <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=1.3]` | #928, #988 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #776, #780 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #779, #825, #835, #869, #939, #1004 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #785, #800, #839, #848, #870 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #978 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #789 `Na <- (Ca<=0, K<=0.2, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #793, #794, #886, #890 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #882, #889, #901, #1015, #1029 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #798 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=3) [RHS<=1.3]` | #853, #961, #968, #1018 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #801 `Na <- (ID<=8, K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #830, #832, #842, #843, #844 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1.3 | #1006 `Na <- (Al<=0, K<=0.1, Mg<=1.3, Si<=1.2, Type<=1) [RHS<=1.3]` | #802, #1007, #1026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #876 `Na <- (Al<=0.5, Ca<=0, K<=0.3, Mg<=1.4, Si<=0.6) [RHS<=1.3]` | #803, #804, #807, #816, #877, #878, #887, #893, #899 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #817 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.3]` | #813, #815 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #814 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1010 `Na <- (Al<=0.2, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #820 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #822 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #952 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.3) [RHS<=1.3]` | #826, #946 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #827 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #828 `Na <- (Al<=0.2, ID<=8, K<=0, Mg<=1.5, Si<=0.9) [RHS<=1.3]` | #833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #840 `Na <- (Al<=0.2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #921 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #847, #938, #950, #954, #979, #1005 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #980 `Na <- (Ca<=2, ID<=10, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.3]` | #852 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #959 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #925 `Na <- (Al<=0.1, K<=0, Mg<=1, Si<=0.7) [RHS<=1.3]` | #863, #957, #971, #1024 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #865 `Na <- (Al<=0, ID<=5, K<=0.3, Mg<=1.5, Si<=1.1, Type<=1) [RHS<=1.3]` | #866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #867 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=1, Type<=1) [RHS<=1.3]` | #868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1013 `Na <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.7, Type<=2) [RHS<=1.3]` | #883, #902, #1030 | sbilanciata × 3 |
| RHS=Na, soglia 1.3 | #916 `Na <- (Al<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=1.3]` | #885, #1035 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #907 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #892, #894 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #967 `Na <- (Al<=0.4, Ca<=4, K<=0.1, Si<=0.1, Type<=2) [RHS<=1.3]` | #903, #904, #969, #970, #1002, #1016, #1019 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #1020 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #914 `Na <- (Al<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=1.3]` | #1021 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #927 `Na <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1.3]` | #991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #936 `Na <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1.3]` | #1017 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #995 `Na <- (Al<=0, K<=0.1, Si<=0.5, Type<=1) [RHS<=1.3]` | #955, #1027 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #1008 `Na <- (Al<=0, K<=0.2, Mg<=1.5, Si<=1.2, Type<=0) [RHS<=1.3]` | #1032, #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #1009 `Na <- (Al<=0.1, K<=0.3, Mg<=1.4, Si<=0.6, Type<=0) [RHS<=1.3]` | #1011, #1028 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1022, #1036 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1268 `Na <- (Al<=0.1, ID<=3, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1043, #1089, #1301 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1121 `Na <- (Al<=0, ID<=15, Si<=0.3) [RHS<=1.2]` | #1048, #1049, #1056, #1109, #1206, #1221, #1239, #1327, #1328 | condizione ridondante × 9 |
| RHS=Na, soglia 1.2 | #1271 `Na <- (Al<=0, ID<=15, Mg<=0.3, Si<=1) [RHS<=1.2]` | #1050, #1052, #1053, #1057, #1058, #1066, #1067, #1068, #1154, #1155, #1160, #1189, #1190, #1274, #1289, #1292, #1342 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1196 `Na <- (Ca<=0, ID<=1, K<=0.1) [RHS<=1.2]` | #1055, #1133, #1217, #1279, #1280, #1291 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1069, #1244, #1257, #1344 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1185 `Na <- (Ca<=1, ID<=3, K<=0.1, Si<=0.3) [RHS<=1.2]` | #1076, #1144, #1169, #1307 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1140 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #1079, #1267 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1085, #1088, #1105, #1168, #1311 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1087 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1091, #1260, #1261, #1332 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1096 `Na <- (Ca<=0, ID<=3, K<=0.4, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1102, #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1183 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1098, #1156, #1298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1182 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1099 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1104, #1157 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1106 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1356 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1107 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111, #1249, #1255 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1148 `Na <- (ID<=15, K<=0.4, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1.2]` | #1118, #1119, #1330, #1331 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1122 `Na <- (Al<=0, ID<=3, Si<=1.5) [RHS<=1.2]` | #1161, #1171, #1283, #1300, #1305 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1127 `Na <- (Al<=0.2, Ca<=2, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1130, #1281, #1285 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1318, #1320, #1353 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1297 `Na <- (Al<=0, ID<=15, K<=0.3, Si<=0.5) [RHS<=1.2]` | #1163 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1213 `Na <- (Ca<=2, ID<=2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #1173 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1234, #1338, #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1181 `Na <- (Ca<=1, ID<=15, K<=0, Si<=0.1) [RHS<=1.2]` | #1199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1276 `Na <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1191, #1345 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1220, #1317, #1333, #1336, #1355 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1208 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1241 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #1322 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1243, #1343 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1335 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #1315 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1329 `Na <- (Al<=0, Ca<=2, Mg<=1, Si<=0.1) [RHS<=1.2]` | #1337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1340 `Na <- (Al<=0, K<=0.3, Si<=0.5, Type<=0) [RHS<=1.2]` | #1349, #1350, #1351 | condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1361, #1363, #1421, #1422, #1442, #1459, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1359, #1413, #1448 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1360 `Na <- (Al<=0.5, ID<=15, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1366, #1368, #1375, #1376, #1379, #1382, #1392, #1402, #1403, #1456, #1458, #1470, #1472 | condizione ridondante × 13 |
| RHS=Na, soglia 1.1 | #1433 `Na <- (K<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #1371, #1411, #1444 | condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #1380 `Na <- (ID<=15, K<=0.4, Si<=0) [RHS<=1.1]` | #1445 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1429, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1409 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1410, #1446, #1449 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1432 `Na <- (Al<=0.2, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.1]` | #1441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1437 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1484 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1485 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1.1]` | #1440, #1486 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1447 `Na <- (Al<=0.5, ID<=9, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1490, #1500, #1518, #1520, #1540 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1 | #1501 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #1491, #1497, #1507, #1509, #1514, #1515, #1522, #1531, #1533, #1537, #1538 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1 | #1513 `Na <- (ID<=7, K<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #1499 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1521, #1534 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1524 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #1527, #1528 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1556, #1558, #1560, #1564, #1566, #1569, #1585, #1611, #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=Na, soglia 0.9 | #1578 `Na <- (Al<=0.1, ID<=14, Mg<=1.3, Si<=0.1) [RHS<=0.9]` | #1559, #1572, #1579, #1592, #1608 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1590, #1591 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1597 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #1568, #1580, #1593 | condizione ridondante × 3 |
| RHS=Na, soglia 0.8 | #1650 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #1615, #1621, #1631, #1646 | condizione ridondante × 4 |
| RHS=Na, soglia 0.8 | #1638 `Na <- (Al<=0, Si<=0, Type<=1) [RHS<=0.8]` | #1620, #1623, #1624, #1628, #1630, #1645, #1647, #1654, #1660 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1669 `Na <- (Al<=0, Ca<=2, K<=0.1, Si<=0) [RHS<=0.7]` | #1676, #1693 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1843 `Mg <- (Al<=0.3, Ba<=0, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1.5]` | #1826, #1859, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1848 `Mg <- (Al<=0, K<=0, Na<=0.9, Type<=2) [RHS<=1.5]` | #1827, #1828, #1830, #1836, #1837, #1838, #1841, #1844, #1846, #1850, #1852, #1854, #1862, #1864, #1866, #1868, #1874, #1876, #1882, #1886, #1891, #1895, #1963, #1980, #2031, #2077, #2120 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #1829, #2052, #2127 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1881 `Mg <- (Al<=0.6, K<=0.2, Na<=0, Si<=0.3, Type<=1) [RHS<=1.5]` | #1831, #1834, #1969, #1989, #2028, #2106, #2142 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1832, #1952, #1972, #1994, #2095, #2109, #2137 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.5 | #1905 `Mg <- (Al<=0.2, Ca<=2, Na<=0, Si<=0.4) [RHS<=1.5]` | #1833, #1871, #1906, #1960, #1961, #1962, #1971, #1988, #1992, #1996, #2027, #2029, #2059, #2105, #2107, #2140, #2141, #2143, #2145 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.5 | #1999 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.1, Type<=5) [RHS<=1.5]` | #1835, #1973 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1839, #1842, #1845, #1849, #1851, #1853, #1857, #1863, #1865, #1867, #1870, #1875, #1878, #1884, #1889, #1894, #1909, #1910, #1911, #1912, #1919, #1964, #1981, #1986, #1995, #2019, #2020, #2032, #2036, #2038, #2065, #2066, #2098, #2104, #2114, #2128, #2132, #2133 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1840, #1879, #1967, #2075 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1855 `Mg <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1887, #1916, #2009 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1856 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1861, #2002 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1860 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=1.5) [RHS<=1.5]` | #2064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1877 `Mg <- (Al<=0.3, K<=0.1, Na<=0, Si<=0.6, Type<=2) [RHS<=1.5]` | #1941, #2022, #2108 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2035 `Mg <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=1.5]` | #1880, #1883, #1888, #1892, #1945, #2026, #2054, #2055, #2094, #2144 | condizione ridondante × 10 |
| RHS=Mg, soglia 1.5 | #2025 `Mg <- (Ba<=0, Ca<=1, ID<=4, K<=0.1, Si<=0.1) [RHS<=1.5]` | #1885, #1890, #1893, #2071 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1896 `Mg <- (Al<=0.6, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #1935, #1976, #2003, #2040, #2042, #2044, #2049, #2051, #2067, #2079, #2081, #2085, #2090, #2092, #2110, #2124, #2134 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #1953, #1959, #2021, #2086, #2138, #2139 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.5 | #1900 `Mg <- (Al<=0.8, Ca<=1, Na<=0.4, Si<=0) [RHS<=1.5]` | #1901, #1955, #2000, #2087, #2146 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1902 `Mg <- (Al<=0.7, Ca<=0, Na<=0.5, Si<=0.1) [RHS<=1.5]` | #1904, #1913, #1917, #1921, #1925, #1947, #1948, #1949, #1977, #1983, #1991, #1997, #1998, #2005, #2007, #2015, #2023, #2041, #2043, #2048, #2050, #2057, #2060, #2061, #2072, #2073, #2074, #2076, #2080, #2083, #2089, #2091, #2099, #2111, #2112, #2117, #2130 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1915 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1918 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.5, Si<=1) [RHS<=1.5]` | #1929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2122 `Mg <- (Al<=0.8, ID<=8, K<=0.1, Si<=0) [RHS<=1.5]` | #1920, #1922, #1923, #1975, #1990, #2053, #2093, #2097, #2131 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.5 | #1927 `Mg <- (Al<=0.6, Ca<=1, ID<=6, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1942 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1928 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1943 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #1930, #2017, #2045, #2062 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1932 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #2101, #2102, #2116 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2113 `Mg <- (Ba<=0, Ca<=1, ID<=4, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1940, #2024 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #2121 `Mg <- (Al<=0.6, ID<=12, K<=0.1, Si<=0) [RHS<=1.5]` | #1946, #1957, #1979, #1982, #2033, #2078 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.5 | #1950 `Mg <- (Al<=0.7, Ba<=0, Ca<=0, Na<=0.9, Si<=0.1) [RHS<=1.5]` | #1978, #1987, #2115, #2129 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1954 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.9, Si<=0.2) [RHS<=1.5]` | #1956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1958 `Mg <- (Al<=0.1, Ba<=1, Ca<=1, Na<=1, Si<=0.2) [RHS<=1.5]` | #1966 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1965 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=1.5) [RHS<=1.5]` | #2030, #2082, #2088 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1970 `Mg <- (Al<=0.1, Ca<=2, K<=0, Na<=1, Si<=0.1) [RHS<=1.5]` | #2135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1984 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.2, Type<=4) [RHS<=1.5]` | #1974, #2058 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2010 `Mg <- (Al<=0, ID<=9, Na<=1.5, Si<=1.1, Type<=0) [RHS<=1.5]` | #2011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2100 `Mg <- (Al<=0.3, Ba<=0, Ca<=2, ID<=3, Si<=0.2) [RHS<=1.5]` | #2012, #2103 | sbilanciata × 2 |
| RHS=Mg, soglia 1.5 | #2016 `Mg <- (Al<=0.9, Ca<=2, ID<=2, Na<=0.7) [RHS<=1.5]` | #2014, #2069, #2070 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #2056 `Mg <- (Al<=0.6, Ca<=3, K<=0.1, Na<=0, Si<=0.8, Type<=1) [RHS<=1.5]` | #2037, #2096 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2046 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #2063 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2047 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.9) [RHS<=1.5]` | #2119, #2123 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2068 `Mg <- (Al<=0.1, ID<=3, Si<=0.2) [RHS<=1.5]` | #2125 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #2136 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2167, #2168, #2173, #2218, #2221, #2244, #2280 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.4 | #2148 `Mg <- (Al<=0.3, ID<=2, K<=0.1, Si<=0.8, Type<=0) [RHS<=1.4]` | #2252, #2284 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2160 `Mg <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1.4]` | #2149, #2153, #2155, #2156, #2158, #2162, #2164, #2170, #2204, #2232, #2268, #2270, #2272 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2150 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1.3, Si<=0, Type<=3) [RHS<=1.4]` | #2263, #2265 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2194, #2210, #2212 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2161 `Mg <- (Al<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.4]` | #2152, #2154, #2157, #2159, #2163, #2165, #2171, #2205, #2237, #2239, #2240, #2241, #2242, #2243, #2245, #2246, #2247, #2250, #2251, #2253, #2254, #2255, #2257, #2258, #2264, #2267, #2271, #2281, #2282, #2283, #2285, #2286, #2287, #2288, #2290, #2291, #2293, #2294, #2295, #2296 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2166 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2222 `Mg <- (Al<=0.3, ID<=5, Na<=0.2, Si<=0.3) [RHS<=1.4]` | #2169 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2260 `Mg <- (Al<=0, ID<=5, Si<=0.5) [RHS<=1.4]` | #2174, #2179, #2181, #2193, #2198, #2217, #2219, #2224, #2225, #2234 | condizione ridondante × 10 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2177, #2188, #2229, #2261 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2220 `Mg <- (Al<=0, ID<=9, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #2180, #2182, #2183, #2184, #2185, #2190, #2191, #2195, #2197, #2226, #2227, #2230, #2231, #2233, #2269, #2276, #2277, #2278 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 1.4 | #2186 `Mg <- (Al<=1, Ca<=0, ID<=15, Na<=0.2, Si<=1.1) [RHS<=1.4]` | #2187, #2196, #2206, #2238 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2275 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.4]` | #2199, #2266, #2292 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2200 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, Na<=0.8, Si<=0.9) [RHS<=1.4]` | #2235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2201 `Mg <- (Al<=0, Na<=0.2, Si<=1.1, Type<=0) [RHS<=1.4]` | #2236 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2202 `Mg <- (Al<=0, Na<=0.2, Si<=0.3, Type<=1) [RHS<=1.4]` | #2214 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2207 `Mg <- (Al<=0.5, Ca<=1, K<=0.2, Na<=0.5, Si<=0) [RHS<=1.4]` | #2208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2216 `Mg <- (Al<=0.7, ID<=2, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #2274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2273 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2298 `Mg <- (Al<=0.1, ID<=15, Na<=0) [RHS<=1.3]` | #2305, #2310, #2312, #2315, #2317, #2319, #2321, #2325, #2327, #2331, #2341, #2345, #2346, #2352, #2360, #2361, #2362, #2363, #2365, #2368, #2381, #2388, #2404, #2408, #2409, #2413, #2416, #2423, #2454, #2467, #2469, #2483, #2484, #2490, #2491, #2492, #2508, #2529, #2532, #2594, #2601, #2603, #2607, #2613, #2620, #2625 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2535, #2551 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2358 `Mg <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0) [RHS<=1.3]` | #2300, #2301, #2302, #2465, #2626 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.3 | #2320 `Mg <- (Ca<=0, K<=0, Na<=0, Si<=0.9) [RHS<=1.3]` | #2303, #2306, #2311, #2314, #2318, #2324, #2326, #2329, #2333, #2344, #2407, #2437, #2497, #2509, #2553, #2605 | condizione ridondante × 16 |
| RHS=Mg, soglia 1.3 | #2350 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #2304, #2562, #2564, #2571, #2573, #2600, #2627 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.3 | #2439 `Mg <- (Al<=0.5, Ca<=2, K<=0.3, Na<=0, Si<=0.2) [RHS<=1.3]` | #2307, #2309, #2517, #2519, #2588 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.3 | #2356 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.2) [RHS<=1.3]` | #2308, #2335, #2366, #2406, #2411, #2420, #2422, #2463, #2478, #2518 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2313 `Mg <- (ID<=1, Na<=0.2) [RHS<=1.3]` | #2316, #2426, #2537, #2595, #2628 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2434, #2435, #2444, #2538, #2540, #2541, #2599 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.3 | #2323 `Mg <- (Ca<=1, K<=0.2, Na<=0.1, Si<=0) [RHS<=1.3]` | #2332, #2342, #2369, #2418, #2457, #2468, #2474, #2505, #2520, #2533, #2604 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2330, #2503 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2334 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.3, Type<=1) [RHS<=1.3]` | #2340, #2433 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2336 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Si<=1.2, Type<=2) [RHS<=1.3]` | #2339, #2545 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2614 `Mg <- (Ba<=0, Ca<=0, K<=0, Na<=0) [RHS<=1.3]` | #2337, #2412, #2512, #2549 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2528 `Mg <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1.3]` | #2338 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343, #2425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2348 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=0.5) [RHS<=1.3]` | #2355, #2357, #2359, #2421, #2424, #2447, #2448, #2449, #2452, #2453, #2458, #2470, #2472, #2475, #2547, #2548, #2629, #2630 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.3 | #2353 `Mg <- (Al<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2370, #2410, #2442, #2461, #2501, #2515, #2526, #2559, #2618 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2364 `Mg <- (Al<=0.4, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2417, #2450, #2499, #2511, #2525, #2556, #2617 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2367 `Mg <- (Al<=0, Ca<=2, Na<=0.6, Si<=0.1) [RHS<=1.3]` | #2567 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2372 `Mg <- (Al<=0.8, Ca<=1, Na<=0.2, Si<=0) [RHS<=1.3]` | #2513 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2374 `Mg <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.1, Si<=1) [RHS<=1.3]` | #2379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2399 `Mg <- (Ca<=2, ID<=5, Na<=0, Si<=1.5) [RHS<=1.3]` | #2376, #2380, #2382, #2436, #2456, #2473, #2504, #2539, #2589, #2596, #2619, #2631 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2398 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=1.3]` | #2384 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2385 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.4, Si<=1) [RHS<=1.3]` | #2389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2402 `Mg <- (Ca<=1, ID<=3, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2387 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2391 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.2, Si<=0.2) [RHS<=1.3]` | #2590 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2392 `Mg <- (Al<=0, Ca<=2, ID<=15, Na<=1, Si<=0.2) [RHS<=1.3]` | #2403, #2415, #2563, #2592 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2496 `Mg <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1.3]` | #2393, #2550 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2396, #2479, #2485, #2487, #2493, #2557 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2486, #2507 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2405 `Mg <- (Al<=0, Ba<=1, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=1.3]` | #2560 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2609 `Mg <- (Al<=0, K<=0, Na<=0.1) [RHS<=1.3]` | #2414, #2443, #2498, #2510, #2524, #2555 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2419 `Mg <- (Al<=0, Na<=0.2, Si<=0.2, Type<=1) [RHS<=1.3]` | #2451, #2477, #2506, #2543, #2598 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2428 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.5) [RHS<=1.3]` | #2429, #2546 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2438 `Mg <- (Al<=0, Ca<=1, K<=0.4, Na<=0.4, Si<=1.1) [RHS<=1.3]` | #2445, #2462 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2440 `Mg <- (Al<=0.2, Ca<=1, K<=0.4, Na<=0.6, Si<=0) [RHS<=1.3]` | #2514, #2516 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2530 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2446, #2531, #2597 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2611 `Mg <- (Al<=0.5, Ca<=1, ID<=1, K<=0.1) [RHS<=1.3]` | #2455, #2610 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2459 `Mg <- (Al<=0.5, Ca<=1, Na<=0, Si<=0.8, Type<=3) [RHS<=1.3]` | #2544 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2608 `Mg <- (Al<=0.3, K<=0, Na<=0) [RHS<=1.3]` | #2464, #2502, #2522, #2554 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2471 `Mg <- (Al<=0.6, Ca<=1, Na<=0.2, Si<=0.1, Type<=0) [RHS<=1.3]` | #2591 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2480 `Mg <- (Al<=0.5, Ca<=1, ID<=1, Na<=1.5) [RHS<=1.3]` | #2612 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2481 `Mg <- (Al<=0.1, Ca<=4, ID<=3, Na<=0.4) [RHS<=1.3]` | #2494, #2534, #2552 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2488 `Mg <- (Al<=0.3, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1.3]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2521 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.1) [RHS<=1.3]` | #2527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2523 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Si<=0.4) [RHS<=1.3]` | #2558, #2561, #2565, #2566, #2568, #2569, #2570, #2572, #2574, #2575, #2576, #2577, #2578, #2579, #2580, #2581, #2582, #2583, #2584, #2585, #2586, #2587, #2602, #2606 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2615 `Mg <- (Ca<=4, Fe<=0, ID<=1, Na<=0.9) [RHS<=1.3]` | #2536 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2632, #2633, #2637, #2641, #2643, #2645, #2654, #2659, #2671, #2683, #2689, #2715, #2721, #2727, #2733, #2744 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.2 | #2646 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #2634, #2638, #2640, #2642, #2644, #2647, #2649, #2650, #2651, #2652, #2653, #2660, #2665, #2670, #2676, #2686, #2693, #2699, #2709, #2718, #2724, #2730, #2736, #2747 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2680 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.1, Type<=0) [RHS<=1.2]` | #2635, #2741 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.2 | #2679 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0, Type<=2) [RHS<=1.2]` | #2636, #2692, #2714 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2655 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.3) [RHS<=1.2]` | #2648, #2657, #2658, #2662, #2667, #2673, #2678, #2688, #2698, #2708, #2717, #2723, #2729, #2735, #2737, #2738, #2739 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.2 | #2656 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #2664, #2669, #2675, #2685, #2691, #2696, #2707, #2716, #2722, #2728, #2734, #2745 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2694 `Mg <- (Al<=0.2, K<=0, Na<=0.7, Si<=0) [RHS<=1.2]` | #2661, #2666, #2672, #2677, #2687, #2703, #2711, #2719, #2725, #2731, #2742 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.2 | #2663 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1.2]` | #2668, #2674, #2684, #2690, #2695, #2704, #2712, #2720, #2726, #2732, #2743 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2681 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #2700, #2701, #2702, #2706, #2710, #2713, #2740 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.1 | #2759 `Mg <- (Al<=0, Na<=0, Type<=2) [RHS<=1.1]` | #2748, #2752, #2754, #2756, #2762, #2765, #2769, #2770, #2771, #2774, #2779, #2780, #2785, #2791, #2794, #2795, #2796, #2797, #2802, #2803, #2806, #2810, #2819, #2827, #2834, #2841, #2843, #2848, #2849, #2857, #2861, #2868, #2872, #2875, #2877, #2878, #2879, #2882 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2825 `Mg <- (ID<=3, K<=0.3, Si<=0) [RHS<=1.1]` | #2749, #2750, #2757, #2761, #2763, #2764, #2766, #2767, #2776, #2777, #2778, #2781, #2788, #2798, #2799, #2800, #2801, #2818, #2826, #2832, #2833, #2839, #2842, #2844, #2847, #2856, #2860, #2864, #2869, #2870 | condizione ridondante × 30 |
| RHS=Mg, soglia 1.1 | #2873 `Mg <- (Al<=0, K<=0, Na<=0) [RHS<=1.1]` | #2751, #2753, #2758, #2783, #2786, #2813, #2820, #2828, #2835, #2845, #2851, #2858, #2862 | condizione ridondante × 13 |
| RHS=Mg, soglia 1.1 | #2755 `Mg <- (ID<=2, Si<=0) [RHS<=1.1]` | #2760, #2782, #2789, #2792, #2816, #2822, #2830, #2837, #2840, #2854, #2865, #2866, #2881 | condizione ridondante × 13 |
| RHS=Mg, soglia 1.1 | #2773 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #2768 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2775, #2812, #2815, #2883 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.1 | #2784 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #2790, #2814, #2821, #2829, #2836, #2846, #2855, #2859, #2863, #2874, #2876 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2793 `Mg <- (Fe<=0, ID<=2, Si<=0.1) [RHS<=1.1]` | #2817, #2823, #2831, #2838 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.1 | #2805 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #2807, #2871 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2824 `Mg <- (ID<=2, K<=0.3, Si<=0.1) [RHS<=1.1]` | #2852 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #2887, #2896, #2899, #2902, #2906, #2943, #2951, #2957, #2983, #2992, #3002, #3011, #3025, #3034, #3042, #3050, #3065, #3072, #3075, #3078, #3081, #3084, #3085, #3086, #3087, #3088, #3101, #3104, #3105, #3109, #3110, #3112, #3113, #3115, #3116 | condizione ridondante × 35 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2885, #2914, #2989 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1 | #3014 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, K<=0) [RHS<=1]` | #2888, #2891, #2895, #2898, #2901, #2904, #2907, #2911, #2945, #2952, #2958, #2966, #2972, #2986, #2998, #3007, #3028, #3037, #3045, #3056, #3071, #3074, #3077, #3080, #3103 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2974 `Mg <- (Al<=0, ID<=3) [RHS<=1]` | #2889, #2890, #2892, #2894, #2897, #2900, #2903, #2905, #2908, #2912, #2915, #2917, #2920, #2929, #2938, #2940, #2948, #2954, #2961, #2964, #2969, #2971, #2987, #2999, #3008, #3022, #3029, #3038, #3046, #3057, #3095, #3096, #3107 | condizione ridondante × 33 |
| RHS=Mg, soglia 1 | #2944 `Mg <- (Al<=0, Ca<=2, K<=0.4, Na<=0.6, Si<=0.1) [RHS<=1]` | #2893, #2965, #3062, #3098 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2909 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #2913, #2916, #2919, #2921, #2930, #2939, #2942, #2950, #2956, #2963, #2968, #2970, #2973, #2982, #3004, #3024, #3033, #3041, #3049, #3064, #3099 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 1 | #3091 `Mg <- (ID<=2, K<=0.1, Na<=0.2) [RHS<=1]` | #2910, #3021, #3054 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2918 `Mg <- (Al<=0.2, Ca<=0, Na<=0.8, Si<=0.1) [RHS<=1]` | #2941, #2949, #2955, #2962, #2984, #2996, #3003, #3012, #3026, #3035, #3043, #3052, #3102 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #2976 `Mg <- (Al<=0, ID<=4, K<=0.2) [RHS<=1]` | #2922, #2923, #2924, #2925, #2926, #2927, #2928, #2931, #2932, #2934, #2935, #2936, #2937, #2946, #2953, #2959, #2988, #3000, #3009, #3023, #3032, #3040, #3048, #3063, #3068, #3083, #3094 | condizione ridondante × 27 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2933, #2978, #2994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2947 `Mg <- (Al<=0, Ca<=2, K<=0.3, Na<=1, Si<=0.1) [RHS<=1]` | #2960, #2990, #3001, #3010, #3060, #3117 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3013 `Mg <- (Al<=0, Ba<=0, Ca<=0, K<=0.2) [RHS<=1]` | #2967, #2985, #2997, #3006, #3027, #3036, #3044, #3053, #3070, #3073, #3076, #3079, #3082 | condizione ridondante × 13 |
| RHS=Mg, soglia 1 | #2977 `Mg <- (Al<=0.6, Ca<=4, ID<=1, Na<=0.7) [RHS<=1]` | #2981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2980 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #2991, #3005, #3015, #3031, #3039, #3047, #3061, #3066 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2993 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2995, #3055 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3016 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2) [RHS<=1]` | #3017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3093 `Mg <- (ID<=1, K<=0, Na<=0.9) [RHS<=1]` | #3020 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3030 `Mg <- (Al<=0.2, Ca<=1, ID<=15, K<=0.1, Na<=0.1, Si<=1.5) [RHS<=1]` | #3051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3059 `Mg <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1]` | #3097, #3111 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3092 `Mg <- (ID<=1, K<=0.5, Na<=0.2) [RHS<=1]` | #3067, #3106 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3100 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #3069 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3139 `Mg <- (Al<=0, Na<=0, Type<=0) [RHS<=0.9]` | #3118, #3119, #3120, #3121, #3122, #3123, #3124, #3126, #3127, #3128, #3129, #3130, #3131, #3132, #3133, #3134, #3135, #3136, #3138, #3141, #3143, #3145, #3147, #3156, #3158, #3160, #3162, #3164, #3166, #3172, #3174, #3177, #3179, #3181, #3183, #3185, #3187, #3189, #3191, #3195, #3196, #3197, #3198, #3199, #3200, #3201, #3202, #3203, #3204, #3216, #3256, #3258, #3259, #3262, #3263, #3265, #3266, #3271, #3275, #3279, #3283, #3287, #3291, #3295, #3296, #3298, #3299, #3300, #3302, #3306, #3309, #3310, #3312, #3315, #3318, #3333, #3346, #3353, #3359, #3362, #3369, #3376, #3388, #3401, #3410, #3416, #3425, #3433, #3441, #3449, #3462, #3467, #3468, #3479, #3488, #3489, #3498 | condizione ridondante × 95; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3293 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=0.9]` | #3125, #3396, #3466 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3188 `Mg <- (K<=0, Na<=0, Type<=0) [RHS<=0.9]` | #3137, #3140, #3142, #3144, #3146, #3148, #3157, #3159, #3161, #3163, #3165, #3170, #3173, #3176, #3178, #3180, #3182, #3184, #3186, #3190, #3192, #3215, #3218, #3224, #3225, #3226, #3229, #3231, #3245, #3246, #3253, #3257, #3261, #3269, #3273, #3277, #3281, #3285, #3289, #3308, #3330, #3337, #3347, #3354, #3360, #3366, #3373, #3380, #3397, #3406, #3414, #3423, #3430, #3438, #3446, #3454, #3458, #3474, #3477, #3481, #3482, #3483, #3484, #3491, #3494, #3499, #3500, #3501 | condizione ridondante × 68 |
| RHS=Mg, soglia 0.9 | #3149 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3151 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3242 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3154, #3155, #3221, #3222 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #3167 `Mg <- (Al<=0.2, ID<=13, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3307 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3322 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #3168, #3234, #3326 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3169 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3385 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3320 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3171, #3240, #3311, #3314, #3387, #3399 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.9 | #3175 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3217, #3386 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3417 `Mg <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.9]` | #3193, #3194, #3210, #3230, #3241, #3321, #3335 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.9 | #3247 `Mg <- (Ca<=0, ID<=12, Na<=0.2, Si<=1.1) [RHS<=0.9]` | #3205, #3206, #3207, #3208, #3209, #3211, #3212, #3213, #3214, #3219, #3220, #3227, #3248, #3249, #3250, #3251, #3252, #3254, #3255, #3260, #3268, #3272, #3276, #3280, #3284, #3288, #3292, #3316, #3332, #3341, #3350, #3356, #3363, #3370, #3377, #3389, #3402, #3411, #3420, #3428, #3436, #3444, #3452, #3463, #3478, #3495 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3223 `Mg <- (Al<=0.1, Ca<=1, ID<=15, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3301, #3391, #3394 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3244 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3228 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3232 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3237, #3460 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3459 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3243 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3236 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3238 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3382 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3239 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3349 `Mg <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.9]` | #3264, #3270, #3274, #3278, #3282, #3286, #3290, #3294, #3297, #3303, #3327, #3339, #3355, #3361, #3368, #3375, #3384, #3400, #3407, #3415, #3424, #3432, #3440, #3448, #3461, #3475, #3492 | condizione ridondante × 27 |
| RHS=Mg, soglia 0.9 | #3267 `Mg <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3390 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3304 `Mg <- (Al<=0, Ca<=2, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.9]` | #3464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319, #3325 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3338 `Mg <- (Al<=1, Ca<=1, ID<=4, Si<=0) [RHS<=0.9]` | #3328, #3331, #3351, #3357, #3364, #3371, #3378, #3392, #3403, #3412, #3421, #3429, #3437, #3445, #3453, #3457, #3472, #3485, #3486, #3487, #3504 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.9 | #3336 `Mg <- (Al<=0.5, Ca<=1, ID<=8, Si<=0) [RHS<=0.9]` | #3329, #3342, #3352, #3358, #3365, #3372, #3379, #3395, #3405, #3413, #3422, #3431, #3439, #3447, #3455, #3469, #3480, #3503 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3344 `Mg <- (Ca<=1, ID<=9, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3345, #3383, #3409, #3470 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3348 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #3408 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3367 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #3374, #3381, #3398, #3419, #3427, #3435, #3443, #3451, #3456, #3471, #3490, #3502 | condizione ridondante × 12 |
| RHS=Mg, soglia 0.9 | #3476 `Mg <- (Al<=0, Ba<=0, Ca<=0, Si<=0.3) [RHS<=0.9]` | #3393, #3418, #3426, #3434, #3442, #3450, #3465, #3493 | condizione ridondante × 8 |
| RHS=Mg, soglia 0.8 | #3505 `Mg <- (Al<=0, ID<=15, Na<=0) [RHS<=0.8]` | #3506, #3509, #3510, #3511, #3512, #3513, #3514, #3515, #3516, #3517, #3518, #3519, #3520, #3521, #3522, #3523, #3524, #3527, #3529, #3531, #3532, #3533, #3534, #3535, #3536, #3538, #3539, #3540, #3541, #3542, #3543, #3544, #3545, #3546, #3547, #3548, #3549, #3550, #3551, #3553, #3554, #3555, #3556, #3558, #3559, #3562, #3563, #3564, #3565, #3567, #3568, #3569, #3570, #3571, #3572, #3573, #3574, #3578, #3581, #3582, #3583, #3585, #3586, #3587, #3588, #3589, #3590, #3592, #3595, #3596, #3597, #3598, #3599, #3600, #3601, #3602, #3603, #3604, #3605, #3607, #3608, #3609, #3610, #3611, #3613, #3614, #3615, #3616, #3619, #3620, #3621, #3622, #3623, #3624, #3625, #3626, #3627, #3628, #3629, #3630, #3631, #3632, #3643, #3648, #3649, #3650, #3655, #3658, #3659, #3660, #3666, #3669, #3670, #3671, #3673, #3677, #3678, #3681, #3682, #3683, #3684, #3685, #3686, #3687, #3688, #3689, #3690, #3693, #3694, #3695, #3696, #3697, #3698, #3699, #3700, #3701, #3702, #3703, #3704, #3705, #3708, #3709, #3710, #3711, #3712, #3724, #3725, #3734, #3739, #3740, #3746, #3748, #3749, #3750, #3754, #3755 | condizione ridondante × 149; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Mg, soglia 0.8 | #3507 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #3591, #3737 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3508 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #3526, #3560, #3679 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3525 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #3561 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3528 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #3579, #3716 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3576 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3530 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3577 `Mg <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #3537 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3584 `Mg <- (Al<=0.9, ID<=2, K<=0, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #3552, #3566 | sbilanciata × 2 |
| RHS=Mg, soglia 0.8 | #3593 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #3646, #3747 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3706 `Mg <- (K<=0, Na<=0, Si<=0) [RHS<=0.8]` | #3606, #3612, #3617, #3618, #3633, #3634, #3635, #3636, #3638, #3639, #3640, #3641, #3644, #3645, #3652, #3653, #3654, #3657, #3661, #3662, #3663, #3664, #3665, #3667, #3668, #3672, #3676, #3691, #3692, #3713, #3715, #3718, #3719, #3720, #3722, #3723, #3726, #3728, #3729, #3730, #3731, #3735, #3736, #3751, #3752, #3753 | condizione ridondante × 46 |
| RHS=Mg, soglia 0.8 | #3733 `Mg <- (Al<=0, ID<=5, K<=0) [RHS<=0.8]` | #3637, #3642, #3714, #3727, #3732 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.8 | #3741 `Mg <- (Al<=0.7, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3647, #3656, #3744 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3651 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3674, #3680 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #3721 `Mg <- (Al<=0.5, Ca<=1, ID<=1, K<=0) [RHS<=0.8]` | #3707, #3717, #3738 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3742 `Mg <- (Al<=0.1, ID<=1, Na<=1.5, Si<=0.9) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3766 `Mg <- (ID<=3, K<=0.1, Si<=0) [RHS<=0.7]` | #3756, #3757, #3758, #3759, #3760, #3764, #3768, #3770, #3771, #3772, #3773, #3774, #3775, #3776, #3777, #3778, #3779, #3780, #3782, #3783, #3784, #3785, #3786, #3787, #3788, #3789, #3790, #3791, #3792, #3793, #3795, #3796, #3798, #3799, #3800, #3801, #3804, #3805, #3807, #3808, #3812, #3814, #3818, #3819, #3821, #3822, #3824, #3825, #3827, #3828, #3829, #3830, #3831, #3832, #3833, #3834, #3835, #3838, #3839, #3841, #3842, #3844, #3845, #3846, #3847, #3850, #3854, #3859, #3860, #3861, #3862, #3863, #3864, #3865, #3866, #3867, #3868, #3878, #3880, #3882, #3883, #3886, #3889, #3892, #3893, #3894, #3896, #3902, #3903, #3907, #3909, #3910, #3912, #3914, #3915 | condizione ridondante × 91; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #3761 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.4) [RHS<=0.7]` | #3849, #3869 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #3763 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3794, #3803 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3767, #3769, #3781, #3817, #3858, #3904, #3913 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3802 `Mg <- (Al<=0.4, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.7]` | #3916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3815 `Mg <- (Al<=0.2, ID<=3, Si<=0) [RHS<=0.7]` | #3806, #3809, #3820, #3823, #3826, #3853, #3873, #3890, #3918 | condizione ridondante × 9 |
| RHS=Mg, soglia 0.7 | #3810 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3900 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3811 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3813 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #3816, #3848, #3891 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3851 `Mg <- (Ca<=0, ID<=8, Na<=0.2, Si<=1.1) [RHS<=0.7]` | #3836, #3837, #3840, #3843, #3855, #3856, #3870, #3871, #3874, #3875, #3876, #3877, #3879, #3881, #3884, #3917 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3887, #3888, #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3895 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3901 `Mg <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #3923 `Mg <- (Ca<=0, ID<=8, K<=0.1, Na<=0) [RHS<=0.6]` | #3919, #3920, #3921, #3922, #3924, #3925, #3927, #3929, #3931, #3933, #3935, #3937, #3939, #3941, #3943, #3945, #3947, #3949, #3951, #3953, #3955, #3957, #3959, #3961, #3962, #3963, #3964, #3965, #3966, #3967, #3968, #3969, #3970, #3971, #3972, #3973, #3976, #3978, #3980, #3982, #3984, #3985, #3987, #3989, #3991, #3993, #3995, #3997, #3999, #4001, #4003, #4005, #4010, #4012, #4014, #4017, #4020, #4022, #4025, #4027, #4029, #4031, #4033, #4035, #4038, #4040, #4042, #4043, #4044, #4045, #4047, #4050, #4054 | condizione ridondante × 59; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=Mg, soglia 0.6 | #3926 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #3928, #3930, #3932, #3934, #3936, #3938, #3940, #3942, #3944, #3946, #3948, #3950, #3952, #3954, #3956, #3958, #3960, #3975, #3977, #3979, #3981, #3983, #3986, #3988, #3990, #3992, #3994, #3996, #3998, #4000, #4002, #4004, #4008, #4011, #4013, #4015, #4019, #4021, #4023, #4026, #4032, #4037, #4039, #4041, #4046, #4049, #4053 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=Mg, soglia 0.6 | #4016 `Mg <- (Ca<=0, ID<=14, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4006, #4007, #4009, #4018, #4024, #4028, #4030, #4034, #4036, #4048, #4051 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.5 | #4055 `Mg <- (Al<=0, ID<=6, Na<=0) [RHS<=0.5]` | #4056, #4057, #4058, #4059, #4060, #4064, #4065, #4066, #4068, #4071, #4075, #4079, #4083, #4087, #4092, #4096, #4100, #4102, #4103, #4104, #4105, #4106, #4107, #4108, #4109, #4110, #4114, #4115, #4116, #4117, #4119, #4120, #4132, #4136, #4140, #4141, #4144, #4148, #4152, #4157, #4163, #4168, #4173, #4181, #4185, #4189, #4195, #4197, #4204, #4209, #4212, #4213, #4214, #4215, #4216, #4217, #4219, #4222, #4223, #4224, #4231, #4235, #4236, #4238, #4240, #4241, #4242, #4243, #4244, #4245 | condizione ridondante × 65; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.5 | #4061 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.5]` | #4220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4143 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #4062, #4113, #4121, #4122, #4125, #4192, #4200, #4203, #4211 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4063 `Mg <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.5]` | #4128, #4174 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4228 `Mg <- (ID<=5, Na<=0, Si<=0.1) [RHS<=0.5]` | #4067, #4073, #4077, #4081, #4085, #4089, #4094, #4098, #4129, #4133, #4137, #4145, #4149, #4153, #4159, #4164, #4169, #4176, #4182, #4186, #4190, #4201, #4208 | condizione ridondante × 23 |
| RHS=Mg, soglia 0.5 | #4142 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #4069, #4118, #4180 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #4206 `Mg <- (Ca<=0, Na<=0, Si<=0) [RHS<=0.5]` | #4070, #4074, #4078, #4082, #4086, #4090, #4095, #4099, #4130, #4134, #4138, #4146, #4150, #4154, #4161, #4165, #4171, #4178, #4183, #4187, #4198, #4210, #4230 | condizione ridondante × 23 |
| RHS=Mg, soglia 0.5 | #4226 `Mg <- (ID<=6, Na<=0.1, Si<=0) [RHS<=0.5]` | #4072, #4076, #4080, #4084, #4088, #4093, #4097, #4101, #4131, #4135, #4139, #4147, #4151, #4156, #4162, #4166, #4172, #4179, #4184, #4188, #4199, #4207, #4233 | condizione ridondante × 23 |
| RHS=Mg, soglia 0.5 | #4126 `Mg <- (Al<=0.9, ID<=2, K<=0, Na<=0.5, Si<=0.7) [RHS<=0.5]` | #4091 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4112 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #4123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4170 `Mg <- (Ca<=0, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4155, #4158, #4160, #4167, #4177, #4194, #4196, #4202, #4205, #4239 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4193 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4218 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4249 `Mg <- (ID<=6, K<=0, Na<=0) [RHS<=0.4]` | #4246, #4247, #4248, #4250, #4251, #4252, #4253, #4254, #4255, #4256, #4257, #4258, #4259, #4260, #4261, #4262, #4263, #4265, #4266, #4267, #4268, #4269, #4270, #4272, #4273, #4274, #4275, #4276, #4277, #4278, #4279, #4281, #4282, #4283, #4284, #4286, #4288, #4289, #4301, #4302, #4303 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4298 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4264 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #4271 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #4292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4290 `Mg <- (Al<=0.7, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #4280, #4305 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4285 `Mg <- (Fe<=0, ID<=1, Si<=0.1) [RHS<=0.4]` | #4293, #4294, #4295, #4296, #4304 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.4 | #4300 `Mg <- (Ca<=4, ID<=2, Na<=0) [RHS<=0.4]` | #4307 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4314 `Mg <- (ID<=1, Si<=0) [RHS<=0.3]` | #4308, #4309, #4310, #4311, #4312, #4315, #4316, #4317, #4318, #4319, #4320, #4321, #4322, #4323, #4324, #4325, #4326, #4327, #4328, #4329, #4331, #4334, #4337, #4343, #4344, #4348, #4353, #4358, #4362, #4366, #4369, #4374, #4378, #4383, #4385, #4390, #4404 | condizione ridondante × 37 |
| RHS=Mg, soglia 0.3 | #4313 `Mg <- (Ca<=2, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #4375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4345 `Mg <- (ID<=1, Na<=0) [RHS<=0.3]` | #4330, #4333, #4336, #4342, #4349, #4355, #4359, #4363, #4372, #4376, #4379, #4384, #4401 | condizione ridondante × 13 |
| RHS=Mg, soglia 0.3 | #4332 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #4351, #4373, #4386, #4387, #4397, #4398 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #4335 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #4388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4380 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4339 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=0.3]` | #4347, #4352, #4357, #4361, #4365, #4368, #4371, #4393, #4394, #4405, #4406, #4407, #4408, #4409, #4410, #4411 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Mg, soglia 0.3 | #4341 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4391 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #4346, #4350, #4356, #4360, #4364, #4367, #4370, #4377, #4382, #4412, #4414 | condizione ridondante × 11 |
| RHS=Mg, soglia 0.3 | #4415 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4354 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4389 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #4413 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4396 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #4392 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4399 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #4400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4490 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #4416, #4417, #4449 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #4420 `Mg <- (Ca<=0, ID<=5, K<=0, Na<=0) [RHS<=0.2]` | #4418, #4422, #4424, #4426, #4428, #4430, #4432, #4434, #4436, #4438, #4440, #4442, #4453, #4455, #4457, #4459, #4464, #4466, #4468, #4470, #4487, #4494 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.2 | #4485 `Mg <- (ID<=1, Na<=0.5, Si<=0) [RHS<=0.2]` | #4419, #4421, #4423, #4425, #4427, #4429, #4431, #4433, #4435, #4437, #4439, #4441, #4443, #4444, #4445, #4446, #4448, #4450, #4451, #4452, #4454, #4456, #4458, #4460, #4465, #4467, #4469, #4471, #4472, #4473, #4474, #4475, #4476, #4477, #4478, #4479, #4480, #4482, #4483, #4484, #4486, #4489, #4491, #4492, #4493, #4495, #4497, #4498 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.2 | #4447 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #4461, #4462, #4463, #4481, #4500 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.2 | #4488 `Mg <- (Al<=0.5, ID<=2, Na<=0, Si<=0.5) [RHS<=0.2]` | #4496 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #4504 `Mg <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #4501, #4502, #4503, #4505, #4506, #4507, #4508, #4509, #4510, #4511, #4512, #4513, #4515, #4516, #4517, #4518, #4519, #4520, #4521, #4522, #4523, #4524, #4525, #4526, #4527, #4528, #4529, #4530, #4531, #4532, #4533, #4534, #4535, #4536, #4537, #4538, #4539, #4540, #4541, #4542, #4543, #4544, #4545, #4546, #4547, #4548, #4549, #4550, #4551, #4552, #4553, #4554, #4555, #4556, #4557, #4558, #4559, #4560, #4562, #4563, #4564, #4566, #4568, #4569, #4570, #4571, #4572, #4573, #4575, #4577 | condizione ridondante × 65; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.1 | #4561 `Mg <- (Al<=0.5, ID<=1, Na<=0, Si<=0.5) [RHS<=0.1]` | #4574, #4576 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #4565 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #4567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0 | #4579 `Mg <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #4578, #4580, #4581, #4582, #4583, #4584, #4585, #4586, #4587, #4588, #4589, #4590, #4591 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4657, #4674, #4690, #4692, #4709, #4721, #4737, #4764, #4771, #4785, #4786, #4788, #4791, #4821 | condizione ridondante × 15 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4595, #4597, #4598, #4621, #4622, #4697, #4710, #4711, #4716, #4740, #4753, #4754, #4756, #4766, #4797, #4798 | condizione ridondante × 16 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596, #4675, #4739 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4599 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #4628, #4735, #4778, #4799 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4655 `Al <- (Ca<=3, ID<=2, Mg<=0.8) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4687, #4715, #4767, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4701, #4712, #4742, #4751, #4773, #4789 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4603, #4713, #4714 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4640, #4680, #4719, #4729, #4731, #4732, #4734, #4736, #4741, #4747, #4748, #4749, #4813 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4608, #4780 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4610 `Al <- (Ba<=0, Ca<=5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4678, #4694 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4611, #4619, #4633, #4635, #4670, #4671, #4704, #4725, #4800, #4808, #4809, #4815 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4777 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1.5]` | #4612 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4613, #4728 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4614, #4620, #4623, #4682, #4683, #4720, #4726, #4730, #4803, #4814 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4615 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4688 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4664 `Al <- (Ba<=1, ID<=13, Na<=0.2) [RHS<=1.5]` | #4617 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4627 `Al <- (Ba<=0, ID<=8, Si<=1) [RHS<=1.5]` | #4618, #4624, #4691, #4723, #4752, #4755, #4816 | condizione ridondante × 7 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4654, #4738, #4782 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4626 `Al <- (Ba<=0, Ca<=3, ID<=7, Mg<=1.5) [RHS<=1.5]` | #4695, #4819 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4707 `Al <- (Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #4631, #4702, #4703, #4705, #4812 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4776 `Al <- (Ca<=0, Na<=0.5, Type<=1) [RHS<=1.5]` | #4632, #4779, #4794 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4792 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8) [RHS<=1.5]` | #4636, #4637 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4639 `Al <- (K<=1.2, Na<=0.6, Type<=0) [RHS<=1.5]` | #4641, #4676, #4699, #4727, #4759, #4774 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4642, #4661 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4643 `Al <- (ID<=15, K<=1.1, Na<=0.7, Type<=0) [RHS<=1.5]` | #4672, #4684, #4685, #4696, #4770 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4648, #4689 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4765 `Al <- (ID<=7, K<=1, Na<=0.7) [RHS<=1.5]` | #4650, #4659, #4686, #4724, #4790, #4823, #4825 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4658 `Al <- (Ba<=0, Ca<=5, ID<=8, Na<=0.7) [RHS<=1.5]` | #4722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4784 `Al <- (Ca<=3, ID<=3, K<=1) [RHS<=1.5]` | #4662, #4772 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4663 `Al <- (Ba<=0, Si<=1, Type<=0) [RHS<=1.5]` | #4677, #4761, #4807 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4700 `Al <- (Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.5]` | #4818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4796 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #4830 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4910 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #4831 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4938 `Al <- (ID<=13, Na<=0.2, Si<=1.4) [RHS<=1.4]` | #4836, #4885, #4893, #4920, #4929 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4934 `Al <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4840, #4860, #4877 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4857 `Al <- (Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #4841 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4842, #4849, #4880, #4881, #4917, #4919, #4946 | condizione ridondante × 7 |
| RHS=Al, soglia 1.4 | #4890 `Al <- (ID<=15, Mg<=0.2, Na<=0) [RHS<=1.4]` | #4843, #4899 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4863 `Al <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.4]` | #4844, #4921 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4845, #4847, #4859, #4905 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4856 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.8) [RHS<=1.4]` | #4846 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4902 `Al <- (Ca<=2, Na<=0.2, Si<=0.1, Type<=5) [RHS<=1.4]` | #4850, #4864, #4867, #4924, #4931 | sbilanciata × 5 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4862, #4878, #4907, #4925, #4927, #4932 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4854 `Al <- (Ba<=0, K<=0.5, Na<=0.2, Si<=0.7) [RHS<=1.4]` | #4942 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4941 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4866 `Al <- (Ca<=0, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=1.4]` | #4911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944, #4945 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4895 `Al <- (ID<=15, K<=1.5, Na<=0) [RHS<=1.4]` | #4935, #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4939 `Al <- (ID<=13, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #4896, #4936 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4903 `Al <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.4]` | #4922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4912 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.8) [RHS<=1.4]` | #4943 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4913, #4933 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4958, #4959, #4970, #4985, #4992, #5005, #5037, #5056, #5075 | condizione ridondante × 9 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4963 `Al <- (Ba<=1, Mg<=0.2, Na<=0, Type<=4) [RHS<=1.3]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4965 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.3]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4991 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=0.3) [RHS<=1.3]` | #4966, #5007, #5042 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5013 `Al <- (Ca<=2, K<=0.9, Na<=0, Type<=3) [RHS<=1.3]` | #4967, #4975, #4976, #4977, #4987, #4988, #5045, #5078, #5088, #5092 | condizione ridondante × 8; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4972 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5046 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #4974, #5041, #5064 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5016 `Al <- (Ca<=1, K<=0.7, Na<=0.3, Type<=1) [RHS<=1.3]` | #4978, #4993, #5031, #5033, #5089 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4979, #4980, #5015, #5018, #5020 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #4983 `Al <- (Ba<=0, K<=0.9, Na<=0, Si<=1.5) [RHS<=1.3]` | #4990, #5055, #5063, #5065, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5024, #5030, #5032, #5061 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4986 `Al <- (Ca<=0, Mg<=1.5, Na<=0.2) [RHS<=1.3]` | #5004, #5026, #5027, #5034, #5053, #5066, #5071, #5077 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5008 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #5082 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #5039, #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5012 `Al <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #5017, #5090 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5029 `Al <- (Ba<=1, ID<=2, Na<=0.3) [RHS<=1.3]` | #5022, #5058 | sbilanciata × 2 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5091 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5038 `Al <- (Ca<=2, Na<=0, Si<=0.4, Type<=4) [RHS<=1.3]` | #5062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5048 `Al <- (Ca<=1, ID<=15, Si<=0.4) [RHS<=1.3]` | #5049, #5057 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5131 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #5094, #5155 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5231 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5099 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5110, #5121, #5123, #5126, #5142, #5145, #5146, #5181, #5184, #5187, #5224, #5226, #5228, #5244, #5250 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5100, #5106, #5120, #5130, #5144, #5198 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5107, #5108, #5124, #5125, #5200 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5103, #5105, #5202 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5205 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #5112, #5172 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5220 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5158 `Al <- (K<=0.5, Na<=0.2, Si<=0) [RHS<=1.2]` | #5116, #5159, #5173 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5248 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5174 `Al <- (Na<=0.1, Si<=1.5, Type<=0) [RHS<=1.2]` | #5127, #5199, #5217 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5241 `Al <- (Ca<=1, ID<=15, Na<=0.2) [RHS<=1.2]` | #5129, #5157 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5132 `Al <- (Ba<=1, Ca<=3, ID<=15, Na<=0) [RHS<=1.2]` | #5189, #5204 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5239 `Al <- (Ba<=0, ID<=15, Na<=0.2, Si<=1.5) [RHS<=1.2]` | #5133, #5191 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5134, #5190, #5238 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5135 `Al <- (Ca<=1, K<=0.4, Si<=0, Type<=3) [RHS<=1.2]` | #5221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5153 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #5137, #5225, #5229 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5141 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5154, #5162, #5185 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5192, #5193 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5195, #5209 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5161 `Al <- (Ba<=0, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1.2]` | #5233, #5234 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5163, #5164, #5188, #5203, #5206, #5208 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5210 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5166 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5175, #5227 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5247 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.6, Si<=0.3) [RHS<=1.2]` | #5182 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397, #5511 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5513 `Al <- (ID<=9, Na<=0.2, Si<=1.4) [RHS<=1.1]` | #5253, #5267, #5398, #5401, #5403, #5465 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5325 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1) [RHS<=1.1]` | #5254, #5266, #5307, #5342, #5349 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5343 `Al <- (Ca<=3, ID<=2, Na<=0.3, Type<=1) [RHS<=1.1]` | #5256, #5308 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5350, #5413, #5454, #5510 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5336, #5423 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5260 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #5299 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5261, #5275, #5311, #5405, #5444, #5482, #5485, #5490 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5262 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5283, #5387, #5389, #5443, #5483 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5428 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #5263, #5264, #5269, #5276, #5280, #5281, #5292, #5312, #5380, #5388, #5395, #5406, #5424, #5494 | condizione ridondante × 14 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5467, #5489 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5271 `Al <- (Ca<=0, Mg<=1.5, Na<=1.1, Si<=0.3) [RHS<=1.1]` | #5435, #5436 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5273, #5313, #5332, #5334, #5524 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5278 `Al <- (Ca<=1, Mg<=0.4, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5486, #5491, #5493 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5282 `Al <- (Ca<=0, Mg<=1.4, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #5333, #5338, #5385, #5390, #5396, #5492 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5287 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #5362, #5365 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5288 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #5358, #5450 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5522 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5291 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #5495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5462 `Al <- (Ba<=0, K<=0.5, Si<=0.6, Type<=0) [RHS<=1.1]` | #5293, #5377 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5487 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5347 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.1]` | #5297 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5348 `Al <- (Ba<=0, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5298, #5420, #5429 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5368 `Al <- (Ba<=1, Mg<=0.3, Na<=0, Si<=0.2) [RHS<=1.1]` | #5300, #5497 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5375 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #5303, #5416, #5448, #5473, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5506 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5305 `Al <- (ID<=10, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5509 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.1]` | #5310, #5411 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5359, #5445 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5331, #5355, #5370, #5371, #5373, #5407, #5439, #5469, #5470 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5320 `Al <- (Ca<=1, ID<=15, K<=0.4, Si<=0.4) [RHS<=1.1]` | #5327, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5326 `Al <- (Ca<=1, ID<=11, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #5321, #5330 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5337, #5500 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5374, #5505 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5461 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5346, #5379, #5422 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5354 `Al <- (Ba<=1, ID<=13, Mg<=0, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #5457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5357, #5419, #5452, #5453, #5475 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5363 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.5, Type<=3) [RHS<=1.1]` | #5421, #5433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5378 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #5394 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5381 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #5392 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5521 `Al <- (Ba<=0, Ca<=1, K<=0.1, Na<=1, Si<=0.3) [RHS<=1.1]` | #5383, #5528 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5386 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.5, Si<=0.6, Type<=4) [RHS<=1.1]` | #5391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5404 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5438 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5499 `Al <- (Mg<=0.7, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5409, #5417, #5426, #5432, #5449, #5478, #5481, #5502 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5410 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5441, #5508 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5415 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5456 `Al <- (Ba<=0, ID<=11, K<=1.5, Mg<=1.5, Na<=0.3) [RHS<=1.1]` | #5442, #5459 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5842 `Al <- (Ca<=2, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5530, #5800, #5808, #5819 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5841 `Al <- (Ca<=2, ID<=3, Mg<=1.5, Si<=0.4) [RHS<=1]` | #5531, #5600, #5685, #5818, #5862 | sbilanciata × 5 |
| RHS=Al, soglia 1 | #5532 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5653, #5723, #5843 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5652 `Al <- (Ca<=2, ID<=13, K<=0.4, Mg<=1.5, Na<=0.2) [RHS<=1]` | #5534, #5696, #5790 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #5603 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.7) [RHS<=1]` | #5536, #5650, #5683, #5857 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5537 `Al <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5613, #5656, #5784, #5891 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5538 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5893 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5733, #5763, #5806, #5848, #5852 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5681 `Al <- (Ca<=2, ID<=12, K<=0.7, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5665, #5674, #5680, #5682, #5690, #5760, #5798, #5801, #5825 | sbilanciata × 7; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5542 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.3) [RHS<=1]` | #5546, #5578, #5614, #5620, #5644, #5736, #5836 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5860 `Al <- (Ca<=2, Na<=0, Si<=0.2) [RHS<=1]` | #5544, #5545, #5570, #5582, #5645, #5687 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #5865 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5547, #5769, #5770 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5548, #5730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5888 `Al <- (ID<=4, Na<=0.2, Si<=1.4) [RHS<=1]` | #5549, #5584, #5585, #5794, #5858 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5551, #5555, #5557, #5711, #5753 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5610 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #5552, #5593, #5679, #5754, #5759 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5553 `Al <- (ID<=15, Na<=1, Si<=0, Type<=0) [RHS<=1]` | #5821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5717 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #5554, #5755, #5781, #5823, #5890 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5750, #5812 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5743 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #5561, #5563, #5590, #5706, #5741, #5746, #5774, #5831, #5833, #5835, #5878 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5839 `Al <- (Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #5566 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5622 `Al <- (Ca<=2, ID<=2, Si<=0.4) [RHS<=1]` | #5571, #5634, #5716 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5615 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5573, #5826 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5849 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5577 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #5705 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5591 `Al <- (Ca<=6, K<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #5626, #5734 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5691, #5751, #5761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5598 `Al <- (Ca<=1, ID<=13, K<=0, Si<=0.6) [RHS<=1]` | #5595, #5693, #5694, #5752, #5762 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5599, #5675, #5678, #5722, #5726, #5757, #5799, #5811, #5824, #5861 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Al, soglia 1 | #5815 `Al <- (ID<=7, K<=1.2, Na<=0.6, Si<=0.4) [RHS<=1]` | #5601, #5647, #5658, #5872 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5604, #5869 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5617, #5677, #5689, #5727, #5796 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5692, #5710 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5651, #5695, #5731, #5789 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5619 `Al <- (ID<=12, K<=1.2, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #5673, #5797 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5777 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #5621, #5686 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5625 `Al <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5864 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5635, #5664 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5636 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.6) [RHS<=1]` | #5721 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5655 `Al <- (Ba<=0, ID<=15, Mg<=1.5, Na<=0.1, Si<=1.4) [RHS<=1]` | #5637, #5640, #5657, #5662, #5780, #5783, #5786 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5639 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #5700, #5776 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5643 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1) [RHS<=1]` | #5748 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648, #5813 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5720 `Al <- (ID<=7, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=1]` | #5649, #5791, #5817 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5659 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #5661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5666, #5668, #5670, #5735, #5737, #5739, #5747, #5775, #5805, #5807, #5838, #5859, #5881 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5667 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.4, Type<=3) [RHS<=1]` | #5671, #5672, #5738, #5740, #5785 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5803, #5828, #5851 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5712, #5718 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5782 `Al <- (ID<=6, Mg<=1.5, Si<=0.2) [RHS<=1]` | #5713 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5886 `Al <- (ID<=10, Na<=0.2, Si<=0.4) [RHS<=1]` | #5719 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5728 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #5725, #5758 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5863 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #5764 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5765, #5768, #5788 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5767 `Al <- (Ba<=0, ID<=15, K<=0.4, Na<=0.3, Si<=0.7) [RHS<=1]` | #5766, #5787 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5779 `Al <- (K<=1.5, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5844 `Al <- (Ca<=1, ID<=12, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5822, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #6075, #6149, #6326 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5935 `Al <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=0.9]` | #5895, #6055, #6061, #6077, #6151, #6327 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5937 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #5896, #6060, #6180, #6185, #6224, #6310, #6338 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6065, #6071, #6259 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6252 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #5900, #6078 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5901 `Al <- (ID<=10, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #6067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6376 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5903 `Al <- (ID<=15, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #5988, #6070, #6096, #6300 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5906 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #6126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5907 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #5911, #6368 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #5909, #6125 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6268 `Al <- (ID<=10, Mg<=0.2, Na<=0) [RHS<=0.9]` | #5910, #5920, #5956, #6142, #6297 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #6108, #6191, #6210, #6228, #6278, #6340, #6346 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6350 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6216 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #5914, #5915, #5987 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5916 `Al <- (Ca<=2, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.9]` | #5989, #6231 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5917, #5929, #5931, #5990, #6233 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5980 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5919 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #5978 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6001 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #5922, #5923 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6146 `Al <- (ID<=8, K<=0.3, Si<=0) [RHS<=0.9]` | #5927, #5938, #5942, #5948, #5955, #6011, #6128, #6204, #6247, #6305, #6308, #6323, #6336, #6339, #6378 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6175 `Al <- (Ca<=2, ID<=7, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #5932, #6064, #6234 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5934 `Al <- (ID<=2, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #6053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #5999, #6222 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5939, #6130, #6133, #6161, #6226, #6370 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #5940 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5946 `Al <- (Ca<=1, Mg<=1.5, Na<=0, Si<=0.5) [RHS<=0.9]` | #5957, #6100, #6194 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5951 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #6292 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5954 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144, #6383 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5961 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #6360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6014 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #5962, #6312 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6015 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #5963, #6313 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #5964 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6112, #6244 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5965, #5972, #6016, #6017, #6018, #6122, #6317 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #6243 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #5967, #6019, #6020, #6201, #6239, #6318 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #5968 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #6319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5975 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #6314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6150 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5983, #5984, #6166 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6181 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #5985, #6182 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6076 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5986 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5991 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #6109, #6190, #6199, #6240, #6276, #6277, #6345 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5994 `Al <- (Ca<=1, K<=0.2, Si<=0, Type<=3) [RHS<=0.9]` | #6038, #6102 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5995 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #6212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5996 `Al <- (ID<=15, K<=0, Mg<=0.1, Si<=0.4, Type<=0) [RHS<=0.9]` | #6223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6187 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #5997, #6225 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6269, #6342, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6274 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6285 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6010, #6091, #6354 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6242 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6013, #6073, #6089, #6171, #6344 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6021, #6104 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023, #6105 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6045 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #6041, #6389 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6057 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6056, #6059 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6058 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6062 `Al <- (ID<=7, K<=1.2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #6087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6173 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6063, #6083, #6172 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6068 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6165, #6367, #6369 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6080 `Al <- (Ba<=1, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6072, #6170, #6255 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6074 `Al <- (Ca<=2, ID<=13, K<=0.4, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6258 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6254 `Al <- (Ba<=0, ID<=10, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #6079, #6081 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6082 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6256, #6260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6085 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6302 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6086 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #6311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6195 `Al <- (Ba<=1, K<=0, Na<=0, Si<=1.3, Type<=3) [RHS<=0.9]` | #6113 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6114 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.2, Type<=4) [RHS<=0.9]` | #6359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6119, #6135, #6283 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6245 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #6124, #6246, #6388 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6129 `Al <- (ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #6371 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6131 `Al <- (ID<=10, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6134, #6250 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #6203, #6208 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6162 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #6189, #6217 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6334 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6167, #6188, #6218, #6372, #6373, #6387 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6186 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #6236 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6193 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6241, #6343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6261 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6322 `Al <- (Mg<=1.5, Na<=0.2, Si<=0) [RHS<=0.9]` | #6263 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6271 `Al <- (ID<=7, K<=1.5, Na<=0) [RHS<=0.9]` | #6366, #6381 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6284 `Al <- (ID<=8, K<=0.3, Na<=1.5, Si<=0.1) [RHS<=0.9]` | #6286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6430, #6531, #6706 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6391 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=0.8]` | #6432, #6433, #6434, #6441, #6459, #6461, #6494, #6496, #6507, #6509, #6510, #6514, #6557, #6594, #6595, #6633, #6635, #6665, #6696, #6715, #6718, #6723, #6726 | a parità di distanza, si tiene la prima nell'ordine del file × 12; condizione ridondante × 11 |
| RHS=Al, soglia 0.8 | #6393 `Al <- (ID<=15, K<=0, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.8]` | #6537, #6587 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6394 `Al <- (ID<=15, K<=0.3, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.8]` | #6536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6584 `Al <- (ID<=7, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.8]` | #6395, #6396, #6538 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6397 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6400, #6624, #6647 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6402, #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6472 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #6401, #6415, #6450, #6474, #6524, #6565, #6567, #6622, #6701 | condizione ridondante × 9 |
| RHS=Al, soglia 0.8 | #6742 `Al <- (Ca<=2, ID<=15, Na<=0) [RHS<=0.8]` | #6403, #6473, #6502, #6503, #6504, #6549, #6616, #6639, #6657, #6677, #6678, #6731, #6737 | condizione ridondante × 13 |
| RHS=Al, soglia 0.8 | #6599 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6404, #6420, #6465 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6421, #6466 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6592 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6406, #6419, #6464, #6611 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6407, #6422 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6602 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #6408, #6467, #6642 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6603 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6409, #6411, #6426, #6428, #6429, #6468, #6470, #6528, #6530, #6533, #6535, #6555, #6608, #6614, #6644 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Al, soglia 0.8 | #6609 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6410, #6427, #6469, #6534 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6414 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6545, #6586, #6636, #6707, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6607 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6598 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6418 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6721 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #6424, #6479, #6525, #6543, #6544, #6588, #6630, #6682, #6683, #6728 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #6694 `Al <- (Ca<=1, K<=0, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6425 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6436 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #6666, #6709 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6437 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6446, #6572, #6652 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6447 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #6619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6448 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6566, #6623, #6698 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6521 `Al <- (Ba<=0, Ca<=1, ID<=15, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=0.8]` | #6453, #6471, #6519, #6520, #6522 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6454 `Al <- (Ba<=1, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #6492, #6710 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6455 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #6540, #6629 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6523 `Al <- (Ba<=1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #6458, #6495, #6618, #6621, #6675, #6717 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6558 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6460, #6651 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6477, #6585, #6617, #6672, #6693 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6480 `Al <- (Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.8]` | #6631, #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6669, #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6483 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #6688, #6733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6732 `Al <- (Ba<=1, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6484, #6687 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6690 `Al <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6485, #6680, #6735 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6500, #6556, #6673 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6738 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6487, #6569, #6640 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6692 `Al <- (ID<=15, K<=1.3, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6490, #6740 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6620 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #6491 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6497 `Al <- (K<=0.3, Mg<=1.5, Na<=0.3, Si<=0, Type<=1) [RHS<=0.8]` | #6498, #6719 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6499 `Al <- (ID<=15, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #6568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6667, #6727 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6648 `Al <- (K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.8]` | #6539, #6606 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6541 `Al <- (Ba<=1, ID<=13, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #6660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6546 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6551, #6705 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6554 `Al <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6610, #6615 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6562 `Al <- (Ba<=1, ID<=1, Si<=0.1, Type<=0) [RHS<=0.8]` | #6632, #6689, #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6627 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #6574, #6653 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6576 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6582, #6679 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6577 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #6580, #6681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6605 `Al <- (Ca<=2, ID<=13, Mg<=0.1, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #6659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6612 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #6613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6658, #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6695 `Al <- (Ca<=1, K<=0.1, Mg<=1.4, Na<=0.5, Si<=0) [RHS<=0.8]` | #6697, #6702 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6747 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #6778, #6781, #6895, #6923, #7116 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6779, #6782, #6916, #7102 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6753 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6822 `Al <- (Ba<=0, Ca<=1, ID<=15, Na<=0) [RHS<=0.7]` | #6755, #6818, #6865, #6866, #6890, #6891, #6936, #6949, #6950, #6952, #6976, #6977, #6978, #7008, #7020, #7032, #7057, #7072, #7128 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6848 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #6758, #6769, #6810, #6987 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6990 `Al <- (Ca<=1, ID<=13, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #6759, #6766, #6773, #6811, #7034 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #6991 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6760, #6767, #6812 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6897 `Al <- (ID<=15, K<=1.3, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6761, #6768, #6770, #6776, #6813, #6930, #6992, #6994 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #7121, #7143 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6772 `Al <- (ID<=13, K<=1.3, Mg<=0, Na<=0.2, Si<=0.4, Type<=0) [RHS<=0.7]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7114 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #6774, #6824, #6900, #6913, #6929, #7119 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #6783 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.7]` | #7052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6788 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #6971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6873 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.7]` | #6789, #6790, #6792, #7061 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6884 `Al <- (Ba<=0, Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #6794, #6795, #6817, #6831, #6872 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6888 `Al <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.2, Na<=0.7, Si<=0.1) [RHS<=0.7]` | #6796, #6797, #6819, #6820, #6832, #6876, #6877, #6878, #6889 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #7011 `Al <- (K<=0, Na<=0, Si<=0.7, Type<=0) [RHS<=0.7]` | #6803, #6847, #6851, #7104 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6805 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #6850, #7107 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #6970 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6808 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #7013, #7142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7047 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #6814, #7100, #7101 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6927 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6816, #6883 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6858 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #6826, #6914, #6931, #7120 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6965, #7018, #7076 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #6911, #6943, #7019, #7092, #7122 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #7055, #7138 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6833 `Al <- (Ca<=2, ID<=15, Na<=0, Si<=0.7) [RHS<=0.7]` | #6852, #6940, #7127 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7085, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7091 `Al <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #6836, #7133 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6932, #7089, #7130 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #7090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6843 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #7079, #7080, #7129 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7086 `Al <- (ID<=9, K<=1.3, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #6844, #7082, #7132 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #6845 `Al <- (Ba<=1, Fe<=0, ID<=1, Na<=1.4, Si<=0.1) [RHS<=0.7]` | #6870, #6985, #7125 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6849 `Al <- (K<=0, Mg<=0, Na<=0.1, Si<=0.7, Type<=0) [RHS<=0.7]` | #7033 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #7084 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7077 `Al <- (ID<=7, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6854, #6898, #6963 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6856 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6868 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=0.3) [RHS<=0.7]` | #7124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6925 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6880, #7098 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6892 `Al <- (ID<=3, K<=1.2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #6920, #6986 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6924 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6896, #6912, #6947, #7005 | sbilanciata × 4 |
| RHS=Al, soglia 0.7 | #6928 `Al <- (Ba<=1, ID<=1, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #6899, #6993 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6926, #7006 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6908 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6910 `Al <- (ID<=10, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #7001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7074 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6915 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6921 `Al <- (Ba<=1, ID<=13, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7004, #7036, #7096 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6939 `Al <- (Ba<=1, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6968 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.7]` | #6974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7017 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.7]` | #6972, #6973 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7016 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #6975 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7025 `Al <- (Ba<=0, ID<=8, K<=0.3, Na<=0.2, Si<=1) [RHS<=0.7]` | #6979, #7021 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6980 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #7075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6984 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #7023, #7103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7027 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7144 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7212 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #7145, #7146, #7153 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7180 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #7150, #7161, #7235, #7236, #7248, #7252, #7254, #7255, #7259, #7260, #7349, #7375, #7376, #7389, #7401, #7409, #7413, #7461, #7463 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 9 |
| RHS=Al, soglia 0.6 | #7214 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7151, #7154 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7320 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #7160, #7245, #7276, #7277, #7364, #7476 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7171, #7176, #7185, #7208, #7307, #7362, #7452, #7479, #7519 | condizione ridondante × 9 |
| RHS=Al, soglia 0.6 | #7324 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #7173, #7175, #7210 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7174 `Al <- (ID<=2, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #7184, #7309, #7374, #7412, #7424, #7533, #7537 | condizione ridondante × 7 |
| RHS=Al, soglia 0.6 | #7220 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #7179, #7249, #7383, #7388, #7473, #7506, #7550, #7554 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7186 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0, Si<=0.5) [RHS<=0.6]` | #7223, #7244, #7352, #7480, #7555 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7187 `Al <- (Ca<=2, ID<=5, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #7274, #7373, #7481 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7344 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0) [RHS<=0.6]` | #7191, #7357, #7363, #7488, #7518, #7531 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7490 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7195 `Al <- (Ca<=2, ID<=15, Mg<=1.5, Na<=0, Si<=0.2) [RHS<=0.6]` | #7198, #7222, #7225, #7227, #7311, #7420, #7460, #7484, #7504, #7538 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7462 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #7202, #7483, #7516 | sbilanciata × 3 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7257, #7258, #7261 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7444 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #7213, #7216, #7282 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7218 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #7470, #7521, #7551 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7224 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #7263, #7270, #7368 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7228 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #7327, #7360 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7237, #7377, #7381, #7382, #7406, #7539 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7371 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7239, #7402 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7240 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #7243, #7404, #7410 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7300 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7242, #7329, #7411, #7441 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7284 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #7253, #7472, #7515, #7527, #7553 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7278 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7287 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7279 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #7378, #7403 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7496 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #7292, #7298, #7379 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7294 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.6]` | #7431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7295 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.3, Type<=0) [RHS<=0.6]` | #7430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7296 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #7331 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7517 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #7297, #7303 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7497 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #7301, #7440 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7503 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #7302, #7330, #7432 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7361, #7465 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7359, #7509, #7528 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7355 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #7453, #7464 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7419 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7369, #7372, #7541 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7423 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #7532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7435 `Al <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7467 `Al <- (ID<=3, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7493 `Al <- (Ba<=0, ID<=15, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7502 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7715 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #7568, #7571, #7592, #7653, #7660, #7662, #7665, #7668, #7714, #7718, #7733, #7744, #7745, #7750, #7759, #7766, #7767, #7768, #7784, #7790, #7803, #7822, #7888 | condizione ridondante × 23 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7641 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7590 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.5]` | #7617, #7628, #7629, #7642, #7857, #7859, #7860 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7708, #7806, #7841 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7595 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #7615, #7823, #7844 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7874 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #7598, #7671, #7672, #7734, #7780, #7843, #7866, #7889 | condizione ridondante × 8 |
| RHS=Al, soglia 0.5 | #7599 `Al <- (Ba<=0, ID<=10, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #7603, #7616, #7623, #7647, #7649, #7709, #7713, #7774, #7778, #7788, #7810, #7831, #7845, #7852, #7854, #7875, #7879 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #7729 `Al <- (Ca<=2, ID<=6, Na<=0.2, Si<=0) [RHS<=0.5]` | #7608, #7609, #7624, #7626, #7633, #7749, #7752, #7760, #7802, #7804, #7805, #7815, #7817, #7827, #7834, #7855, #7864, #7868, #7872 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #7614 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #7840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7618 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #7812, #7839 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7627 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0, Si<=0.5) [RHS<=0.5]` | #7648, #7663, #7741, #7858, #7892 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7631 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7819, #7865 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7756 `Al <- (ID<=8, K<=0, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #7645, #7651, #7652, #7673, #7742, #7743, #7762, #7818, #7820, #7828 | condizione ridondante × 10 |
| RHS=Al, soglia 0.5 | #7646 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.5]` | #7674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7688 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #7703 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7705 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.5]` | #7771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7731 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7757, #7821, #7849, #7850, #7869, #7873 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7746 `Al <- (ID<=10, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.5]` | #7754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7747 `Al <- (ID<=10, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7824 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7779 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0.1, Na<=1.4, Si<=0.4) [RHS<=0.5]` | #7765, #7783, #7887 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.5 | #7793 `Al <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #7890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7813 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #7993 `Al <- (ID<=8, K<=0.2, Na<=0.2, Si<=0) [RHS<=0.4]` | #7906, #7996, #8032, #8039, #8040, #8044, #8046, #8050, #8056 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #8034, #8058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #7908 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #8035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #7926 `Al <- (ID<=14, K<=0, Mg<=0, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.4]` | #7946, #7947, #8015 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #7932 `Al <- (Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.2) [RHS<=0.4]` | #7970, #7974, #8002, #8010, #8014, #8089 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #8094 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #8129, #8135, #8136 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #8102 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #8132, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592, #8609 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8629 `Si <- (Al<=0, Ca<=1, ID<=15, Mg<=0.8) [RHS<=1.5]` | #8253, #8264, #8267, #8274, #8276, #8280, #8304, #8305, #8307, #8483, #8497, #8559, #8600, #8621, #8632, #8647 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8475 `Si <- (Ca<=1, Mg<=0.4, Na<=0.3, Type<=2) [RHS<=1.5]` | #8255, #8257, #8356, #8474, #8507, #8607 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8258, #8260, #8500 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8591 `Si <- (Al<=0.1, Mg<=0, Na<=1, Type<=0) [RHS<=1.5]` | #8259, #8343, #8345, #8389, #8550, #8551 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8383 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.4) [RHS<=1.5]` | #8261, #8262, #8298, #8299, #8300, #8303, #8363, #8364, #8428, #8469, #8529, #8553, #8610 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8265 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.8, Type<=1) [RHS<=1.5]` | #8366, #8532, #8561 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8270 `Si <- (Ca<=0, ID<=9, Mg<=1.3, Na<=0.5) [RHS<=1.5]` | #8266, #8271, #8277, #8278, #8332, #8360, #8362, #8392, #8393, #8394, #8413, #8419, #8421, #8436, #8437, #8438, #8440, #8441, #8456, #8470, #8481, #8486, #8487, #8501, #8502, #8543, #8544, #8576, #8586, #8608, #8612 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Si, soglia 1.5 | #8272 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8415, #8480 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8378 `Si <- (Al<=1.4, Ca<=0, K<=0, Mg<=0.5) [RHS<=1.5]` | #8275, #8336, #8339, #8340, #8506, #8524, #8547, #8643 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.5 | #8348 `Si <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.5]` | #8281, #8414, #8447, #8454, #8479, #8484, #8494 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8452 `Si <- (ID<=15, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8282, #8287, #8453, #8477, #8478 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8353 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1.5]` | #8283, #8297, #8344, #8346, #8387, #8526, #8590 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8444, #8491, #8568, #8623 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8285 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.1, Mg<=0) [RHS<=1.5]` | #8443, #8580, #8602 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8433 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=1) [RHS<=1.5]` | #8290, #8380, #8473, #8615, #8638 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8518 `Si <- (K<=0, Mg<=0.2, Na<=1.5, Type<=3) [RHS<=1.5]` | #8291, #8409, #8527, #8635 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8449, #8574 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8424 `Si <- (Al<=1.1, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8295, #8337, #8376, #8377, #8639 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8641 `Si <- (Ca<=3, K<=0, Mg<=0.2, Type<=0) [RHS<=1.5]` | #8296 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8642 `Si <- (Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.5]` | #8301, #8302, #8514, #8516, #8640 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8457 `Si <- (Al<=0.2, Ca<=0, Na<=0.6, Type<=0) [RHS<=1.5]` | #8306, #8401, #8405, #8557, #8562 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8310 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8315 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8317, #8318, #8319, #8324, #8333, #8338, #8374, #8513, #8525 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8466, #8614 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8427 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8327, #8328, #8503 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8509 `Si <- (Ca<=1, K<=0.7, Mg<=0.4, Na<=0.4, Type<=2) [RHS<=1.5]` | #8331, #8508 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8565 `Si <- (Ca<=1, ID<=4, K<=0) [RHS<=1.5]` | #8347 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8354 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8448, #8459, #8496, #8582, #8588 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8651, #8652, #8657 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8358 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=1.5]` | #8359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8499 `Si <- (Ca<=0, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8361, #8505, #8511 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8367, #8368 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8386 `Si <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.5]` | #8369, #8388, #8390, #8404, #8528 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8370 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.5, Na<=0.4, Type<=3) [RHS<=1.5]` | #8371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8395, #8396, #8402 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8563 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=1.5]` | #8397, #8403 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8606 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.6) [RHS<=1.5]` | #8398, #8399, #8400, #8554, #8555, #8556 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8416 `Si <- (Ca<=0, ID<=15, K<=0.1, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8420, #8422 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8458 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.5]` | #8537, #8573 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8460, #8461, #8538, #8567, #8601 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8464 `Si <- (Al<=0.2, Ba<=0, Ca<=0, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8636 `Si <- (Al<=0.2, Ba<=2, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8465, #8472, #8570, #8571 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8482 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=1.2) [RHS<=1.5]` | #8653, #8654, #8655 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8485, #8542, #8625 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8539 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=4, Na<=1.1) [RHS<=1.5]` | #8493, #8535, #8566, #8624, #8626 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8495 `Si <- (Al<=0.3, ID<=1, K<=0.1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8519 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=3) [RHS<=1.5]` | #8637 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8530, #8531, #8549 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8558, #8572 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8659 `Si <- (Al<=0.5, Ca<=0, Fe<=0, Na<=0.4, Type<=0) [RHS<=1.5]` | #8569 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8575 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=9, Mg<=0.3, Na<=1.1) [RHS<=1.5]` | #8577, #8583 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8649 `Si <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8579 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8630 `Si <- (Al<=0.1, Ca<=2, ID<=15, Mg<=0) [RHS<=1.5]` | #8581, #8603, #8658 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8660, #8729, #8789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8661, #8670, #8891 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664, #8764, #8851 | condizione ridondante × 4 |
| RHS=Si, soglia 1.4 | #8798 `Si <- (Al<=0.1, Ca<=0, Na<=0.5, Type<=0) [RHS<=1.4]` | #8663, #8666, #8673, #8676, #8677, #8678, #8679, #8680, #8711, #8718, #8721, #8722, #8775, #8796, #8804, #8806, #8816, #8824, #8825, #8864, #8865, #8882, #8883, #8912, #8914, #8915 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8888 `Si <- (Al<=0.7, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.4]` | #8665 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8669 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8672, #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8682, #8692, #8815, #8820 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.4 | #8846 `Si <- (Al<=1.3, Ca<=0, K<=0, Na<=0.4) [RHS<=1.4]` | #8681, #8695, #8697, #8714, #8723, #8768, #8829, #8848, #8859, #8860 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8739 `Si <- (Al<=0, ID<=15, Mg<=0.3, Na<=1.5) [RHS<=1.4]` | #8686, #8765, #8811, #8868, #8895 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8836 `Si <- (K<=0, Mg<=0.4, Na<=0.4, Type<=3) [RHS<=1.4]` | #8696, #8813, #8861, #8901, #8903 | condizione ridondante × 5 |
| RHS=Si, soglia 1.4 | #8698 `Si <- (Ba<=0, Ca<=0, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.4]` | #8770 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8713 `Si <- (Al<=1.4, Ca<=0, K<=0.1, Mg<=0.7, Na<=0.6) [RHS<=1.4]` | #8701, #8702, #8705, #8732, #8752, #8828 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8707, #8708, #8726, #8730, #8822, #8845 | condizione ridondante × 6 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8710, #8715, #8733, #8734, #8735, #8736 | condizione ridondante × 6 |
| RHS=Si, soglia 1.4 | #8884 `Si <- (Al<=1.5, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.4]` | #8712 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8880 `Si <- (Al<=0.2, Ca<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8728, #8852, #8853, #8892 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8731 `Si <- (Al<=1.4, Ca<=1, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #8827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8742 `Si <- (Ca<=3, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #8740, #8837 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8890 `Si <- (Al<=0.9, Ca<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #8741, #8809 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8867 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.4]` | #8744, #8750 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8749 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Mg<=0.7, Na<=0.7, Type<=1) [RHS<=1.4]` | #8753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8754 `Si <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8844 `Si <- (Al<=0.1, K<=0.2, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8772, #8873 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8886 `Si <- (Al<=0.1, Ca<=1, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8782, #8786 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8807, #8881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8787 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8819, #8887 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8802 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8812 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=1.4]` | #8904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8905 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.4]` | #8858, #8870, #8871 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #8917 `Si <- (Al<=0, ID<=15, Na<=0.3) [RHS<=1.3]` | #8976, #9269 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9321 `Si <- (Ca<=0, ID<=4, Na<=0.5) [RHS<=1.3]` | #8918, #8932, #8934, #8947, #8948, #8986, #8988, #9039, #9049, #9050, #9062, #9081, #9082, #9086, #9087, #9090, #9091, #9101, #9102, #9125, #9144, #9145, #9150, #9151, #9152, #9164, #9175, #9211, #9213, #9253, #9254, #9256, #9282, #9297, #9306, #9307, #9311, #9312, #9317 | condizione ridondante × 39 |
| RHS=Si, soglia 1.3 | #9263 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3, Type<=1) [RHS<=1.3]` | #8920, #8922 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8923, #8930, #9268 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9285 `Si <- (Al<=0.4, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.3]` | #8924 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9088 `Si <- (Al<=0, Ca<=1, ID<=15, Na<=0.6) [RHS<=1.3]` | #8927, #8928, #8949, #8952, #8973, #9117 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9286 `Si <- (Al<=1.3, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.3]` | #8929, #8975, #9027, #9134, #9184 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9110 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9108, #9267, #9291 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8933 `Si <- (Ca<=1, ID<=15, Mg<=0.9, Na<=0.3) [RHS<=1.3]` | #9055, #9059, #9063, #9142, #9258 | condizione ridondante × 5 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #9064, #9143 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9115 `Si <- (ID<=4, K<=1.5, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8937, #9028, #9104 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9103 `Si <- (Ca<=1, ID<=3, K<=0.7, Na<=0.5) [RHS<=1.3]` | #8939, #9100, #9116 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #8940 `Si <- (Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9061, #9207 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8942 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1.3]` | #8985, #9000, #9180, #9186 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #8943 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=0.8, Type<=0) [RHS<=1.3]` | #8950, #9149, #9188, #9315 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.3 | #9203 `Si <- (Ca<=0, K<=0, Na<=0.4, Type<=3) [RHS<=1.3]` | #8945, #8953, #8982, #8991, #8999, #9035, #9179, #9244, #9245 | condizione ridondante × 9 |
| RHS=Si, soglia 1.3 | #8946 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.8, Type<=0) [RHS<=1.3]` | #9146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955, #9174, #9190, #9200 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8957 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0.4) [RHS<=1.3]` | #8958, #8974, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8959 `Si <- (Al<=0.1, Ca<=1, ID<=11, K<=0, Mg<=0.5) [RHS<=1.3]` | #8971, #8972 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8961 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.3]` | #9096, #9237 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8962 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8966 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8983 `Si <- (Al<=1.4, Ca<=0, K<=0.7, Mg<=0.5, Na<=0.4) [RHS<=1.3]` | #8977, #8984, #9183, #9240, #9248 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9010 `Si <- (Al<=0.4, Ca<=0, K<=0.1, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #8980, #9052 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8994 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1.3]` | #9129, #9226 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9292 `Si <- (Al<=0.9, Ca<=1, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9001, #9003, #9025, #9135 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9131 `Si <- (Ca<=0, Mg<=0.9, Na<=0.2) [RHS<=1.3]` | #9004, #9026, #9290 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #9005, #9279, #9280 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9216 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.3]` | #9009, #9031 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9013 `Si <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #9011, #9060, #9066, #9068, #9112 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9231 `Si <- (Ca<=0, ID<=2, K<=0.1) [RHS<=1.3]` | #9014, #9053, #9319 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9015 `Si <- (Al<=0, ID<=11, Mg<=0.3, Na<=1.5) [RHS<=1.3]` | #9019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9016 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.8) [RHS<=1.3]` | #9197, #9264 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9017 `Si <- (Al<=0.2, ID<=9, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9121 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9020 `Si <- (Al<=1.1, ID<=4, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9105, #9113, #9114, #9153, #9165, #9170, #9202, #9208, #9316 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9021 `Si <- (Al<=0.3, ID<=1, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9124 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9191 `Si <- (K<=0.1, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=1.3]` | #9024, #9054, #9073 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9192 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.3]` | #9029 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9195 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #9030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9033, #9040, #9041, #9043, #9044, #9283 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9198 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.8, Type<=1) [RHS<=1.3]` | #9034, #9042 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9045 `Si <- (Al<=0.2, Ba<=0, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9120, #9173, #9193, #9201, #9224, #9275 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9194, #9196, #9225 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9047 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9056 `Si <- (Ca<=0, ID<=15, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #9058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9206 `Si <- (Ba<=2, Ca<=1, ID<=5, Mg<=1.5, Na<=0.5) [RHS<=1.3]` | #9067, #9212 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9109 `Si <- (Al<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9076 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9078, #9107, #9284 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9210 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #9236, #9257 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9093 `Si <- (Al<=0.2, Ba<=0, Ca<=3, ID<=11, K<=0, Mg<=0.4) [RHS<=1.3]` | #9094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9123 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9097, #9228, #9252 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9122 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9118, #9133 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9127 `Si <- (Al<=0.2, Ba<=0, Ca<=0, Mg<=0.1, Na<=0.8) [RHS<=1.3]` | #9250 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9172, #9181 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9139 `Si <- (Ca<=0, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.3]` | #9238, #9239, #9294 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9273, #9274 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9141, #9178, #9272 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9147 `Si <- (Al<=0.4, Ca<=1, ID<=15, K<=0, Na<=0.4) [RHS<=1.3]` | #9163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9148 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.7) [RHS<=1.3]` | #9209, #9313 | sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9169 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9171, #9235 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9227, #9271 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9243 `Si <- (Al<=1.4, Ba<=0, Ca<=1, K<=0.1, Mg<=0, Na<=0.6) [RHS<=1.3]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9310 `Si <- (Al<=0.3, Ca<=1, ID<=5, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9251 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9324 `Si <- (Al<=0, ID<=5, Na<=0.3) [RHS<=1.2]` | #9739 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9325 `Si <- (Al<=0, ID<=15, Na<=0.2) [RHS<=1.2]` | #9369, #9370, #9371, #9538 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9643, #9730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9769 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #9327, #9343, #9347, #9378, #9379, #9420, #9483, #9484, #9488, #9489, #9520, #9547, #9554, #9559, #9592, #9637, #9655, #9681, #9752, #9754, #9758, #9760 | condizione ridondante × 22 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328, #9426 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9329 `Si <- (Al<=0.7, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428, #9629 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9721 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9330, #9465 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9608 `Si <- (K<=0.1, Mg<=1.5, Na<=0, Type<=3) [RHS<=1.2]` | #9331, #9700 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9540 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.2]` | #9332, #9537, #9596 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9334 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.2]` | #9441, #9576, #9613, #9737 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9337 `Si <- (Ca<=2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9335, #9403, #9458, #9512, #9548 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9575 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9336, #9368, #9409, #9419, #9515, #9523, #9641, #9644 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9410 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9338, #9513, #9516, #9590, #9614, #9636, #9763 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9635 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9645 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #9340 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9518 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #9341, #9365, #9650, #9652, #9719 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9342 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=0.5, Type<=0) [RHS<=1.2]` | #9348, #9688 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9351 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #9560, #9587, #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9353 `Si <- (Al<=0.2, Ca<=3, ID<=9, K<=0, Mg<=0) [RHS<=1.2]` | #9586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9354 `Si <- (Al<=0.3, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9494, #9678, #9693, #9718 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9495, #9679 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9359, #9753, #9757 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9366 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9360, #9682 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9383, #9598 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9364 `Si <- (Al<=0.5, Ba<=1, Ca<=1, K<=0, Na<=0.2) [RHS<=1.2]` | #9438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9542 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9367, #9470, #9723 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9477 `Si <- (Al<=0.1, K<=0.1, Mg<=0, Na<=0.5) [RHS<=1.2]` | #9374, #9601, #9625, #9707 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9532 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9375, #9657 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9381 `Si <- (Al<=1.4, Ca<=0, K<=0, Mg<=0.2, Na<=0.5) [RHS<=1.2]` | #9423, #9602, #9603 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382, #9424 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9384 `Si <- (Al<=0.6, Ca<=0, K<=0.4, Mg<=0.2, Na<=0.4) [RHS<=1.2]` | #9595, #9684 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9651 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.2]` | #9385 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9725 `Si <- (Al<=0.6, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9387 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9415 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #9390, #9600 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9728 `Si <- (Al<=0.6, Ca<=0, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9391 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9395 `Si <- (Ca<=0, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9448 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9398 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #9511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9400, #9510 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9530, #9580 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9527, #9529, #9543, #9660 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9405 `Si <- (Al<=0, ID<=5, Mg<=0.3, Na<=1.5) [RHS<=1.2]` | #9406, #9408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9491, #9738, #9742, #9744 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9416, #9469, #9475, #9606 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9631 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9630, #9640 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9627 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9429 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9430 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=1.5, Na<=0.3, Type<=3) [RHS<=1.2]` | #9433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9502 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #9431, #9432, #9472, #9620 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9454 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9440, #9662 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9445, #9549, #9695 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9605, #9618, #9748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9506 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #9456, #9509 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9698 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9574 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9466, #9476 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9480 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9555, #9638 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9556, #9639 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9500, #9702 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9503 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #9550, #9553, #9561 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9508 `Si <- (ID<=4, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9505, #9612 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9514 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9694, #9696, #9747 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9597 `Si <- (Ca<=0, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9517, #9609, #9672, #9735 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9583 `Si <- (Al<=0.2, ID<=14, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9526, #9528, #9579, #9584 | sbilanciata × 4 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9533 `Si <- (Al<=0.2, ID<=13, K<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.2]` | #9675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9541, #9599 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9558 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9562 `Si <- (Al<=0.2, Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #9581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9746 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #9565, #9582, #9585 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9676, #9689 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9604 `Si <- (Ca<=0, K<=0.7, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9674, #9734, #9768 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9619 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #9749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9624 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #9626, #9706 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9664 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9661 `Si <- (Ba<=2, Ca<=1, ID<=14, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.2]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9712 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.1) [RHS<=1.2]` | #9677, #9692 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9685 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=14, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9775 `Si <- (Al<=0, ID<=3, Na<=1.5) [RHS<=1.1]` | #10045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9777 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.5, Type<=0) [RHS<=1.1]` | #9816, #9881 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10107 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #9778, #9781, #9790, #9800, #9802, #9814, #9824, #9840, #9845, #9846, #9849, #9898, #9969, #10000, #10047, #10064, #10066, #10094, #10096, #10097, #10099, #10100, #10101, #10106 | condizione ridondante × 24 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9784, #9792, #9870, #9896, #9960, #9986, #10008, #10081 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9963 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785, #9884, #10037, #10041 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9878, #9879, #10034, #10035 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9788, #9789, #9877, #10038 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #9959 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.1]` | #9791, #9882, #9953, #10009 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9794, #9863, #9931, #9940, #10016 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9797 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9866, #9932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9798 `Si <- (Ca<=0, ID<=15, Mg<=0.9, Na<=0.3) [RHS<=1.1]` | #9804, #9904 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9801 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.4) [RHS<=1.1]` | #9806, #9867, #9936 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9808 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9809 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9941, #9942 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #10043 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #9817 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9973, #10093 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9832 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #10039 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9834, #9835, #9880, #10052 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #10046 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.1]` | #9838 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9851 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #10054 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9916 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9852, #9871 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #9861, #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9864 `Si <- (Al<=1.1, ID<=4, Mg<=0, Na<=0.5) [RHS<=1.1]` | #9995, #10021, #10024, #10105 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9949 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9868 `Si <- (Al<=0, ID<=6, Mg<=0.5, Na<=0.8) [RHS<=1.1]` | #9945, #9946, #9952, #9990, #9991, #9994 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9874, #9893, #10082 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10027 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #9885 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9886 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #9929 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9887 `Si <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9950 `Si <- (Al<=0.2, Ba<=0, ID<=13, Mg<=0, Na<=0.7) [RHS<=1.1]` | #9891, #9892, #9957, #10057, #10076, #10077 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #9894 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.1) [RHS<=1.1]` | #10010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9939 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=1.1]` | #9901, #10018, #10103 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9920 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #9902, #9930 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9908 `Si <- (Al<=0, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #10080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9911, #9915, #9967, #10002, #10029 | condizione ridondante × 5 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9914 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9919 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #9979 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9924, #9981, #9982 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9923 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #9934, #9985 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9938 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #10023 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9943 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #10084, #10085, #10086 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9958 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #10060 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9964 `Si <- (Ca<=1, Mg<=0.7, Na<=0, Type<=3) [RHS<=1.1]` | #9966, #10028 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9980 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #10044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9983 `Si <- (Al<=0.2, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1.1]` | #9984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10003 `Si <- (Ca<=0, K<=0.4, Mg<=0.1, Na<=0.4, Type<=1) [RHS<=1.1]` | #10061 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10004 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10013 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #10031 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10178, #10389, #10439 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10110, #10116, #10134, #10147, #10179, #10194, #10198, #10254, #10257, #10275, #10392, #10403, #10409, #10422, #10440, #10496, #10564 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10111, #10117, #10399, #10404, #10415 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10258 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #10112, #10255, #10260, #10265, #10342, #10506 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10119, #10405, #10406 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10130 `Si <- (Ca<=0, ID<=4, K<=0.3, Na<=0.4) [RHS<=1]` | #10123, #10132, #10215, #10216, #10221, #10222, #10225, #10226, #10228, #10231, #10235, #10236, #10237, #10279, #10286, #10287, #10294, #10296, #10352, #10355, #10357, #10360, #10420, #10424, #10430, #10432, #10450, #10452, #10458, #10472, #10475, #10476, #10478, #10480, #10481, #10483, #10485, #10486, #10508, #10517, #10520, #10522, #10523, #10525, #10528 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10125 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #10290, #10292 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10126 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.1) [RHS<=1]` | #10186 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10129, #10165, #10354, #10516 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10131 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #10177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10133 `Si <- (Ca<=1, ID<=2, K<=0, Na<=0.7) [RHS<=1]` | #10174, #10175 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10135 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10400, #10552, #10555 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139, #10204, #10361 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10144 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #10166, #10180, #10363, #10364 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #10149 `Si <- (Ca<=2, ID<=15, Mg<=0, Na<=0.1) [RHS<=1]` | #10167, #10368 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10151, #10162, #10169, #10379, #10390 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10153, #10181, #10391 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10155 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10158, #10170, #10383 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10156 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1]` | #10172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10437 `Si <- (ID<=1, Mg<=1, Na<=0.2) [RHS<=1]` | #10157 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10160 `Si <- (Al<=0.3, Ba<=1, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #10428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10163 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10280 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10168 `Si <- (ID<=15, K<=0.4, Mg<=0, Na<=0.2) [RHS<=1]` | #10269, #10369, #10519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176, #10524 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10173 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10531 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10253 `Si <- (Al<=0, ID<=15, K<=0.3, Na<=0.3) [RHS<=1]` | #10185, #10271, #10272, #10273, #10274, #10333, #10374, #10397, #10491, #10495 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10386 `Si <- (Al<=0, ID<=15, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10191, #10196, #10278, #10407, #10492, #10544 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10201 `Si <- (Al<=0.2, Ca<=3, ID<=3, K<=0, Mg<=0.3) [RHS<=1]` | #10332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10202 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10205 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10210, #10348, #10358 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10381 `Si <- (Al<=0, ID<=6, Mg<=0.6, Na<=0.7) [RHS<=1]` | #10206, #10330 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10207, #10334, #10462, #10484 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10208 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0, Na<=0.6) [RHS<=1]` | #10457, #10488 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10380 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10209 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10212, #10375, #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10293 `Si <- (Al<=0.3, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1]` | #10234, #10329 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10239 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.2) [RHS<=1]` | #10559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10243 `Si <- (Ba<=0, Ca<=0, Mg<=0.2, Na<=0.4, Type<=0) [RHS<=1]` | #10298, #10337, #10340, #10447, #10449 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10244 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10345, #10490 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10349, #10398 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10281 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1]` | #10322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10316 `Si <- (Al<=0.6, Ca<=0, K<=0.3, Mg<=0.1, Na<=0.4) [RHS<=1]` | #10299, #10338, #10470 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10324 `Si <- (Al<=0.1, ID<=15, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #10328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10331 `Si <- (Al<=0.3, ID<=5, K<=0, Mg<=0, Na<=0.8) [RHS<=1]` | #10335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10367 `Si <- (Al<=0, ID<=15, Mg<=0.2, Na<=0.8) [RHS<=1]` | #10382, #10541 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10542 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10372 `Si <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.7) [RHS<=1]` | #10560 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10534 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10558 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1]` | #10408 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10493 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10410 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10423 `Si <- (Al<=0.2, Ca<=0, K<=0.3, Mg<=0.1, Na<=0.5, Type<=1) [RHS<=1]` | #10451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10501 `Si <- (Al<=0.3, Ca<=0, Mg<=0.2, Na<=0.3) [RHS<=1]` | #10502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10527 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10513, #10515 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #10521 `Si <- (Ca<=0, ID<=15, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=1]` | #10530, #10538, #10548 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10593 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #10580, #10604, #10605, #10762, #10769 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10581 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #10602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10603, #10683, #10792 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10601 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #10590 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10591 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10596, #10597, #10598, #10607, #10608, #10610, #10611, #10712, #10763, #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10594 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10595 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10606, #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10816 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #10609 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10620 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #10652, #10675, #10694, #10728 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10626 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #10741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10676 `Si <- (Al<=0.2, Ca<=0, ID<=8, K<=0.2, Na<=0.4) [RHS<=0.9]` | #10627, #10628, #10632, #10642, #10643, #10646, #10648, #10649, #10650, #10653, #10654, #10655, #10656, #10678, #10695, #10750, #10751, #10810, #10819, #10823, #10824, #10825, #10826 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10711 `Si <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.9]` | #10657, #10661 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10659 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0, Na<=0.7) [RHS<=0.9]` | #10740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10765 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #10660, #10722, #10729, #10772, #10775, #10776 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10666 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10667 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #10754, #10791, #10830 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10781 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10671, #10710 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10874 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #10672, #10715 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10684 `Si <- (Al<=0.3, Ca<=1, ID<=12, K<=0, Na<=0.2) [RHS<=0.9]` | #10693, #10720 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10685 `Si <- (Al<=0, Ca<=1, ID<=8, K<=0.3, Na<=0.5) [RHS<=0.9]` | #10738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10689 `Si <- (Al<=0.2, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.9]` | #10719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10794 `Si <- (Al<=0.7, K<=0.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10698, #10812 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10790 `Si <- (Al<=0.2, K<=0.2, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #10699, #10806, #10837, #10838 | condizione ridondante × 4 |
| RHS=Si, soglia 0.9 | #10747 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #10748, #10801 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10764 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #10872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10780 `Si <- (Ba<=0, ID<=15, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.9]` | #10820, #10836 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10787 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.9]` | #10832 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10796 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.2) [RHS<=0.9]` | #10867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11102 `Si <- (ID<=5, K<=0.3, Na<=0) [RHS<=0.8]` | #10886, #10905, #10911, #10912, #10915, #10921, #11080, #11092, #11103, #11202 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10889, #10910 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10890 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #10990, #11186 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10981 `Si <- (Al<=0.1, Ca<=0, ID<=4, K<=0.3, Na<=0.5) [RHS<=0.8]` | #10899, #10902, #10927, #10930, #10932, #10942, #10991, #11039, #11046, #11098, #11134, #11136, #11137, #11139, #11170, #11174 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11010 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10904, #10914 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10917 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.1) [RHS<=0.8]` | #10918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11022 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10944 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #10947, #11016, #11057 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #10949 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10951, #10955, #11099 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11024 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #10950, #10989, #11031 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10959 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #10954, #11065 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11079 `Si <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #10987, #11018 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10988 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.3, Na<=0.3) [RHS<=0.8]` | #11209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10997 `Si <- (Ba<=0, Ca<=0, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=0.8]` | #10998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11013 `Si <- (Ba<=0, Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.8]` | #11059, #11164 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11014 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #11063, #11125, #11165 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11074 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.8]` | #11019, #11076, #11087 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11054 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #11115 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11055 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11113 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11060 `Si <- (Ba<=0, ID<=13, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.8]` | #11119, #11120, #11132, #11157 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #11068 `Si <- (Al<=0.1, ID<=13, Mg<=0, Na<=0.5) [RHS<=0.8]` | #11072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11211 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #11219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11109 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #11110, #11111, #11126, #11129, #11159, #11160, #11173 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.8 | #11112 `Si <- (Al<=0.3, Ba<=0, ID<=4, K<=0, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11162, #11171 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11117 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11123 `Si <- (Al<=0.2, Ba<=0, ID<=2, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=0.8]` | #11168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11224 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #11225, #11248, #11250, #11275, #11289, #11304, #11305, #11309, #11311, #11317 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11228 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.1) [RHS<=0.7]` | #11233, #11277 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11314 `Si <- (Ba<=0, ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.7]` | #11237, #11242, #11315 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11249 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #11238, #11241, #11258, #11262 | condizione ridondante × 4 |
| RHS=Si, soglia 0.7 | #11266 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #11245, #11259, #11274, #11279, #11316 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11300 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #11278 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11297 `Si <- (Al<=0.2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11290 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #11321 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #11332, #11333, #11335, #11339, #11340, #11341, #11342, #11343, #11344, #11345, #11346, #11347, #11348, #11350, #11354, #11355, #11356, #11359, #11363, #11365, #11367, #11369, #11379, #11387, #11388, #11390, #11392, #11393, #11396, #11402, #11404, #11407, #11409, #11410 | condizione ridondante × 34 |
| RHS=Si, soglia 0.6 | #11380 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #11323, #11330, #11384 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11382 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11325, #11331 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11374 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #11403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11428 `Si <- (Al<=0.2, Ba<=0, ID<=10, Mg<=0.4, Na<=0) [RHS<=0.5]` | #11415, #11421, #11429, #11432, #11445, #11461, #11468, #11469, #11470, #11481, #11492, #11495, #11508, #11511 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=Si, soglia 0.5 | #11436 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #11450, #11452, #11463, #11482, #11498 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #11549 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0) [RHS<=0.4]` | #11524, #11528, #11529, #11533, #11537, #11538, #11539, #11544, #11545, #11546, #11555, #11562 | condizione ridondante × 12 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11608, #11617, #11618, #11678, #11679 | condizione ridondante × 5 |
| RHS=K, soglia 1.5 | #11682 `K <- (Al<=1.5, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11609, #11621, #11655, #11677 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11628, #11642, #11658 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11647 `K <- (Ca<=2, ID<=15, Na<=0.6, Type<=1) [RHS<=1.5]` | #11612, #11648 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11614 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616, #11656 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11626, #11627, #11662, #11666, #11668, #11674 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11625 `K <- (Al<=0.5, Na<=0.1, Type<=4) [RHS<=1.5]` | #11664, #11667 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11665 `K <- (Al<=0.4, Ba<=0, Na<=0.1) [RHS<=1.5]` | #11629 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11630 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=1.5, Type<=0) [RHS<=1.5]` | #11636, #11653 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11646 `K <- (Al<=0.5, ID<=4, Mg<=1.5) [RHS<=1.5]` | #11631 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11632 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11673 `K <- (Al<=0.5, Ca<=4, ID<=4) [RHS<=1.5]` | #11634, #11635, #11644 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11637 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639, #11672 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11650, #11652, #11688 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11657 `K <- (Al<=0.4, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11689 `K <- (Fe<=0, ID<=2, Na<=0.2) [RHS<=1.4]` | #11777, #11849, #11929, #12186 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11808 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11691 `K <- (Al<=1.1, ID<=5, Na<=0.1) [RHS<=1.4]` | #11693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11692 `K <- (Al<=1.4, ID<=15, Na<=0) [RHS<=1.4]` | #12179, #12182 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11717, #11794, #11861, #11870, #11961, #11972, #11980, #11983, #11993, #12171, #12187 | condizione ridondante × 12 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11726 `K <- (ID<=2, Na<=0.1) [RHS<=1.4]` | #11696, #11996, #12185 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11745 `K <- (Ca<=2, Mg<=1.5, Na<=1.1, Si<=1.2) [RHS<=1.4]` | #11697, #11698, #11739, #11742, #11772, #11773, #11774, #11815, #11816, #11824, #11834, #11887, #11954, #11970, #12010, #12023, #12027, #12028, #12044, #12045, #12046, #12053, #12054, #12115 | condizione ridondante × 14; sbilanciata × 10 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11714, #11754, #11761, #11829, #11853, #11969, #11971, #11973, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12090 `K <- (Al<=0.6, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #11700, #11701, #12068 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11702, #11732, #11760, #11826, #12029, #12048, #12065, #12067, #12117, #12119 | condizione ridondante × 10 |
| RHS=K, soglia 1.4 | #12099 `K <- (Al<=1, Ca<=3, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #11703, #12103, #12154 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12164 `K <- (Al<=0.5, Mg<=0.7, Na<=0.5, Si<=1) [RHS<=1.4]` | #11704, #11835, #12106, #12161, #12169 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #11975, #12062 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11706, #11920, #12166 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11708 `K <- (Al<=0.5, Na<=0.1, Si<=1) [RHS<=1.4]` | #11823, #11866 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11718 `K <- (Mg<=0.2, Na<=0) [RHS<=1.4]` | #11710, #11918, #11925, #11926, #11950, #11957, #11964, #11968, #12013, #12014, #12056, #12070, #12100, #12162 | condizione ridondante × 14 |
| RHS=K, soglia 1.4 | #11712 `K <- (ID<=2, Si<=0.6) [RHS<=1.4]` | #12177 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11715, #11731, #11786, #11791, #11793, #11881, #11960, #12005, #12084, #12085, #12086, #12127, #12172 | condizione ridondante × 13 |
| RHS=K, soglia 1.4 | #11995 `K <- (ID<=2, Mg<=1.5, Na<=0.2) [RHS<=1.4]` | #11716 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12110 `K <- (Ca<=3, Si<=0.1, Type<=1) [RHS<=1.4]` | #11721, #12019, #12022, #12088, #12135 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12076 `K <- (Al<=0.7, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=1.4]` | #11722, #11750, #11751, #11752, #11753, #11830, #12057, #12063, #12064, #12075, #12078, #12080, #12116 | sbilanciata × 8; condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11867 `K <- (Al<=1.1, Fe<=0, ID<=4, Si<=1.5, Type<=0) [RHS<=1.4]` | #11723, #11836, #11967 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11888 `K <- (Ba<=1, Ca<=2, ID<=13, Na<=1.5, Type<=0) [RHS<=1.4]` | #11725, #11889, #12006, #12007 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11948, #12059, #12113 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11839 `K <- (Ca<=3, ID<=15, Na<=1, Si<=0.2) [RHS<=1.4]` | #11729, #12087 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11730, #11812, #11942 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12141 `K <- (Ca<=2, Na<=0.7, Si<=1) [RHS<=1.4]` | #11733, #11749, #11966, #12049, #12072, #12089, #12114, #12142 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11906 `K <- (Al<=0.8, Ca<=4, ID<=4, Na<=0.3) [RHS<=1.4]` | #11734, #11780, #11807 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11898 `K <- (Al<=0.2, ID<=3) [RHS<=1.4]` | #11736, #11904 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12175 `K <- (ID<=7, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11737, #11782 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #12096, #12101, #12147, #12148 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #12150 `K <- (Al<=1.5, Mg<=0.1, Na<=1.5, Si<=1.2) [RHS<=1.4]` | #11743, #11747, #12149 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #11744, #12153 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11770 `K <- (Al<=0.7, Mg<=0.1, Si<=0.6) [RHS<=1.4]` | #11746 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12066, #12098, #12122, #12155 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11755, #11820, #11943, #11985 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11818, #12021 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11763 `K <- (Al<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #12160 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #12082, #12152 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11766 `K <- (Al<=0.6, Mg<=0.7, Si<=0.4) [RHS<=1.4]` | #11892, #12050 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11767, #11855, #11940, #11944, #11951, #12081, #12158, #12159 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #11769, #12097, #12151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12024 `K <- (Ca<=3, Na<=0.1, Si<=1, Type<=3) [RHS<=1.4]` | #11771, #12031, #12121 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11775, #12043 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #12034, #12036 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11850 `K <- (Al<=1.2, Fe<=0, ID<=2, Na<=0.8) [RHS<=1.4]` | #11778, #11806, #11851, #11890, #11903, #11930, #11931 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11979 `K <- (Fe<=0, ID<=3, Na<=0.3, Si<=1.5) [RHS<=1.4]` | #11779, #11805, #11847, #11848, #11852, #11868, #11932 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11989 `K <- (ID<=4, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11781, #11796, #11810, #11860, #11882, #11911, #12124, #12126, #12183 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11935 `K <- (ID<=7, Mg<=1.3, Na<=0.3, Si<=1.3) [RHS<=1.4]` | #11783, #11784, #11902, #11933, #11934, #11962 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787, #11798, #11874 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #11789, #11879, #11880, #11912, #11978, #11992, #12083, #12170 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11792 `K <- (Al<=1.1, ID<=10, Mg<=0.7, Na<=1.1) [RHS<=1.4]` | #11790, #12033, #12035 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12000 `K <- (Al<=0.7, Ca<=4, ID<=3) [RHS<=1.4]` | #11795, #11800, #11869, #11871, #12123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797, #12073, #12129, #12130 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11799, #11987 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12001 `K <- (Al<=0.3, Ca<=4, ID<=4) [RHS<=1.4]` | #11801, #11872, #11873, #12002, #12132 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11803 `K <- (Ba<=1, Ca<=2, ID<=9, Na<=0.6) [RHS<=1.4]` | #11804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11984 `K <- (Al<=0.2, ID<=5, Si<=0.2) [RHS<=1.4]` | #11811, #11913 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11813 `K <- (Al<=0.6, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.4]` | #11897, #12025, #12118 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11814, #11832, #11833, #11885, #11974, #11976, #12077, #12167 | condizione ridondante × 8 |
| RHS=K, soglia 1.4 | #11817 `K <- (Al<=0.4, Ca<=2, Na<=0.6, Si<=1.4) [RHS<=1.4]` | #12060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11819 `K <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=1.3) [RHS<=1.4]` | #11886, #12079, #12091 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11822 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=1.3) [RHS<=1.4]` | #11821, #11941 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11846 `K <- (Ca<=2, ID<=15, Na<=0.9, Si<=1.1) [RHS<=1.4]` | #11827, #11845, #11878, #12008 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11828, #11840 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11837 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1) [RHS<=1.4]` | #11959, #11998, #12032 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11862, #11884 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11864 `K <- (Al<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1.4]` | #11865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11891 `K <- (Al<=0.7, Ca<=2, Mg<=0.3, Si<=0.6) [RHS<=1.4]` | #12120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11894 `K <- (Al<=0.5, Ca<=2, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #11893, #11896 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11895 `K <- (Al<=0.7, Ca<=2, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #12051, #12071 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11907 `K <- (Al<=0.6, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.4]` | #11997 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #11909, #12125, #12133 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #12146, #12165 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11914 `K <- (Al<=0.4, Ca<=2, ID<=15, Si<=1.5) [RHS<=1.4]` | #11937 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11919 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11928 `K <- (Al<=0.5, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #11922, #12069 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11986 `K <- (Al<=0.4, Ca<=2, ID<=11, Type<=0) [RHS<=1.4]` | #11936 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11946, #11947, #11949, #11953 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11991 `K <- (ID<=5, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12136 `K <- (Ca<=2, Na<=1.2, Si<=0.5) [RHS<=1.4]` | #12026 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12058 `K <- (Al<=0.5, Mg<=1.3, Na<=0.2, Type<=5) [RHS<=1.4]` | #12143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12163 `K <- (Al<=0.4, Mg<=0.7, Na<=0.5, Si<=1.5) [RHS<=1.4]` | #12093, #12094 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12104 `K <- (Al<=0.6, Ca<=6, Mg<=0.2, Na<=0.5) [RHS<=1.4]` | #12105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12168 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12189 `K <- (Ca<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12197 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12191, #12196, #12204 | condizione ridondante × 3 |
| RHS=K, soglia 1.3 | #12195 `K <- (Ba<=1, Mg<=0.4, Na<=0, Si<=0.1) [RHS<=1.3]` | #12203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12207 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Si<=1.5) [RHS<=1.2]` | #12238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12247, #12277 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12278 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12209, #12211, #12215, #12235, #12245, #12248, #12251 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12212 `K <- (Al<=0.5, Na<=1.5, Si<=0) [RHS<=1.2]` | #12221, #12223 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12216 `K <- (Al<=0.5, Ca<=5, Si<=0) [RHS<=1.2]` | #12217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12234, #12265 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12220 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #12240, #12242 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12246 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12224 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12228, #12229, #12230, #12231 | condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12254, #12257, #12271, #12273 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12365 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=1) [RHS<=1.1]` | #12281, #12311, #12312, #12329, #12375, #12384, #12414, #12415 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12282, #12290, #12299, #12300, #12301, #12305, #12306, #12307, #12331, #12334, #12335, #12358, #12361, #12369, #12374, #12385, #12392, #12393, #12395, #12410, #12416 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12284 `K <- (Al<=0.2, Na<=1.5, Si<=0) [RHS<=1.1]` | #12292, #12348 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12319 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12435 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #12287, #12387 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12431 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.1]` | #12288, #12332, #12389, #12390, #12399, #12412, #12413 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12289, #12328, #12378, #12426, #12437 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12452 `K <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12291, #12326 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12418 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12298 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=5) [RHS<=1.1]` | #12339, #12411 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12336, #12338, #12368, #12391, #12394, #12397, #12433 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12406 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.1) [RHS<=1.1]` | #12304 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12308, #12350, #12351, #12383 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12419, #12428 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12450 `K <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12314, #12366 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12341, #12441 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12317 `K <- (Al<=0.5, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12421, #12447 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12318 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12443, #12448, #12451 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12320 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=0.9) [RHS<=1.1]` | #12321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12327, #12436 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12396 `K <- (Al<=0.5, Ca<=1, Mg<=1.5) [RHS<=1.1]` | #12330 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12434 `K <- (Ba<=2, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.1]` | #12333, #12432 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12364 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1.1]` | #12337, #12367, #12376, #12377 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12342 `K <- (Al<=0.5, Ca<=3, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12344, #12407, #12409 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12343 `K <- (Al<=0.4, Ca<=3, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12346, #12380 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12429 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #12355, #12362, #12423 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12356 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.5) [RHS<=1.1]` | #12425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12379 `K <- (Ba<=0, Mg<=1.5, Si<=0.1) [RHS<=1.1]` | #12400 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12398 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=1.3, Na<=0.6, Type<=5) [RHS<=1.1]` | #12417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12442, #12445 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12456, #12462, #12478, #12479, #12480, #12522, #12559, #12608, #12609, #12639, #12640, #12646, #12650, #12676, #12682, #12689, #12698, #12699 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12457, #12469, #12470, #12474, #12485, #12513, #12516, #12614, #12615, #12696 | condizione ridondante × 10 |
| RHS=K, soglia 1 | #12605 `K <- (Ba<=0, Ca<=6, Mg<=0.5, Na<=1.5, Si<=0.7) [RHS<=1]` | #12458 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12459, #12460, #12507, #12623, #12687 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12547 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Na<=1, Type<=1) [RHS<=1]` | #12461, #12493, #12545, #12546, #12597, #12633, #12651, #12652, #12653, #12654, #12655, #12684 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=K, soglia 1 | #12715 `K <- (Ba<=0, Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1]` | #12464, #12467, #12506, #12514, #12533, #12534, #12596, #12622, #12666, #12667, #12714 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12523, #12643, #12701 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12612, #12657 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12471, #12563, #12616, #12637 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12472 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #12548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473, #12483, #12558 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12713 `K <- (Ba<=1, Ca<=1, Si<=1.4, Type<=0) [RHS<=1]` | #12475, #12505, #12664, #12665 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12675 `K <- (Ca<=1, Na<=0.9, Si<=1.2, Type<=2) [RHS<=1]` | #12476, #12484, #12537, #12551, #12552, #12553, #12554, #12555, #12671, #12673 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 1 | #12575 `K <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1]` | #12477, #12580, #12581, #12582, #12659, #12660, #12661, #12674, #12693, #12694, #12705, #12720 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12492, #12566, #12611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12500, #12501, #12587, #12588, #12598, #12600, #12619, #12620, #12625, #12632, #12635, #12688 | condizione ridondante × 12 |
| RHS=K, soglia 1 | #12520 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.5) [RHS<=1]` | #12486, #12524, #12562, #12679 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12487 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #12528, #12529 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12573 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #12489 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12490 `K <- (Al<=0.3, Ca<=0, Si<=1.4) [RHS<=1]` | #12530, #12669 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12491, #12670 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12569 `K <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #12494, #12589, #12599, #12683 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12617, #12628 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12497, #12618 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12502, #12504, #12543, #12544, #12631, #12634, #12656, #12658 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503, #12627 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12538 `K <- (Al<=1.4, Ba<=0, Ca<=1, Na<=1, Si<=1.2) [RHS<=1]` | #12508, #12535, #12539, #12540 | sbilanciata × 4 |
| RHS=K, soglia 1 | #12567 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #12509 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12517 `K <- (Ba<=0, Ca<=2, ID<=15, Si<=0.6) [RHS<=1]` | #12532 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12519 `K <- (Ba<=0, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #12560 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12521 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.3) [RHS<=1]` | #12607, #12610, #12642, #12644, #12677, #12681 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12525, #12584, #12663, #12668, #12691 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12526, #12586, #12624 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12542 `K <- (Ca<=0, ID<=15, Si<=1.5) [RHS<=1]` | #12708, #12723, #12724 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12565 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.7) [RHS<=1]` | #12556, #12697 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12561 `K <- (Ba<=1, Ca<=1, ID<=13, Na<=1.5, Type<=0) [RHS<=1]` | #12641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12572 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #12564, #12710, #12712 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12590, #12591, #12592, #12593, #12601, #12602, #12603, #12606, #12613 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #12709 `K <- (Al<=1.4, Ba<=0, Ca<=1, ID<=12) [RHS<=1]` | #12577, #12578 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12583 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.5) [RHS<=1]` | #12594, #12621 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12700, #12707 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12711 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=12) [RHS<=1]` | #12647, #12648, #12649, #12680, #12706 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #12719 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #12703, #12704, #12716 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12754, #12791, #12927, #12928, #12930, #12965, #12970 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12727, #12728, #12743, #12748, #12749, #12750, #12751, #12752, #12755, #12759, #12801, #12813, #12834, #12843, #12844, #12845, #12903, #12904, #12905, #12908, #12945, #12946, #12950, #12990, #12993, #13001, #13002, #13015, #13016 | condizione ridondante × 28; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12729 `K <- (Al<=0.5, Ba<=0, Ca<=2, Na<=1, Si<=1.5, Type<=3) [RHS<=0.9]` | #12933, #12975 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12731, #12816, #12818, #12819, #12821, #12871, #12881, #12897, #12900, #12916, #12931, #12974 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12744 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #12732, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12874 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12733, #12767, #12867, #12872, #12873, #12918, #12919 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12876 `K <- (Al<=1.2, Ba<=0, Mg<=1.5, Na<=0.1, Si<=1) [RHS<=0.9]` | #12734, #12806, #12814, #12896, #12914 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12926 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=15, Si<=1) [RHS<=0.9]` | #12737, #12741, #12889, #12923, #12925, #12971 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12738 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.9]` | #12769, #12941, #12942 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739, #12794, #12854 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12740 `K <- (Ca<=0, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=0.9]` | #12770, #12771, #12782, #12911 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #12909, #13006, #13010 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12884, #12885, #12910, #12912, #12957, #13008 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12864 `K <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=0.9]` | #12756, #12758, #12902, #12907, #12938, #12954, #13000, #13018 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #12947 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #12757, #12803, #12807, #12808, #12810, #12836, #12838, #12839, #12841, #12849, #12944, #12955, #12961, #12992, #12995, #12996 | sbilanciata × 8; condizione ridondante × 8 |
| RHS=K, soglia 0.9 | #12948 `K <- (Ca<=1, Na<=0.9, Si<=1, Type<=2) [RHS<=0.9]` | #12760, #12762, #12772, #12802, #12804, #12809, #12835, #12837, #12952, #12988, #12991, #13014 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12987 `K <- (Ca<=1, Mg<=0.2, Na<=1.4, Si<=1, Type<=2) [RHS<=0.9]` | #12761, #12989, #13012, #13013 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12920 `K <- (Al<=0.5, Ca<=0, Mg<=0.7) [RHS<=0.9]` | #12763, #12833, #12883, #12985, #12986 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12764 `K <- (Ba<=0, Mg<=0.2, Na<=1.5, Si<=1, Type<=2) [RHS<=0.9]` | #12869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12765, #12766, #12773, #12774, #12775, #12886, #13009 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12998 `K <- (Ca<=1, ID<=14, Mg<=1.5, Si<=0.9) [RHS<=0.9]` | #12776, #12826, #12887, #12888, #12963, #12968 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12778, #12812, #12842, #12994 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12780 `K <- (Al<=0.4, Ba<=0, Ca<=1, Mg<=1.5, Si<=1) [RHS<=0.9]` | #12800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12980 `K <- (Al<=0.3, Ba<=2, Ca<=1, Si<=0.6) [RHS<=0.9]` | #12783, #12811, #12959 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12863 `K <- (Ca<=0, Mg<=0.7, Si<=1.5) [RHS<=0.9]` | #12785 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12786, #12787, #12789, #12790, #12853 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12924 `K <- (Al<=1.3, Ba<=0, Ca<=2, ID<=15, Na<=0.8) [RHS<=0.9]` | #12792, #12846, #12850, #12851, #12890, #12921, #12964, #12969 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12855 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12984 `K <- (Ca<=1, ID<=14, Si<=0.5, Type<=1) [RHS<=0.9]` | #12795, #12796, #12858, #12859 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12999 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=1.2) [RHS<=0.9]` | #12797, #12799, #12827, #12829, #12830, #12831, #12832, #13017 | condizione ridondante × 8 |
| RHS=K, soglia 0.9 | #12878 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12805, #12820, #12865, #12866, #12898, #12901, #12979 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12822 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=0.6, Type<=3) [RHS<=0.9]` | #12823, #12870, #12895, #12932, #12935, #12937 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12824 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #12960, #13007 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12825 `K <- (Ca<=0, ID<=15, Na<=1.4, Type<=0) [RHS<=0.9]` | #12852, #12857 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #12951 `K <- (Ca<=1, Na<=1.5, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12962, #12997 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12847 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=1, Type<=0) [RHS<=0.9]` | #12922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12956 `K <- (Al<=0.3, Ca<=1, Si<=1, Type<=4) [RHS<=0.9]` | #12848, #12981 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12882 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #12868, #12892, #12943 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12899, #12917, #12936, #12976 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #13019 `K <- (Ca<=0, Na<=0.6, Si<=1.4) [RHS<=0.9]` | #12953 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12958 `K <- (Al<=0.5, Ca<=1, Si<=0.5, Type<=5) [RHS<=0.9]` | #12977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12982 `K <- (Al<=0.7, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.9]` | #12983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13023 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #13581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13087, #13178, #13452, #13453, #13485, #13492, #13495 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13048, #13049, #13230, #13252, #13253, #13258, #13259, #13338, #13426 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13027, #13050, #13051, #13052, #13086, #13144, #13260 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13053, #13085, #13152, #13254, #13423, #13493, #13524, #13525 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13029 `K <- (Ba<=0, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13056, #13232, #13255, #13256, #13339, #13342, #13424, #13494 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13106 `K <- (Ba<=0, Ca<=2, ID<=7, Mg<=1.5) [RHS<=0.8]` | #13030, #13146, #13151, #13257, #13337, #13425, #13545 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13191 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13034 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #13316 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13035 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.8]` | #13183 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13076, #13134, #13211, #13222, #13272 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13091 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #13038, #13039, #13042, #13070, #13073, #13128, #13210, #13215, #13276, #13299, #13300, #13313, #13363, #13383, #13497, #13499, #13500 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13040, #13356, #13404, #13498 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13043, #13115, #13298, #13355, #13469 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13089 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #13044, #13074, #13202, #13216, #13275, #13312, #13367, #13370, #13458, #13465 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13212 `K <- (Al<=1.1, Ba<=0, Mg<=1.5, Na<=0.1, Type<=5) [RHS<=0.8]` | #13045, #13186, #13192, #13371, #13400, #13401, #13409 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13150 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.8]` | #13046, #13149, #13336, #13434, #13451 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13047 `K <- (Al<=0.4, Ba<=0, ID<=14, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13335, #13450 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13055 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #13068, #13193, #13414, #13416, #13556 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13098 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #13058, #13059, #13197, #13198, #13265, #13278, #13279, #13284, #13443, #13454, #13520, #13521, #13529, #13530, #13531, #13540, #13547, #13580 | condizione ridondante × 18 |
| RHS=K, soglia 0.8 | #13528 `K <- (Ca<=1, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13060, #13061, #13346, #13527 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13062 `K <- (Ca<=1, ID<=15, Mg<=0.5, Na<=1) [RHS<=0.8]` | #13063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13064 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=1.3, Type<=0) [RHS<=0.8]` | #13065, #13289 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13066 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Type<=0) [RHS<=0.8]` | #13559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13067, #13142, #13196, #13239, #13402, #13411, #13415, #13516 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13418, #13474, #13478, #13479 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13505 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.3) [RHS<=0.8]` | #13071, #13078, #13234, #13293, #13294, #13376, #13475 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13214 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Type<=4) [RHS<=0.8]` | #13072, #13301, #13324, #13373 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13481 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #13075, #13188 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13080, #13081, #13082, #13097, #13139, #13387, #13471, #13517, #13519, #13536, #13571 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13295 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13117, #13118, #13124, #13140, #13141, #13351 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13393 `K <- (Ca<=0, Mg<=0.5, Na<=1.3) [RHS<=0.8]` | #13088, #13388, #13509, #13510, #13537 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13207, #13305, #13309, #13321, #13350, #13353, #13354, #13368, #13369, #13385, #13386, #13420, #13457 | condizione ridondante × 13 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13093, #13155, #13161, #13340, #13413, #13548, #13574 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13168 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13096, #13174, #13236, #13408 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13099, #13102, #13391, #13511, #13512, #13515, #13534, #13563, #13564, #13565 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13100, #13513, #13514, #13535, #13566, #13569 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13533 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #13101, #13567 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13399 `K <- (Ca<=1, Mg<=0.2, Si<=1.4, Type<=0) [RHS<=0.8]` | #13103, #13104, #13390 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13114 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.9, Type<=2) [RHS<=0.8]` | #13116, #13297, #13306, #13311, #13417, #13496 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13555 `K <- (Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #13119, #13560 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13221 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #13120, #13131, #13132, #13219, #13308, #13323, #13352, #13459, #13462, #13501 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13220 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13121, #13126, #13208, #13310, #13347, #13384, #13421, #13460, #13461 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13133, #13206, #13319, #13320, #13358, #13359 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13125, #13127, #13349 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13129, #13410 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13557 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #13135, #13137, #13194, #13348 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13136 `K <- (Al<=1.5, Ba<=0, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.8]` | #13195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13526 `K <- (Ca<=1, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13143, #13227, #13345, #13532 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13148 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #13145, #13488, #13489 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13341, #13343 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13157 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=1) [RHS<=0.8]` | #13164, #13437 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13455 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #13160, #13243, #13247, #13290, #13436, #13483, #13544 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13583 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #13163 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13476 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #13166, #13233, #13235, #13292, #13327, #13330, #13468, #13507 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13242 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13172, #13518 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13446 `K <- (Al<=1, Ca<=0, ID<=3) [RHS<=0.8]` | #13173, #13447, #13549, #13551 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175, #13429 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13263 `K <- (Al<=0.5, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13181, #13261, #13486 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13490 `K <- (Ba<=0, Ca<=2, ID<=11, Na<=0.8, Si<=1.5) [RHS<=0.8]` | #13177, #13438, #13440 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13439 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=15, Na<=0.4) [RHS<=0.8]` | #13179, #13344, #13491 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13427 `K <- (Ba<=0, Ca<=2, ID<=15, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13180, #13245, #13251, #13334, #13435, #13487 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13182, #13226, #13270 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13190 `K <- (Al<=1.5, Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=0.8]` | #13187, #13307, #13317, #13406 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13200 `K <- (Ca<=1, ID<=7, Si<=1.4) [RHS<=0.8]` | #13285, #13444, #13523, #13582 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13274 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #13203, #13302, #13322, #13360, #13366, #13419, #13463 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13204, #13209, #13217, #13303, #13304, #13382 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13372 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #13213, #13314, #13379 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13218, #13375, #13378 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13240 `K <- (Ba<=1, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13223, #13472 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13224 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #13241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13553 `K <- (Al<=0.5, Ca<=1, ID<=13, Mg<=0.2) [RHS<=0.8]` | #13228 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13550 `K <- (Al<=0.4, Ca<=1, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13229, #13269, #13286, #13552 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13244 `K <- (Ba<=0, Ca<=2, ID<=13, Na<=1, Type<=0) [RHS<=0.8]` | #13433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13428 `K <- (Ba<=0, Ca<=2, ID<=13, Mg<=1.5, Na<=1) [RHS<=0.8]` | #13246, #13250, #13484 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13267 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1) [RHS<=0.8]` | #13282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13268 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.4) [RHS<=0.8]` | #13281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13283 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13539 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #13288, #13477 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13326 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #13296, #13357 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13572 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13315 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13561 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13318, #13568 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13332 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13325, #13374, #13377, #13503 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13328 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13381 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #13464, #13504 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13392 `K <- (Ca<=0, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13422, #13467, #13473, #13570 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13482 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13542 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #13430 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13431 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Na<=1.1) [RHS<=0.8]` | #13449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13543 `K <- (Al<=0.1, Ba<=0, Ca<=2, ID<=12) [RHS<=0.8]` | #13432 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13522 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13867 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #13584, #13596, #13601, #13602, #13603, #13604, #13635, #13638, #13640, #13643, #13645, #13673, #13686, #13688, #13690, #13697, #13698, #13699, #13705, #13713, #13714, #13717, #13741, #13759, #13760, #13780, #13810, #13811, #13812, #13821, #13824, #13828, #13844, #13847, #13852, #13864, #13865, #13871, #13873, #13899, #13920, #13922, #13942, #13946, #13991, #14002, #14014, #14024, #14043, #14047, #14048, #14051, #14067, #14111, #14147, #14150, #14152, #14154, #14219, #14220, #14222, #14224, #14225, #14228, #14251, #14267, #14324, #14327 | condizione ridondante × 64; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #13585 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #14003, #14198 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13586 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=6, Si<=0.8) [RHS<=0.7]` | #14004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13742 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #13587, #13588, #13681, #13682, #13684, #13740, #13968, #14005, #14086, #14089, #14119, #14279, #14281 | condizione ridondante × 13 |
| RHS=K, soglia 0.7 | #13744 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #13589, #13748, #14075, #14090 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13592, #13595, #14218 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13594, #14221 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13598 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=15, Si<=1.3) [RHS<=0.7]` | #13600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13702 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13608, #14130, #14133 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13703 `K <- (Al<=0.8, Ca<=3, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13609, #13803, #13807, #13809, #13892, #14128, #14131 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13610 `K <- (Al<=0.5, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13875 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #13611, #13725, #13731, #14059, #14269, #14283 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13947 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #13612, #13667, #13737, #13989, #14041, #14243, #14270, #14295 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13972 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #13613, #13615, #13618, #13728, #13749, #13752, #13753, #14157, #14168, #14208, #14209, #14210, #14240, #14245 | condizione ridondante × 14 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13617, #13726, #13730, #13771, #13963 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13616, #13727, #13729, #13770, #13772, #13939, #14112 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14136 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #13619, #13837, #13909, #13910, #14036, #14140, #14159, #14163, #14164, #14167, #14176, #14183, #14205 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14025 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #13620, #13676, #13782, #13980, #14098, #14153, #14298 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13622, #13629, #13631, #13789, #13790 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13623 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.4) [RHS<=0.7]` | #13634, #13650, #13654, #13678, #13781, #13785, #14026, #14050, #14186, #14249, #14255, #14299 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13624 `K <- (Ba<=0, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=0.7]` | #13721, #13849 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13632 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13625, #13982, #13983 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13626 `K <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1.3, Si<=0.3) [RHS<=0.7]` | #14191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13895, #13978, #13995, #14080, #14084, #14148, #14192, #14193 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #13799 `K <- (Ba<=0, ID<=15, Mg<=0.5, Na<=0.8, Si<=0.4) [RHS<=0.7]` | #13630, #13797 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13633 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=0.7]` | #14260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13944 `K <- (Ca<=0, Si<=0.3, Type<=0) [RHS<=0.7]` | #13639, #13642, #13644, #13646, #13756, #13845, #13846, #13962, #13992, #14033, #14235 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13923 `K <- (Ca<=1, ID<=4, Si<=1.4, Type<=0) [RHS<=0.7]` | #13641, #13763, #13851, #13897, #14258, #14303 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14239 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Si<=0.8, Type<=0) [RHS<=0.7]` | #13647, #13751 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #13648, #14121, #14122, #14125, #14231, #14319 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14027 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #13649, #13680, #13788, #13816, #13953, #13979, #14049, #14123, #14187, #14317 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13656 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.7]` | #13651, #13755, #13854, #13902, #13903, #13945, #13951, #13975, #14110, #14124, #14126, #14151, #14230 | condizione ridondante × 13 |
| RHS=K, soglia 0.7 | #13652 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13655 `K <- (Al<=1.4, Ba<=0, ID<=15, Na<=0) [RHS<=0.7]` | #14105, #14190, #14320 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13657, #13956, #13957 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14017 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13658, #13958, #13959, #14117 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13660, #13954, #13955, #13961, #14292, #14293 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #13754, #14234, #14257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #14232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13870 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #13665, #14144, #14265, #14266 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13666 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #14038, #14039, #14241 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14040 `K <- (Ba<=0, Mg<=1.3, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13668, #14237, #14268 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14037 `K <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0.2, Type<=0) [RHS<=0.7]` | #13669, #14238 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13974 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13672, #13674, #13855, #13973, #13976, #14149, #14259, #14297 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #14081, #14082 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14120 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #13683, #13967, #14280 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687, #13747 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13689 `K <- (Ba<=0, Si<=0, Type<=0) [RHS<=0.7]` | #13775, #13818, #13866, #13881, #13883, #13884, #13913, #13914, #13934, #13938, #13964, #13966, #13988, #13993, #14013, #14066, #14271, #14273, #14278, #14290, #14314 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.7 | #13691 `K <- (Al<=0.5, Ca<=1, ID<=13, Na<=1.5, Si<=0.4) [RHS<=0.7]` | #13896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13718 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13692, #13921, #14302 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14304 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.5) [RHS<=0.7]` | #13693, #14145, #14252 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13694 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1, Si<=1.5) [RHS<=0.7]` | #13696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13695 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14146, #14253 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14094 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13711, #14109 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13710 `K <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13762, #13766 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13804 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13732 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13841 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13733, #14158, #14169 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14028 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #13735, #14064 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13736 `K <- (Al<=0.1, Ba<=1, Ca<=5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13739 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #14199 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13746 `K <- (Ca<=1, ID<=1, Si<=1.4) [RHS<=0.7]` | #13831, #13872, #14326 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #13757, #13758, #13761, #13784, #14085, #14087, #14088 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13764 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13765, #13767, #13848, #14052 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13768, #13839, #13886, #14042, #14101, #14139, #14143, #14277, #14294 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #14015 `K <- (Ca<=1, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13769, #13932, #13960, #14019, #14023, #14118, #14275 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13774 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13912, #14099 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13777 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13911 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14030 `K <- (Al<=0.2, Ca<=0, Si<=1.3) [RHS<=0.7]` | #13778, #13843, #13941, #14056, #14065, #14068, #14227, #14301, #14305, #14306, #14307, #14308, #14309 | condizione ridondante × 13 |
| RHS=K, soglia 0.7 | #13783 `K <- (Ca<=1, Fe<=0, ID<=3, Mg<=1.5, Na<=0.9) [RHS<=0.7]` | #14217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13786 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13787, #13887 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13792 `K <- (Ba<=0, ID<=7, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13981 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13793 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13888 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13794, #13795, #14078 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13798 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13800 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13801, #13893, #13984, #13985, #13986 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14318 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13806, #13817 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13808 `K <- (Ba<=1, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #13850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13813 `K <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #14233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13820 `K <- (Al<=0.4, Ca<=1, ID<=6, Si<=1.5) [RHS<=0.7]` | #13898 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13823 `K <- (Al<=0.2, Ca<=1, ID<=13, Si<=0.5) [RHS<=0.7]` | #13826, #13827 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13829 `K <- (Al<=0.2, Ca<=0, ID<=15, Si<=1.3) [RHS<=0.7]` | #13940, #14223 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14010 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=1.1, Type<=1) [RHS<=0.7]` | #13833, #13926, #14263, #14264, #14328 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13834 `K <- (Ca<=0, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #14061, #14116 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13879, #13943 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14285 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #13838, #13878, #14115 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13859 `K <- (Al<=0.6, Ba<=0, Na<=1, Si<=0.2, Type<=2) [RHS<=0.7]` | #13857, #13906, #13908 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13916 `K <- (Al<=0.4, Ba<=0, Na<=0.6, Si<=0.2) [RHS<=0.7]` | #13858, #13862 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14141 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #13861, #14137, #14160, #14206 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14287 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13876, #13997, #14046, #14226, #14272 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13877 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #14114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13889 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #14256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13891 `K <- (Ba<=1, Ca<=3, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #14127, #14132 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13949 `K <- (Ba<=0, ID<=5, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=0.7]` | #13900, #14007, #14077 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13901 `K <- (Ba<=0, Ca<=2, ID<=6, Si<=0.8, Type<=0) [RHS<=0.7]` | #13950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14171 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #13904, #14161, #14170, #14179, #14180, #14211, #14213, #14214, #14244 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14155 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.3) [RHS<=0.7]` | #13907, #14165, #14177 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13924 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.3) [RHS<=0.7]` | #13927, #14008 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13925 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #13930, #14009 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13928 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #13933, #14022, #14070, #14276 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13936 `K <- (Al<=0.5, Mg<=1.2, Si<=0, Type<=4) [RHS<=0.7]` | #14096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13952 `K <- (Ba<=0, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13948, #14095 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #14045, #14242, #14247 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13987 `K <- (Al<=1.1, Ca<=1, Fe<=0, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #14011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14006 `K <- (Al<=1.1, Ba<=0, Ca<=2, ID<=13, Si<=0.4, Type<=0) [RHS<=0.7]` | #14229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14310 `K <- (Ca<=0, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14018, #14021, #14062, #14274, #14313 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14054, #14055, #14288 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14031 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #14032, #14057, #14058, #14216, #14300, #14311 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14035, #14162, #14172, #14173, #14181, #14204, #14215 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14053 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.7]` | #14212, #14248 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14060 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14178 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14069 `K <- (Al<=0.4, Ca<=1, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #14113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14097 `K <- (Al<=0.1, Na<=0.4, Si<=0.2, Type<=1) [RHS<=0.7]` | #14072, #14315 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14189 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=0.7, Na<=1.1) [RHS<=0.7]` | #14079, #14185, #14188 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14104 `K <- (Al<=0, Ba<=0, Mg<=1.3) [RHS<=0.7]` | #14282, #14296 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14156 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #14182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14174 `K <- (Al<=1.5, Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #14203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14196 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Na<=0.4) [RHS<=0.7]` | #14254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14200 `K <- (Al<=0.2, Ba<=0, Ca<=2, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #14197, #14201 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14284 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #14236 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14698 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14329 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14900 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14955, #14956, #15193 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #15383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14333 `K <- (Al<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14337, #14348, #14421, #14428, #14435, #14438, #14444, #14484, #14525, #14559, #14611, #14616, #14668, #14693, #14713, #14774, #14776, #14799, #14845, #14857, #14859, #14863, #14866, #14886, #14920, #14924, #14979, #15079, #15093, #15112, #15115, #15128, #15205, #15230, #15251, #15253, #15271, #15382 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #14614, #15369 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14439, #14440, #14487, #14488, #14530, #14533, #14566, #14567, #14568, #14572, #14573, #14612, #14621, #14627, #14709, #14725, #14782, #14791, #14793, #14795, #14797, #14852, #14853, #14855, #14887, #15063, #15064, #15066, #15067, #15068, #15069, #15070, #15077, #15080, #15096, #15097, #15099, #15140, #15141, #15142, #15143, #15144, #15147, #15148, #15149, #15150, #15151, #15153, #15154, #15179, #15223, #15264, #15265, #15288, #15289, #15290, #15329, #15330, #15362 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=K, soglia 0.6 | #15041 `K <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=0.6]` | #14338, #14375, #14459, #14462, #14466, #14501, #14623, #14625, #14691, #14726, #14894, #14931, #14976, #15035, #15159, #15164, #15199, #15200, #15331, #15343 | condizione ridondante × 17; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14500, #14626, #14729, #14787, #15155, #15357 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14341 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #14461, #14470, #14471, #14536, #14565, #14592, #14790, #14860, #14921, #14987, #15026, #15118, #15168, #15360, #15361 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14344 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14423, #14431, #14524, #14557, #14741, #15049, #15355 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #15208 `K <- (Al<=0, Mg<=1.3, Na<=0.5, Type<=4) [RHS<=0.6]` | #14345, #14450 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14346 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14509 `K <- (Al<=1.1, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #14347, #14515, #15210 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14685 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14349, #14351, #14362, #14368, #14656, #14831, #14844, #14854, #14867, #15174 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14350, #14365, #14366, #14370, #14838, #14840 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14357 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14352, #14480, #14646, #15004 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14353, #14356, #14645, #14877, #14996 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14354 `K <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14355, #14655 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14673 `K <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14358, #14414, #14481, #14599, #14647, #15173 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14684 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14359, #14361, #14836, #14881, #15003, #15363 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14507 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #14360, #14424, #14432, #14443, #14445, #14529, #14610, #14615, #14619, #14690, #14694, #14756, #14775, #14919, #14978, #15032, #15055, #15103, #15114, #15127, #15132, #15243, #15270, #15379 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14670 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14363, #14369, #14482, #14653, #14687, #15001 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14364, #14483, #14654, #14770 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14882 `K <- (Al<=0.1, ID<=5, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14367 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #14371, #15102 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14773 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #14372, #14418 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14373 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14454, #14458, #14624, #14695, #14777, #15033, #15255 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14374 `K <- (Al<=0, Ba<=0, Mg<=1.3, Na<=0.5) [RHS<=0.6]` | #14451, #14455, #14692, #15034 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14377 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14465, #14898 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15163 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #14378, #14702, #15065 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14385 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.4) [RHS<=0.6]` | #14379, #14389, #14392, #14463, #14521, #15030, #15108, #15224 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14380 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14401, #14402, #14412, #14814 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14826, #15175, #15180, #15287 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14383, #15000 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14384 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.4) [RHS<=0.6]` | #14403, #14448, #14464, #14478, #14523, #14581, #14594, #15107, #15177 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14386 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.3) [RHS<=0.6]` | #14842, #14889, #15366 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14388, #14686, #14712, #15098, #15252, #15376 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14819 `K <- (Ba<=0, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #14390, #14817 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14841 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #14391, #14839 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #14393, #15022, #15029 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15010 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #14394, #14404, #15009, #15012, #15021 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14395 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14416 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14396 `K <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14411 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14582 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #14397, #15017 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14585 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #14398, #14437, #14587, #14589, #14918, #15011, #15228, #15267 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14400 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14399, #14822, #14823, #15116, #15119, #15169 | sbilanciata × 6 |
| RHS=K, soglia 0.6 | #15044 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #14406, #15046 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14407 `K <- (Al<=1, Ba<=0, ID<=12, Mg<=0.2, Na<=0.9, Si<=1.5) [RHS<=0.6]` | #14408, #14409, #14410 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14415 `K <- (Al<=1.3, Ba<=0, ID<=4, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.6]` | #14771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14417 `K <- (Al<=0, Ba<=0, Mg<=1.3, Type<=3) [RHS<=0.6]` | #14560, #15145 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14717 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15104 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #14420, #14721, #14722, #14723, #14942, #15036, #15057, #15091, #15260 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #14425, #15244, #15272 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14429 `K <- (Ca<=1, ID<=4, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14426, #14675 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15245 `K <- (Ca<=1, ID<=4, Mg<=0.3, Si<=1.4) [RHS<=0.6]` | #14427, #14766, #15232 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14430 `K <- (Ca<=1, ID<=3, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14671, #14850, #15280 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14434, #14676 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14436 `K <- (Ca<=2, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14574, #14682, #14872 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15084 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14541 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15365 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.4) [RHS<=0.6]` | #14446, #14467, #14469, #14590, #14820, #15008, #15105, #15109, #15167 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14888 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #14447, #15081, #15367 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14578 `K <- (Al<=0, ID<=15, Mg<=1.3, Na<=0.5) [RHS<=0.6]` | #14452, #14620, #15256, #15269 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14457 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.3, Type<=4) [RHS<=0.6]` | #14453, #14697 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14637 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #14460, #15386 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14591 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #14468, #14835, #15126 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14472, #14522, #14812, #14821, #15024, #15106, #15229 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14473 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #14593, #15025, #15368 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14476 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #14577, #14608, #14649, #14864, #14879 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14846 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14479 `K <- (Al<=1.4, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #14595, #15110 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14485 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #14526, #14580, #14635, #14800, #14912, #14981, #15165, #15231, #15273 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14489 `K <- (Ca<=0, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=0.6]` | #14519, #15058 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15042 `K <- (Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14490, #15328 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14498 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14496, #14517, #15212, #15213, #15307, #15310 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14499 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #15085, #15220 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14906 `K <- (Ba<=1, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14503, #15338 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14506 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15222 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14508, #15296, #15297 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15211 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #14510, #15209 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15326 `K <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #14511, #14743, #14755, #15301, #15325 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15302 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.5, Si<=0.8) [RHS<=0.6]` | #14512, #14516, #15303 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14514 `K <- (Al<=1.1, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #15221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #15082 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14785, #15061, #15062, #15071 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14540 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #14538, #15083, #15181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14715 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #14539, #14714, #15087, #15134, #15135, #15136, #15182, #15190 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542, #14658, #15060 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14732 `K <- (Al<=0.5, Na<=1.5, Si<=0, Type<=3) [RHS<=0.6]` | #14544, #14555, #15233, #15236, #15239, #15241, #15283 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14890 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14545, #14786, #14788, #15158, #15216, #15219 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14548 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #14754, #15198 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14550 `K <- (Ba<=0, Mg<=0, Na<=1.1, Si<=0.8, Type<=2) [RHS<=0.6]` | #14607, #14736, #14943, #14946, #14947, #14948, #14950, #14984, #14986, #15038, #15039, #15101, #15186, #15189 | sbilanciata × 8; condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14663, #15217 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14794 `K <- (Ba<=1, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14728 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14792 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14733, #15073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15333 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #14554, #14798 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15215 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14556, #14749, #14779 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15372 `K <- (Ba<=1, ID<=3, Na<=0.2, Si<=1.4) [RHS<=0.6]` | #14575, #14876, #15370 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14576 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #14833 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14579 `K <- (Al<=1, Ba<=0, Ca<=1, ID<=13, Mg<=0.1, Type<=0) [RHS<=0.6]` | #15045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14916 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #14583, #14988, #15226 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14586 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #15225 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14596 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.2, Na<=0.9, Si<=1.5) [RHS<=0.6]` | #14598, #14847 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14597 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.5) [RHS<=0.6]` | #14848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14767 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14600, #14758, #14769, #14993 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14601 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #15161, #15378, #15385 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14602 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #15160 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14604 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14972 `K <- (Al<=0.5, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.3) [RHS<=0.6]` | #14605, #14974, #15040 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14703 `K <- (Al<=0.5, Ba<=0, Fe<=0, ID<=5, Mg<=1.3) [RHS<=0.6]` | #14609, #14707 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14617 `K <- (Al<=0, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=0.6]` | #14742, #15054, #15078, #15201 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15341 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14622, #14659, #14660, #15311 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15340 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14628, #14665, #14970, #15320, #15359 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #15204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14633 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14701, #15076, #15339 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14636 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #14802, #14999, #15188 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14666 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14638 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14642, #14997, #15292 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14640 `K <- (Al<=0.7, Ca<=1, ID<=6, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #14998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Na<=0.3) [RHS<=0.6]` | #14643, #15031 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14829 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14644, #15005 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14650 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14651, #14869 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14652 `K <- (Al<=0.8, Ca<=3, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15206 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #14667, #15248 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14672 `K <- (Ca<=1, ID<=15, Na<=0, Si<=1.5) [RHS<=0.6]` | #14678, #14796, #14815, #14884, #14922, #15156, #15373 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14990 `K <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=0.6]` | #14674, #14803, #14856, #14982, #15138, #15277, #15299, #15380 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14885 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14680, #15377 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14880, #15002, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14874 `K <- (Al<=0.5, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14688, #14837, #15176 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15121 `K <- (Al<=0.7, Ba<=0, Ca<=2, ID<=6, Na<=0.3) [RHS<=0.6]` | #14689, #15014 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14699 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14700 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14957, #14959 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15139 `K <- (Ba<=1, Fe<=0, ID<=2, Na<=0.2) [RHS<=0.6]` | #14704 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14719 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #14716, #15086, #15133, #15137, #15183, #15191 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14941 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.6]` | #14720, #14949, #15089 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14734 `K <- (Al<=0.8, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.6]` | #14932, #15254 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14934 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14735, #14737, #14738, #14939, #14971, #15088, #15184, #15185, #15187 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14744 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14960 `K <- (Al<=0.5, Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14745 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14781 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #14746, #14961 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14747, #14778, #15194, #15214, #15218 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14925 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #14748, #14963, #15195, #15315 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15072 `K <- (Al<=0.8, Ba<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #14750, #15075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14752, #14967, #15196, #15319 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14753 `K <- (Al<=0.3, Ca<=3, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #15197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14757 `K <- (Al<=1.1, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #14991, #15295 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14994 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #14759, #14760, #14992 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15275 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14761, #14762, #14765, #15227, #15293 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #15246 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14763, #14764, #14995, #15247, #15249 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14768 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14780 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #15192 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15298 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14808 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #14809, #15308, #15309 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #15305, #15306 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #15259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14824 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #15020, #15120, #15170 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14832 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14830, #14834 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14843 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #15172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14849 `K <- (Al<=0, Ca<=1, ID<=15, Si<=1.5) [RHS<=0.6]` | #14862, #14865, #15095 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15381 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #14858 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14861 `K <- (Al<=0, Ca<=1, ID<=5, Na<=0.8) [RHS<=0.6]` | #15113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14911 `K <- (Ca<=0, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14871, #15048, #15207 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14873 `K <- (Al<=0.2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #15006 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15371 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14878, #14883, #15374 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14891 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14928, #15094 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14938, #14953, #15037 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #15050 `K <- (Ba<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14896, #14944, #14951, #14983, #14985 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14964, #14975, #15312 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14909 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #15352, #15356 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14989 `K <- (Al<=0.1, Ca<=0, Na<=0.2) [RHS<=0.6]` | #14917, #14977, #15242, #15258, #15279, #15384 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14923 `K <- (Al<=0.3, Ba<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14930 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14935 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.9) [RHS<=0.6]` | #14929, #15090 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14933 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #14936, #14937 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14962 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14966 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #15316, #15318 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15348 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14968, #15322 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15013 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=0.6]` | #15015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15016 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #15018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15117 `K <- (Al<=0.6, Ba<=0, Ca<=2, ID<=5, Na<=0.8) [RHS<=0.6]` | #15019, #15023, #15028, #15178 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15053 `K <- (Al<=0, Ca<=1, Mg<=1.5, Type<=3) [RHS<=0.6]` | #15146, #15257 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #15202 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15130 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #15268, #15274 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15291 `K <- (Al<=1, Ca<=1, ID<=5, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #15294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15300 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #15304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15342 `K <- (Al<=0, Mg<=1.3, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #15323 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15353 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15324 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15663 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #15387, #15415, #15441, #15442, #15443, #15488, #15489, #15497, #15520, #15537, #15538, #15621, #15647, #15648 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15388 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #15414, #15637 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15389 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #15455, #15491, #15510, #15638, #15657 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #15390 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #15391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15656 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15392, #15503, #15526, #15528, #15530, #15595, #15600, #15658 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15649 `K <- (Al<=0.5, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15394, #15397, #15532, #15539, #15619, #15630 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15399 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #15395, #15398, #15404, #15405, #15407, #15408, #15409, #15410, #15411, #15412, #15413, #15417, #15418, #15419, #15421, #15422, #15423, #15426, #15427, #15430, #15431, #15432, #15436, #15437, #15438, #15439, #15440, #15444, #15445, #15446, #15447, #15449, #15450, #15451, #15452, #15456, #15458, #15460, #15466, #15468, #15469, #15470, #15474, #15483, #15484, #15485, #15486, #15487, #15493, #15494, #15496, #15500, #15501, #15502, #15504, #15505, #15507, #15508, #15512, #15513, #15517, #15519, #15524, #15541, #15543, #15550, #15551, #15561, #15571, #15582, #15594, #15614, #15628, #15641, #15652, #15660, #15666 | condizione ridondante × 71; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #15653 `K <- (Al<=0.5, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15396, #15420, #15429, #15522, #15531, #15547, #15599, #15618, #15629, #15654 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 0.5 | #15402 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #15478, #15558, #15580, #15588, #15604, #15608, #15634 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15403 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #15467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15416 `K <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.5]` | #15448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15425 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #15471, #15553, #15554 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15545 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15428, #15591 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15433 `K <- (Al<=1.1, Ba<=0, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15495, #15611 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15624 `K <- (Ba<=0, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15434, #15457, #15615 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15454 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #15435, #15625 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15453 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #15499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15462 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15603, #15635 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15464 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #15605, #15633 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15465 `K <- (Ca<=2, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15606, #15632 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15492 `K <- (Al<=0, ID<=8, Mg<=1.3, Na<=0.5) [RHS<=0.5]` | #15472, #15473, #15525, #15527, #15592, #15593, #15596, #15643, #15644, #15645, #15668, #15669 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #15586 `K <- (Ca<=0, Na<=0, Si<=0.3) [RHS<=0.5]` | #15498, #15511, #15514, #15518, #15523, #15533, #15542, #15552, #15562, #15573, #15584, #15598, #15610, #15620, #15640, #15642, #15659, #15665, #15667 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15664 `K <- (Ca<=0, ID<=6, Na<=0.2) [RHS<=0.5]` | #15509, #15529, #15546, #15559, #15567, #15572, #15574, #15583, #15585, #15597, #15601, #15639 | condizione ridondante × 12 |
| RHS=K, soglia 0.5 | #15516 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #15540, #15549, #15556, #15579, #15623, #15627, #15631, #15651, #15661, #15662 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15536 `K <- (Ca<=2, ID<=3, Na<=0, Si<=1.5) [RHS<=0.5]` | #15521, #15544, #15548, #15560, #15568, #15576, #15589, #15613, #15626, #15646, #15655 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #15602 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #15578 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15670 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #15797, #15803, #15875 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #15671 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #15754, #15774, #15794, #15867 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #15672 `K <- (Al<=0, ID<=8, Na<=0.1) [RHS<=0.4]` | #15674, #15677, #15688, #15690, #15692, #15694, #15697, #15700, #15702, #15704, #15706, #15709, #15717, #15719, #15720, #15726, #15728, #15730, #15731, #15733, #15736, #15739, #15743, #15750, #15753, #15757, #15759, #15763, #15765, #15766, #15771, #15775, #15776, #15778, #15779, #15792, #15793, #15795, #15796, #15800, #15813, #15814, #15815, #15818, #15820, #15821, #15825, #15827, #15833, #15837, #15839, #15842, #15844, #15850, #15854, #15855, #15857, #15868, #15869, #15870, #15871, #15877, #15881, #15882, #15884, #15885 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #15673 `K <- (Al<=0.8, ID<=2, Na<=0) [RHS<=0.4]` | #15676, #15680, #15689, #15691, #15693, #15696, #15699, #15701, #15703, #15705, #15708, #15716, #15718, #15725, #15727, #15729, #15732, #15734, #15737, #15742, #15745, #15756, #15758, #15762, #15764, #15769, #15773, #15785, #15804, #15807, #15822, #15823, #15829, #15836, #15838, #15840, #15843, #15853, #15856, #15864, #15883, #15886 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #15675 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #15789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15678 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15782, #15783, #15805, #15806, #15808, #15809, #15810, #15811, #15828 | condizione ridondante × 9 |
| RHS=K, soglia 0.4 | #15761 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #15681, #15685 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #15879 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #15682, #15735, #15873 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #15686 `K <- (Al<=0.8, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.4]` | #15760 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15721 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #15872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15768 `K <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.4]` | #15722, #15723, #15724, #15770 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15740 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #15847, #15851 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15802 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0) [RHS<=0.4]` | #15767, #15831, #15832, #15874, #15878 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15772 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #15876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15819 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #16006 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #15887, #15889, #15890, #15891, #15893, #15894, #15895, #15896, #15901, #15902, #15904, #15905, #15906, #15909, #15911, #15912, #15913, #15915, #15919, #15920, #15922, #15923, #15924, #15925, #15926, #15927, #15929, #15930, #15931, #15933, #15934, #15936, #15937, #15939, #15940, #15941, #15948, #15950, #15952, #15953, #15956, #15957, #15959, #15961, #15962, #15967, #15970, #15971, #15972, #15973, #15980, #15981, #15982, #15984, #15985, #15988, #15994, #15996, #15997, #15998, #16002, #16003, #16004, #16005, #16010, #16015, #16017, #16018, #16019, #16021, #16022, #16024, #16025, #16027, #16028, #16033, #16035, #16036, #16038 | condizione ridondante × 79 |
| RHS=K, soglia 0.3 | #15888 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #15908, #15921, #15947 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #15897 `K <- (Al<=0.6, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.3]` | #15898, #15916, #15932, #16008 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15899 `K <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15928, #16026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #16032 `K <- (Al<=0.8, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15900, #15917, #15918, #15958, #15983, #16007, #16009, #16016, #16020, #16031 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.3 | #15938 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #15942, #15974, #15986 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15946 `K <- (Al<=0, ID<=4, Mg<=1.5, Na<=0.5) [RHS<=0.3]` | #15955, #15960, #16034, #16037 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16039 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #16040, #16041, #16043, #16047, #16050, #16052, #16056, #16059, #16064, #16066, #16068, #16069, #16072, #16076, #16079, #16082, #16085, #16090, #16092, #16094, #16099, #16102, #16105, #16108, #16111, #16115, #16118, #16125, #16127, #16129, #16132, #16134, #16137, #16139, #16141, #16144, #16147, #16153, #16158, #16160, #16162, #16166, #16168, #16176, #16179, #16184, #16186, #16187, #16189, #16194, #16195, #16199, #16202, #16206, #16211, #16217, #16227, #16232, #16238, #16241, #16244, #16247, #16251, #16257, #16258, #16264, #16268, #16274, #16279, #16284, #16287, #16289, #16290 | condizione ridondante × 69; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.2 | #16042 `K <- (Al<=0.8, ID<=1, Na<=0) [RHS<=0.2]` | #16046, #16048, #16051, #16053, #16057, #16063, #16065, #16067, #16071, #16074, #16077, #16080, #16083, #16086, #16091, #16093, #16097, #16101, #16104, #16107, #16110, #16114, #16116, #16124, #16126, #16130, #16133, #16136, #16138, #16140, #16142, #16145, #16150, #16154, #16163, #16164, #16170, #16177, #16183, #16192, #16197, #16200, #16203, #16207, #16215, #16220, #16230, #16237, #16240, #16243, #16246, #16250, #16255, #16262, #16276, #16291 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #16073 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16049, #16058, #16060, #16096, #16098, #16113, #16119, #16122, #16236 | condizione ridondante × 9 |
| RHS=K, soglia 0.2 | #16148 `K <- (Al<=0, ID<=6, Mg<=0.8, Na<=0.4) [RHS<=0.2]` | #16061, #16062, #16149, #16152, #16180, #16181, #16256, #16278 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #16075 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #16078, #16081, #16084, #16100, #16103, #16106, #16109, #16112, #16117, #16128, #16143, #16146, #16151, #16155, #16159, #16161, #16165, #16167, #16175, #16178, #16182, #16185, #16196, #16209, #16216, #16224, #16231, #16248, #16253, #16263, #16267, #16272, #16277, #16281, #16286, #16288, #16293 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=K, soglia 0.2 | #16225 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #16169, #16171 | condizione ridondante × 2 |
| RHS=K, soglia 0.2 | #16190 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #16198, #16201, #16205, #16208, #16214, #16219, #16229, #16233, #16239, #16242, #16245, #16249, #16252, #16254, #16259, #16265, #16270, #16275, #16280, #16285, #16292 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.2 | #16273 `K <- (Al<=0.4, ID<=5, Na<=0.3, Si<=0) [RHS<=0.2]` | #16282, #16283 | condizione ridondante × 2 |
| RHS=K, soglia 0.1 | #16294 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #16295, #16298, #16303, #16304, #16308, #16315, #16318, #16319, #16320, #16321, #16322, #16329, #16338, #16341, #16352, #16354, #16356, #16369, #16371, #16378, #16388, #16400, #16410, #16413, #16415, #16417 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.1 | #16404 `K <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0) [RHS<=0.1]` | #16324, #16327, #16328 | condizione ridondante × 3 |
| RHS=K, soglia 0.1 | #16337 `K <- (Ca<=2, ID<=1, Na<=0, Si<=0.7) [RHS<=0.1]` | #16343, #16353, #16355, #16357, #16370, #16384, #16394, #16399, #16409, #16414, #16416, #16418 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=K, soglia 0 | #16422 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #16423, #16425, #16427, #16428, #16432, #16434, #16435, #16437, #16439, #16441, #16447, #16453, #16454, #16457, #16458, #16460, #16462, #16469, #16471, #16472, #16473, #16474, #16476, #16477 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 11 | #16482 `Ca <- (Fe<=15) [RHS<=11]` | #16479, #16481, #16483, #16484 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #16486 `Ca <- (Al<=0.7) [RHS<=10]` | #16490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16491 `Ca <- (Al<=0.6) [RHS<=9]` | #16493, #16504 | condizione ridondante × 2 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16502 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16494, #16503, #16505, #16507 | condizione ridondante × 4 |
| RHS=Ca, soglia 9 | #16496 `Ca <- (Mg<=1.5, Na<=1.5) [RHS<=9]` | #16497, #16499 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #16498 `Ca <- (Ba<=0, Na<=1.5) [RHS<=9]` | #16501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16510, #16520, #16531, #16533 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16535 `Ca <- (K<=1.3, Si<=1) [RHS<=8]` | #16512 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16528 `Ca <- (Al<=0.9, Si<=1.5) [RHS<=8]` | #16513, #16515, #16519, #16524, #16536 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16514 `Ca <- (Al<=1.5, Ba<=0, Si<=1.5) [RHS<=8]` | #16516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16537 `Ca <- (Al<=0.6, Mg<=1.5) [RHS<=8]` | #16521, #16527 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16530, #16538 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16539 `Ca <- (Al<=0.4, ID<=15, Na<=0.7) [RHS<=7]` | #16540, #16558, #16559, #16560 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16585, #16610, #16627 | condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #16611 `Ca <- (K<=1.2, Na<=1.5, Si<=1.5) [RHS<=7]` | #16542, #16561, #16602 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16544, #16548, #16584, #16586, #16608, #16614 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16579 `Ca <- (K<=1.5, Na<=0) [RHS<=7]` | #16547, #16589 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16551 `Ca <- (Ba<=0, K<=1, Si<=1.1) [RHS<=7]` | #16554, #16557, #16600 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16552 `Ca <- (Ba<=0, K<=1.5, Si<=0.7) [RHS<=7]` | #16556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16564 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #16563, #16596, #16598 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16566 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16622 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #16570 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16572 `Ca <- (Al<=1.5, Si<=0.7, Type<=4) [RHS<=7]` | #16578, #16603 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16574 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #16573, #16577 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16576 `Ca <- (ID<=14, K<=0.2) [RHS<=7]` | #16575, #16618, #16620 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16580 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #16581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16587 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #16617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16597 `Ca <- (ID<=14, K<=0.4, Na<=0.8) [RHS<=7]` | #16593, #16594 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16628 `Ca <- (Na<=1.5, Si<=1.5, Type<=2) [RHS<=7]` | #16601 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16609 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16633 `Ca <- (Al<=0.8, Na<=1.4, Si<=0.5) [RHS<=6]` | #16632, #16660, #16665, #16666, #16719, #16763 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16810 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16686, #16765 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16671 `Ca <- (Al<=0.2, Ba<=0, Si<=1.1) [RHS<=6]` | #16639, #16766, #16793 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16640 `Ca <- (Al<=0.7, K<=0.1, Si<=1.1) [RHS<=6]` | #16767, #16800 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #16641, #16647 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16678 `Ca <- (Ba<=1, Mg<=1.5, Si<=0.2) [RHS<=6]` | #16648, #16716, #16720, #16812 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16649, #16803 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16651, #16654, #16695, #16721, #16722, #16726, #16732, #16734, #16744, #16762, #16782, #16788 | condizione ridondante × 12 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16653 `Ca <- (Al<=1.5, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=6]` | #16780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16655 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #16680, #16758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #16659 `Ca <- (Al<=0.8, K<=1, Na<=1.2, Si<=1.1) [RHS<=6]` | #16656, #16723, #16739 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16741 `Ca <- (Al<=0.6, Ba<=0, Na<=1.5, Si<=1.5) [RHS<=6]` | #16657, #16661, #16738 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16773 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #16658, #16664, #16777 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16662 `Ca <- (Al<=0.8, K<=1.3, Na<=0.5, Si<=1.5) [RHS<=6]` | #16737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16663, #16764 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16775 `Ca <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=6]` | #16667, #16778 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16672 `Ca <- (Al<=1, Ba<=0, ID<=15, Na<=1.5, Si<=1.5) [RHS<=6]` | #16709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16748 `Ca <- (Al<=0.7, Na<=1.5, Si<=1.5, Type<=0) [RHS<=6]` | #16673, #16749, #16796 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16808 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #16674, #16754 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16735 `Ca <- (Al<=1.5, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #16675, #16740, #16781 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16689 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #16676, #16790 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16731 `Ca <- (ID<=15, K<=1, Na<=1, Si<=1.5) [RHS<=6]` | #16677, #16693, #16711, #16712, #16729, #16786 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16682, #16725, #16783 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16691 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #16757 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16694 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.6) [RHS<=6]` | #16761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16733 `Ca <- (Al<=0.2, Mg<=1.5, Type<=4) [RHS<=6]` | #16699 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16701 `Ca <- (Al<=0.1, ID<=15, Si<=1.5) [RHS<=6]` | #16791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16704 `Ca <- (Al<=0.6, ID<=15, Si<=0.4) [RHS<=6]` | #16707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16802 `Ca <- (Al<=1, ID<=11, Na<=1.5, Si<=1.5) [RHS<=6]` | #16708 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16730 `Ca <- (ID<=15, K<=1.3, Na<=1, Si<=0.9) [RHS<=6]` | #16710 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16770 `Ca <- (K<=1.3, Na<=0.5, Si<=1) [RHS<=6]` | #16714, #16776 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16715 `Ca <- (Ba<=0, Na<=0.3, Si<=1.2) [RHS<=6]` | #16771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16728 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16736 `Ca <- (Al<=1, Ba<=0, Na<=1.4, Si<=0.6) [RHS<=6]` | #16742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16787 `Ca <- (Al<=0.5, K<=0.1, Type<=0) [RHS<=6]` | #16745, #16794 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16746, #16747 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16751 `Ca <- (Al<=1, Na<=1.4, Si<=0.6, Type<=1) [RHS<=6]` | #16752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16753 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16799 `Ca <- (Al<=0.4, K<=0.4, Si<=1.1, Type<=4) [RHS<=6]` | #16768, #16769, #16798 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16854 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #16814, #17113 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16817, #16960 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #16818, #17104, #17116, #17192 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16952 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #16819 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16855 `Ca <- (ID<=5, Na<=0.2) [RHS<=5]` | #16820, #17119 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17091 `Ca <- (Al<=0.1, ID<=15, Si<=0.6) [RHS<=5]` | #16821, #17054 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16831 `Ca <- (Al<=0.5, Na<=1.2, Si<=0.1) [RHS<=5]` | #16822, #16832, #17041 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16824 `Ca <- (Al<=0.5, Na<=0.3, Si<=0.5) [RHS<=5]` | #17044 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16825 `Ca <- (Al<=0.4, Na<=0, Si<=1.5) [RHS<=5]` | #16863, #17045, #17147 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #16933, #17020 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16828 `Ca <- (Al<=0, Na<=1.5, Si<=1.4) [RHS<=5]` | #17148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #17076 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16992 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #16830, #16853, #16917, #16932, #16943, #17019 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17198 `Ca <- (Al<=1, K<=0.7, Mg<=1.2, Type<=3) [RHS<=5]` | #16836, #16838, #16911, #16926, #16955, #17098, #17175, #17197, #17199 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17196 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Type<=3) [RHS<=5]` | #16837, #17075, #17096, #17097 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #17059, #17072 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16842 `Ca <- (Mg<=1.5, Si<=1.4, Type<=1) [RHS<=5]` | #16901, #16904, #16905, #17092, #17143, #17160, #17165, #17168 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16843 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #16886, #16909, #17109, #17161, #17162, #17164, #17166 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16844 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #17154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845, #16997 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17178 `Ca <- (Ba<=0, ID<=12, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16850, #16851, #16852 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16856, #16976, #16981, #17128, #17131, #17132 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #17127 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16859, #16860, #16862, #16888, #16916, #16972, #17050, #17051 | condizione ridondante × 8 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #16861, #17047 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16864 `Ca <- (Al<=0, Na<=1.5, Type<=0) [RHS<=5]` | #16867, #16964, #16996 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16924 `Ca <- (Al<=0.9, K<=1.2, Mg<=1.5, Si<=0.5) [RHS<=5]` | #16869, #16870, #16906, #16925, #17106, #17177 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16871, #16883, #16884, #17017, #17107 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #16907 `Ca <- (K<=1, Mg<=1.5, Si<=1.5, Type<=4) [RHS<=5]` | #16872, #16908, #16999, #17000, #17001, #17002, #17013, #17014, #17015, #17016 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 5 | #16962 `Ca <- (Al<=0.5, ID<=15, K<=0.1) [RHS<=5]` | #16873, #16878, #17055 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16874 `Ca <- (Al<=0.8, ID<=13, K<=1.3, Na<=0.4, Si<=0.8) [RHS<=5]` | #16875, #16877, #16974, #16975, #16977 | sbilanciata × 5 |
| RHS=Ca, soglia 5 | #17010 `Ca <- (ID<=15, K<=0.5, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17089, #17187 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16971 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16887, #16890, #16892, #16967, #16969, #16970, #17049, #17052 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17053 `Ca <- (K<=0.3, Na<=0.4, Si<=1.5, Type<=0) [RHS<=5]` | #16889 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16922 `Ca <- (Al<=1, Na<=1.3, Si<=0, Type<=0) [RHS<=5]` | #16893, #17046 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17124, #17126, #17170, #17181, #17182 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17088, #17171, #17173 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17159 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=5]` | #16898, #17125 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16899, #16946, #17156 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #16902, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16947 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.5) [RHS<=5]` | #16903, #16998 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17093 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=5]` | #16910, #16954, #17056, #17094, #17105, #17144, #17146, #17163, #17169, #17176 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16912 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #16914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17030 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #16920, #17140 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16993 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #16921, #16923 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16927, #16958, #17101, #17103 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #16929, #17031, #17033, #17141, #17142 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17060 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #16930, #16994 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #16939, #17034, #17037, #17038 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #17080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16938 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9) [RHS<=5]` | #16940, #17036 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16941 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #17035, #17039, #17120 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17073 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #16944, #16945 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16957, #16991, #17095, #17145 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16959, #17115 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16990 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16973 `Ca <- (Al<=0.4, ID<=15, Na<=0.9, Si<=1.5, Type<=1) [RHS<=5]` | #16978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16979 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16984 `Ca <- (Al<=1, ID<=15, Na<=1.3, Si<=0.1) [RHS<=5]` | #16987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16985 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17011 `Ca <- (ID<=15, K<=0.4, Si<=0.3) [RHS<=5]` | #16988, #17086 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17003 `Ca <- (Al<=0.2, K<=1.2, Si<=0) [RHS<=5]` | #17006, #17007 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #17004 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #17065, #17081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #17112 `Ca <- (Al<=0.3, K<=0, Mg<=1.5) [RHS<=5]` | #17008, #17040, #17043 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #17012, #17100, #17117, #17129, #17172 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #17018 `Ca <- (Al<=0.3, K<=1.2, Na<=1.5, Si<=0.5) [RHS<=5]` | #17136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17022 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #17021, #17029, #17134 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17026 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #17023, #17032, #17135 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17024 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #17133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17027 `Ca <- (Al<=0.4, K<=0.4, Na<=0.9, Si<=1.4) [RHS<=5]` | #17042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17062 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #17102 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17070 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.4) [RHS<=5]` | #17157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17083 `Ca <- (Al<=0.2, ID<=14, Si<=0.6) [RHS<=5]` | #17071 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17079 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #17137 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17158 `Ca <- (Mg<=0, Na<=0.6, Si<=1.2) [RHS<=5]` | #17108 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17202 `Ca <- (Al<=0, ID<=9, Na<=1.5) [RHS<=4]` | #17409, #17628 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17624 `Ca <- (Al<=1.5, ID<=1, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17203 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17205, #17439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17364 `Ca <- (K<=0.2, Na<=0, Si<=1.4) [RHS<=4]` | #17206, #17220, #17499, #17577 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17346, #17476, #17592, #17596 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17366 `Ca <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=4]` | #17212, #17432, #17536 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17216 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #17284, #17332, #17356, #17512, #17557, #17560, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17217, #17254, #17422, #17471, #17548 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17575, #17606, #17645 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17477 `Ca <- (Al<=0.1, K<=0.2, Na<=1.3, Si<=0.2) [RHS<=4]` | #17221, #17287, #17349, #17516 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17594 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #17222 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17676 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #17223 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17224, #17515 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17514 `Ca <- (Al<=0, Ba<=0, Na<=1, Si<=0.5, Type<=3) [RHS<=4]` | #17225, #17674 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17229 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Na<=1.5, Si<=0.3) [RHS<=4]` | #17226, #17237, #17271 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17633 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Si<=0.9) [RHS<=4]` | #17227, #17228, #17404, #17507 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17626 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Si<=1) [RHS<=4]` | #17230, #17259, #17317, #17394, #17395, #17520 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17231, #17260, #17396, #17503, #17632 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17658 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17235 `Ca <- (Al<=1, Ba<=0, ID<=14, Na<=1.3, Si<=0.1) [RHS<=4]` | #17264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17369 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #17238, #17368, #17371, #17475, #17478, #17480, #17486, #17534, #17591 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17240, #17397, #17398, #17399, #17400 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17241 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #17316, #17403, #17502 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17638 `Ca <- (Ba<=0, Mg<=1.5, Si<=1.4, Type<=2) [RHS<=4]` | #17246, #17337, #17342, #17358, #17445, #17461, #17531, #17654, #17668 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17357 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.5, Si<=0.6) [RHS<=4]` | #17247 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17564 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=4]` | #17248, #17249, #17276, #17459, #17671 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17250, #17456, #17532 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17251 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #17595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17543 `Ca <- (K<=0.9, Mg<=1.5, Na<=1, Type<=2) [RHS<=4]` | #17252, #17274, #17277, #17322, #17324, #17335, #17360, #17447, #17510, #17544, #17555, #17556, #17561, #17563, #17601, #17666 | condizione ridondante × 9; sbilanciata × 7 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17562 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=4]` | #17255 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17256, #17472 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17617 `Ca <- (Mg<=1.2, Na<=1, Si<=0.5, Type<=2) [RHS<=4]` | #17257, #17275, #17323, #17328, #17457, #17565, #17619, #17621, #17649 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17330 `Ca <- (K<=1.3, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=4]` | #17258, #17325, #17446, #17545, #17598, #17611, #17615, #17636 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17583 `Ca <- (ID<=15, K<=1.5, Na<=1, Si<=0.2) [RHS<=4]` | #17262, #17263, #17265, #17266, #17267, #17268 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #17269 `Ca <- (Al<=0.6, ID<=12, K<=1.5, Na<=1.5, Si<=0.3) [RHS<=4]` | #17401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17582 `Ca <- (ID<=15, K<=0.3, Na<=1.5, Si<=0.3) [RHS<=4]` | #17270, #17272, #17402, #17584, #17585, #17635 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17336 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.5, Type<=4) [RHS<=4]` | #17273, #17448, #17460, #17558, #17667 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17338 `Ca <- (K<=0.8, Mg<=1.3, Si<=1.5, Type<=3) [RHS<=4]` | #17278, #17321, #17326, #17333, #17443, #17444, #17451, #17464, #17467, #17468, #17469, #17530, #17637, #17669, #17672 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17521 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=4]` | #17279, #17473 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17339 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=4]` | #17280, #17283, #17362, #17450, #17501, #17529 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17551 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #17281, #17511, #17550 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17426 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6) [RHS<=4]` | #17282 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17285 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #17334, #17363, #17610 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17485 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #17286, #17299, #17484, #17513 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17291, #17292, #17293, #17301, #17302, #17305, #17350, #17392, #17492 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17345, #17354, #17355, #17493 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17294, #17303, #17304, #17306, #17347, #17487 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17495 `Ca <- (K<=0.2, Na<=1, Si<=1.1, Type<=0) [RHS<=4]` | #17297, #17488, #17496 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17300, #17498, #17500 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17308 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17309 `Ca <- (ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=4]` | #17329, #17656 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17313 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #17315, #17675 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17374 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #17314, #17597 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17419, #17427, #17602, #17620 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17559 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=4]` | #17327, #17424, #17652 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17391, #17604, #17640 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17462 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17341, #17553, #17641, #17646, #17670 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17643, #17647 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17380 `Ca <- (Al<=0.4, K<=1, Mg<=1.5, Na<=1) [RHS<=4]` | #17361, #17382, #17384, #17605, #17642, #17655 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17365 `Ca <- (K<=1.2, Na<=0, Si<=0.5) [RHS<=4]` | #17431, #17535 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17370, #17429, #17533 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17481, #17483 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17375, #17379, #17385, #17546 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17523 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17376, #17549 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17603 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.6, Type<=4) [RHS<=4]` | #17387, #17388, #17389, #17644, #17653 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17537 `Ca <- (Al<=0.2, ID<=11, Si<=0.2) [RHS<=4]` | #17405 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17542 `Ca <- (Al<=1, ID<=11, Si<=0) [RHS<=4]` | #17410, #17412, #17413 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17411, #17664 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17623 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #17414, #17415, #17622, #17639 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17417 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=4]` | #17421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17428 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=4]` | #17474 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17435 `Ca <- (Na<=1, Si<=0, Type<=0) [RHS<=4]` | #17519, #17665 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17458 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #17449, #17528 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588, #17634 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17466 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #17465, #17527 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17506, #17574, #17587 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17538 `Ca <- (Al<=0.7, ID<=15, Si<=0) [RHS<=4]` | #17541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17539 `Ca <- (Al<=0, ID<=10, Si<=1.5) [RHS<=4]` | #17540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17566 `Ca <- (ID<=15, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17578 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17579, #17580, #17581 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17586 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17590 `Ca <- (ID<=15, K<=1.5, Na<=0.5, Si<=0.3) [RHS<=4]` | #17657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17593 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #17673 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17661 `Ca <- (Al<=0.1, Na<=0) [RHS<=4]` | #17607 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17677 `Ca <- (Al<=0, ID<=9, Na<=1.3) [RHS<=3]` | #17679, #17996, #18000, #18398, #18634, #18639, #19011 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17678 `Ca <- (Al<=0, ID<=15, Na<=0.3) [RHS<=3]` | #17680, #17999, #18397, #18401, #18724, #19014 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18396 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #17681, #17730, #17741, #17847, #18632, #19015, #19016 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #19009 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=1.1) [RHS<=3]` | #17682, #18381, #18630, #19069, #19070 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17705, #17965, #18581, #18755, #18930 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17684, #17686, #17769, #17770, #17771, #17959, #18293, #18303, #18304, #18473, #19032, #19104, #19111, #19112 | condizione ridondante × 14 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17685, #17712, #17713, #17773, #17774, #17775, #17990, #17995, #18286, #18292, #18299, #18300, #18492, #18493, #18495, #18496, #18503, #18504, #18715, #18760, #18762, #18763, #18863, #18957 | condizione ridondante × 24 |
| RHS=Ca, soglia 3 | #18480 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #17687, #17963, #18753, #18857, #19110 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18338 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.8, Na<=0.3) [RHS<=3]` | #17688, #17691, #18330, #18334, #18339, #18773 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17689 `Ca <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2) [RHS<=3]` | #17696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17690, #17692, #17693, #17781, #17782, #18012, #18029, #18213, #18241, #18242, #18316, #18329, #18336, #18942, #18948, #19042 | condizione ridondante × 16 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #17694, #18009, #18269, #18353, #18415, #18456, #18730, #18866, #18943, #18996, #19086 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18452 `Ca <- (Al<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17695, #18453, #18688, #19080 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18344 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #17697, #17703, #17721, #18216, #18276, #18410, #18546, #18559, #18742, #18780 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18454 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0) [RHS<=3]` | #17698, #17881, #18337, #18950, #19082 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18405 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17699, #17808, #17818, #18210, #18555, #18793, #18831 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18674 `Ca <- (K<=1.2, Mg<=1.5, Na<=0) [RHS<=3]` | #17700, #17955, #18270, #18271, #18272, #18550, #18738, #18739, #18740, #18750, #18775, #18776, #18777, #18778, #18868, #18944, #18945, #18994, #19052, #19053, #19054 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18346 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17701, #17830, #18115, #18209, #18424, #18425, #18432, #18790 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18406 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=3]` | #17702, #17957, #18349, #18417, #18567, #18816 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #17707, #18307, #18308, #18309 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17708 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #17714, #18494, #18761 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17710 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #18490 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #17711, #18290, #18295, #18296, #18491, #18502, #18702, #18704, #18858 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #17873, #17876, #18607, #18997 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #17917, #18150, #18222, #18993, #19089, #19090, #19091 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17717 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #17878, #17897, #18107, #18976, #18980, #18984 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17793, #18173, #18974, #18983, #18989, #18990 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17779 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #17720, #18228, #18356 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17918 `Ca <- (Al<=0, Mg<=1.5, Si<=0.8) [RHS<=3]` | #17723, #17993 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18666 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #17726 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17728 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Na<=0.4, Si<=0.5) [RHS<=3]` | #17727, #18727 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18663 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #17729, #17731, #17732, #17733, #18669 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19098 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746, #18670 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18721 `Ca <- (Al<=0.5, ID<=15, Si<=0) [RHS<=3]` | #17735, #17736, #17747, #17748, #17858, #18664, #18667, #18672, #19007, #19022 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #19100 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #17737, #17742, #17743, #19101 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #17738, #19102 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17739 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.4, Si<=0.5) [RHS<=3]` | #18729 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19019 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Si<=0.7) [RHS<=3]` | #17740, #17846, #18001, #18377, #18378, #18665 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #18155, #18371, #18372, #18385, #18386, #18387, #18389 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18364 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #17753, #18004, #18373, #18383, #18384 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17754 `Ca <- (ID<=15, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #18880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17755 `Ca <- (ID<=15, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #18890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18263 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #17756, #18488, #18889 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17757, #17974, #18291, #18501, #18703, #19033 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17758 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #17780, #18238, #18239, #18257, #18981, #19081 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17907 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17899, #17901, #18243 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17761, #17877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17762 `Ca <- (Al<=0.6, K<=0.1, Na<=0.5, Type<=0) [RHS<=3]` | #18953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18598 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #17763, #17766, #17768, #17880, #17893, #17895, #17908, #17909, #18360 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #17764 `Ca <- (Al<=0, K<=0.2, Na<=1, Type<=0) [RHS<=3]` | #18234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18358 `Ca <- (Al<=0.1, K<=0, Si<=1.5, Type<=0) [RHS<=3]` | #17765, #17894 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #17767, #17900, #18975 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17772, #17983, #18709 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17975 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17776, #17777, #17986, #17992, #18298, #18301, #18302, #18512, #18696, #18700, #18705, #18706, #18707, #18708, #18711, #18712, #18716, #18718, #18859, #18861 | condizione ridondante × 15; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18514 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.5, Si<=1) [RHS<=3]` | #17783, #17788, #18028, #18687, #19122 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18576 `Ca <- (Al<=0.1, K<=0, Na<=1.3, Si<=0.4) [RHS<=3]` | #17784 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18174 `Ca <- (K<=0.4, Mg<=1.5, Si<=0.2, Type<=4) [RHS<=3]` | #17785, #17814, #18167, #18464 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #17786, #18518 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18515 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #17787, #18244, #18258, #18521 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17789, #18577, #19124 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17790 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=1) [RHS<=3]` | #18573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18991 `Ca <- (Mg<=1.5, Na<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #17794, #18676, #18692, #19114 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17795, #17958, #18112, #18433, #18460 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #17796, #18046, #18049, #18108, #18435, #18457, #18621, #18623, #18625, #18627, #18683 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #18828 `Ca <- (K<=1, Mg<=0.9, Na<=0.7, Si<=1) [RHS<=3]` | #17797, #17798, #17806, #17811, #17940, #18030, #18044, #18064, #18109, #18126, #18436, #18803, #18812, #18893, #18895, #18919, #19039 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17799, #17800, #17821, #17929, #18031, #18113, #18114, #18819 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17802, #17803, #17823, #17824, #17952, #18062, #18192, #18194, #18549, #18557, #18566, #18900, #18961 | condizione ridondante × 14 |
| RHS=Ca, soglia 3 | #17804 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.7, Si<=1, Type<=2) [RHS<=3]` | #17810, #18896, #18897, #18898, #18928 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17805, #17926, #18148, #18149, #18447, #18461, #19040 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18171 `Ca <- (K<=1.3, Mg<=0.9, Si<=1, Type<=1) [RHS<=3]` | #17807, #17833, #18147, #18151, #18170, #18172, #18181, #18441, #18458, #18624, #18682, #18770, #19034, #19120, #19121, #19134 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17809, #17925, #17949, #17951, #18058, #18116, #18140, #18141, #18444, #18445, #18446, #18838, #18846, #18921, #18922, #18923, #18926, #18927 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18402 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=3]` | #17812 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18834 `Ca <- (K<=1.1, Mg<=0.4, Na<=1.5, Si<=0.1) [RHS<=3]` | #17813, #17815, #17816, #18137, #18250 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #17819, #17820, #18061, #18110, #18144, #18411, #18426, #18427, #18428, #18438, #18556, #18820, #18924 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18826 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=3]` | #17822, #18057, #18124, #18125, #18920 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18104 `Ca <- (K<=0.6, Mg<=1.2, Na<=1.5, Si<=1.2, Type<=1) [RHS<=3]` | #17825, #17829, #17831, #17832, #18103, #18127, #18134, #18135, #18136, #18142, #18143, #18185, #18907 | sbilanciata × 7; condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18802 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.4, Si<=1.3) [RHS<=3]` | #17826, #17827, #17828, #18039, #18043, #18102, #18827 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17939 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=1.4, Si<=0.8) [RHS<=3]` | #17834, #17923, #17938, #18026, #18032, #18040, #18089, #18090, #18097, #18183, #18187, #18430, #18431, #18437 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #19020 `Ca <- (Al<=0.2, ID<=11, K<=1.5, Si<=0.5) [RHS<=3]` | #17835, #18002, #19021 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17836, #17837, #17848, #18892 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18875 `Ca <- (ID<=12, K<=0.4, Na<=1.5, Si<=0.3) [RHS<=3]` | #17838, #17839, #17840 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19004 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17841 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17842 `Ca <- (Al<=0.9, ID<=11, K<=0.2, Na<=0.7, Si<=1.5) [RHS<=3]` | #17843, #17844, #17860, #19067 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18884 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #17845, #18160, #18280, #18281, #18282, #18635, #19068 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18879 `Ca <- (ID<=10, K<=0.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17849, #17850, #17851, #17853 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18871 `Ca <- (ID<=12, K<=1.5, Na<=1, Si<=0.1) [RHS<=3]` | #17852, #17854, #17855, #17856, #18881 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19030 `Ca <- (Al<=1, ID<=11, K<=1.5, Si<=0) [RHS<=3]` | #17857, #17859, #19031 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18420 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #17861, #18219 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17862 `Ca <- (Al<=0.2, K<=1.5, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #17889, #18654 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17864 `Ca <- (Al<=0.2, K<=1.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #18660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18362 `Ca <- (Al<=0.1, K<=0.1, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17866, #17896, #17898, #18232, #18235 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #17867, #17868, #17875, #18233, #18363 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18359 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18361, #18608 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17872, #17902, #17904, #17905, #17906, #18237, #18603, #18616 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #17874, #17879, #17888, #17911, #18605, #18611, #18617, #18618 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18175 `Ca <- (K<=0, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=3]` | #17884, #18129, #18733, #19126 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17885, #18655 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17886, #17887 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18223 `Ca <- (Al<=0.5, Na<=1.5, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #17910, #18230, #18609, #18610, #18615 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18619 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #17903, #18236 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18015, #18056, #18986, #19075, #19084, #19133 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17913 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #18138, #18180, #18255, #19074 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17914 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #18971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17916 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0) [RHS<=3]` | #18265 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17956 `Ca <- (Ba<=1, K<=0.8, Mg<=1.5, Na<=1.1, Si<=1.2) [RHS<=3]` | #17919, #18083, #18087, #18091, #18092, #18093, #18429, #18541 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18751 `Ca <- (K<=0.2, Mg<=1.5, Na<=1, Type<=2) [RHS<=3]` | #17920, #17921, #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18105, #18106, #18131, #18133, #18152, #18169, #18767, #18769, #18788, #18809, #18841, #18842, #18962, #19119, #19127 | condizione ridondante × 20; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #17947 `Ca <- (Ba<=0, K<=0.9, Mg<=1.5, Na<=1, Si<=1.4) [RHS<=3]` | #17924, #17945, #17946 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #17927, #17941, #18118, #18182, #18459, #18553, #18684, #18689, #18815, #18829, #18910, #18917, #19037, #19132 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18524 `Ca <- (Al<=1.5, Ba<=1, Mg<=0, Na<=1.2, Si<=1.3) [RHS<=3]` | #17928, #18526, #18528, #18530, #18536, #18542, #18548, #18918 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18805 `Ca <- (K<=0.6, Mg<=1.5, Na<=1.1, Si<=1) [RHS<=3]` | #17930, #18048, #18085, #18551, #18552, #18554, #18804 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #17934, #18100, #18442 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17932, #17942, #17943, #18547, #18560 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18197 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=1.3, Type<=2) [RHS<=3]` | #17935, #17936, #18903 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18810 `Ca <- (K<=0.6, Mg<=1.5, Na<=0.7, Si<=1.3) [RHS<=3]` | #17937, #18021, #18053, #18054, #18055, #18063, #18094, #18153, #18840 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #17944, #18047, #18128 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #17948, #18060, #18434 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18830 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17950, #18177, #18248, #18404, #18440, #18463, #18519, #19035 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18407 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #17953, #18111, #18731, #18817, #18843 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954, #18069, #18414, #18564 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18419, #18597 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18854 `Ca <- (ID<=14, K<=0.1, Na<=0.1) [RHS<=3]` | #17961, #17962, #18852, #18885 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19105 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #17964, #18467 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17966 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=3]` | #17985, #19002, #19005 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977, #18583, #18697, #18698, #18714, #18869 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18471 `Ca <- (ID<=7, Mg<=1.5, Na<=0.3, Si<=1.3) [RHS<=3]` | #17969, #17971, #17973, #18305, #18468, #18470, #18584 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18638 `Ca <- (Al<=0.9, ID<=12, K<=0.2, Na<=0.2) [RHS<=3]` | #17972, #17976, #18874 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #17978, #19008 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17980 `Ca <- (Al<=0.9, ID<=15, Mg<=0.3, Na<=1.1) [RHS<=3]` | #17981, #17984, #17988, #17989, #18506, #18507, #18508, #18509, #18510, #18511, #18713, #18717, #18860, #18862, #18864, #18865 | sbilanciata × 10; condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17982 `Ca <- (Al<=1.4, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=3]` | #18288, #18289, #18710 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17991 `Ca <- (Al<=1.4, ID<=15, Mg<=1.5, Na<=0) [RHS<=3]` | #18474, #18602 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #19006 `Ca <- (Al<=0.3, ID<=11, K<=1.5, Si<=0.3) [RHS<=3]` | #17997, #18376, #18390 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19026 `Ca <- (Al<=0.5, ID<=9, K<=1.5, Si<=0.3) [RHS<=3]` | #18005, #18368, #19024, #19028 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #18006, #18388 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18477 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #18007, #18374, #18478, #18643, #18645, #18888, #19025, #19029 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18418 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #18008, #18482, #18483, #18593, #18872, #18886 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18011 `Ca <- (Al<=0.2, K<=0.8, Mg<=1, Na<=1.4, Si<=1.5) [RHS<=3]` | #18033, #18088, #18964 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18322 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Na<=1.5) [RHS<=3]` | #18013, #18014, #18024, #18206, #18771, #18774, #18799, #18958, #18963, #18968 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #18018 `Ca <- (Al<=0.6, K<=0.6, Mg<=1.5, Na<=1.1, Si<=1) [RHS<=3]` | #18019, #18041, #18045, #18071, #18101 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18027 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=1.2, Si<=1) [RHS<=3]` | #18022, #18035, #18626, #18694 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18023, #18190, #18196, #18200, #18207, #18768, #18905, #19046, #19064 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18680 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #18034, #18042, #18545, #18914 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18036, #18037, #18066, #18072, #18123, #18132, #18789, #18821 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18822 `Ca <- (K<=0, Mg<=1.5, Na<=1.4, Si<=1.5) [RHS<=3]` | #18038, #18323 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18130 `Ca <- (K<=0.9, Mg<=0.4, Na<=0.7, Si<=1.5, Type<=4) [RHS<=3]` | #18052, #18195, #18217, #18798, #18901 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19131 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Si<=0.6, Type<=3) [RHS<=3]` | #18059, #18074, #18690, #19118, #19128, #19129, #19130 | sbilanciata × 7 |
| RHS=Ca, soglia 3 | #18563 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #18067, #18925 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18068, #18529, #18532, #18533, #18544, #18801, #19066 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18565 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.8) [RHS<=3]` | #18070, #18099, #18439, #18915 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18075 `Ca <- (Al<=0.2, K<=1.1, Mg<=1.5, Na<=0.9, Si<=0.9) [RHS<=3]` | #18620 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18525 `Ca <- (Al<=0.8, Ba<=1, Mg<=0, Na<=1.4, Si<=1.4) [RHS<=3]` | #18076, #18531, #18539, #18540 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18787 `Ca <- (Al<=0.5, K<=0.6, Mg<=1.5, Na<=1.3, Type<=0) [RHS<=3]` | #18077, #18184, #18188 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18939 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.3, Type<=1) [RHS<=3]` | #18078, #18938, #18977, #19116, #19123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18079, #18120, #18121, #18122, #18348, #18558, #18673, #18845, #18935, #18992, #19087, #19088 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19000 `Ca <- (Mg<=1.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=3]` | #18080, #18931, #18988 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18952 `Ca <- (Al<=0.9, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=3]` | #18081, #18752, #18951, #18995 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18543 `Ca <- (Al<=0.8, Ba<=0, Mg<=1.5, Na<=1.5, Si<=1.1) [RHS<=3]` | #18084, #18086, #18096, #18098, #18527 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18912 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.7, Na<=1.4, Si<=1.5, Type<=3) [RHS<=3]` | #18095, #18894, #18899, #18911 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18178 `Ca <- (K<=1.1, Mg<=1.5, Si<=0.1, Type<=2) [RHS<=3]` | #18139, #18146, #18179, #18253, #18833, #18836 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18154 `Ca <- (ID<=15, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18876 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=3]` | #18156, #18158, #18165 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #18157, #18159, #18283, #18285, #18369, #19003, #19027 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18161 `Ca <- (ID<=15, K<=1.5, Na<=0.2, Si<=0.5, Type<=1) [RHS<=3]` | #18163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18162 `Ca <- (ID<=12, K<=1.5, Na<=0.4, Si<=0.5, Type<=1) [RHS<=3]` | #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18743 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #18176, #18275, #18326, #18351, #18352, #18462, #18744, #19055, #19056, #19057, #19125 | sbilanciata × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18766 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18772 `Ca <- (Al<=0.3, K<=0.6, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=3]` | #18191, #18765, #18800, #18965 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18211, #18212, #18784, #18794, #18795, #18796 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18791 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.5, Na<=1.3, Type<=1) [RHS<=3]` | #18198, #18201, #18792, #18904 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18199, #18204, #18331, #18354, #18906, #18967, #19045, #19048, #19051, #19062 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18319 `Ca <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.9) [RHS<=3]` | #18202, #18534, #19049 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18318 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.6, Na<=0.9) [RHS<=3]` | #18203, #18320, #18535, #18537, #18685, #18908, #18936, #18946, #18947, #18949, #18966, #19047, #19050, #19094 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18315 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #18205, #18214, #18317, #18347, #19043, #19063 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18932 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #18208, #18956 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.7, Type<=2) [RHS<=3]` | #18215, #18324, #18651, #18652, #18797, #18959, #18960, #19044, #19065 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18594 `Ca <- (K<=1.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18220, #18267 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #19073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #18658 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18226 `Ca <- (Al<=0.2, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #19076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18807 `Ca <- (K<=1.3, Mg<=0.2, Na<=1.5, Si<=0.1) [RHS<=3]` | #18240, #18254, #18256 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18247 `Ca <- (Al<=0.7, K<=0.8, Mg<=1.5, Si<=0.3) [RHS<=3]` | #18517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18249 `Ca <- (Al<=1, K<=0.4, Mg<=1.5, Si<=0) [RHS<=3]` | #18978, #18982, #18998 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18252 `Ca <- (Al<=0.9, K<=1.1, Mg<=1.5, Si<=0) [RHS<=3]` | #18835, #18985 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #18578 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18262 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #18479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #18266, #18599, #18648 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18268, #18653 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18273 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18332, #18741 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18274, #18335, #18350, #18779, #19041, #19058 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18277 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=3]` | #18278, #18340 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18747 `Ca <- (K<=0, Mg<=1.5, Na<=0.6, Type<=4) [RHS<=3]` | #18279, #18343 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18311 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.1, Type<=1) [RHS<=3]` | #18284, #18728 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18499 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18287, #18699 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18646 `Ca <- (Al<=0.9, ID<=4, K<=0.2, Na<=0.8) [RHS<=3]` | #18297, #18306, #18929 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19096 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=3]` | #18312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18313 `Ca <- (Ba<=0, ID<=15, Na<=0.8, Si<=0.2, Type<=1) [RHS<=3]` | #18370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18321 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18746 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=3]` | #18333, #18341, #18342, #18345, #18745, #18748, #18781, #18782, #18783, #19059, #19060, #19061 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18357 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18365 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19017 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Si<=0.6) [RHS<=3]` | #18380, #18644 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #18394 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18395 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #18878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #18400, #19013 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18413, #18561, #18562 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19038 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #18409, #18678, #18693 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18421 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #18422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18475 `Ca <- (ID<=13, Mg<=0.7, Na<=0.3, Si<=1.5) [RHS<=3]` | #18472, #19103 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18476 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #18481, #18582, #18636, #18695, #18726, #18855, #18887, #18891, #19012 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #19023 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18628 `Ca <- (Al<=0.9, ID<=15, K<=0, Na<=0.7) [RHS<=3]` | #18497, #18641, #18642, #18647 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18498 `Ca <- (ID<=6, K<=1.5, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #18500, #19071 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18513 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #18520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19078 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #18516, #19093 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18523 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=3]` | #18677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19077 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1, Si<=0.5) [RHS<=3]` | #18538, #18916 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18575 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #18580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18588 `Ca <- (Al<=0.9, Ba<=0, ID<=14, Mg<=1.5, Na<=1.1) [RHS<=3]` | #18585, #18590, #18591, #18592, #18650, #18764 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18587 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.5, Na<=1.1) [RHS<=3]` | #18586, #18649 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18589 `Ca <- (Al<=1, Ba<=0, ID<=15, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18595 `Ca <- (K<=1.5, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #18613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18686 `Ca <- (Al<=0.5, Ba<=0, Mg<=1.5, Si<=1, Type<=2) [RHS<=3]` | #18622 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18631 `Ca <- (Al<=0.1, ID<=15, K<=0, Na<=1.5) [RHS<=3]` | #19010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18640 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.4) [RHS<=3]` | #18882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18656 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #18657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18659 `Ca <- (Al<=0, Ba<=0, Na<=1, Si<=0.5, Type<=1) [RHS<=3]` | #19136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18679 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #18909, #19117 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18681 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Si<=0.8, Type<=3) [RHS<=3]` | #18902, #18913 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #18785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18973 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #18808 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18870 `Ca <- (ID<=15, K<=0, Na<=1.1, Si<=1) [RHS<=3]` | #18883, #19018 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18954 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.3, Type<=0) [RHS<=3]` | #18955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18979 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #19115 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19072 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=3]` | #19083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #19914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19139 `Ca <- (Al<=0, ID<=4, Na<=1.5) [RHS<=2]` | #19149, #19153, #19420, #19442, #19443, #19622, #19731, #19744, #20440, #20490, #20882, #20883, #20887, #21005, #21048, #21399, #21459, #21460, #21466, #21468, #21469 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19140 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #19152, #19418, #19718, #19737, #20439, #20442, #20877, #20884, #20896, #21047, #21395, #21403, #21464, #21472, #21473 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21055 `Ca <- (Al<=0.1, ID<=3, Si<=1.4) [RHS<=2]` | #19143, #20500, #20891, #21412 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20931 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #19144, #19746, #20168, #21268, #21398 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21401 `Ca <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=2]` | #19145, #19415 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19146, #19150, #19164, #19166, #19717, #19727, #19730, #19732, #19734, #19735, #21021, #21374, #21386, #21388, #21461, #21521 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19147, #19161, #19200, #19653, #19705, #19709, #19710, #20450, #20606, #20932, #20957, #21420, #21522, #21561 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19148, #19399, #19400, #19413, #19429, #19440, #19720, #20941 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19151, #19154, #19403, #19711, #21379 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19155 `Ca <- (Al<=0.1, ID<=8, K<=0.1, Si<=1.5, Type<=0) [RHS<=2]` | #19721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19156, #19416, #19437, #19636, #21039, #21385 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19619 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #19157, #19209, #19659, #19660, #20989 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158, #19920, #19967, #21311 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19159 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=0.3, Si<=1.2) [RHS<=2]` | #19426, #20952, #21160 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181, #21283 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19162 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #19235, #20792, #20793 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19163, #20936, #21419 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #19165, #19167, #19168, #19311, #19312, #19313, #19315, #19664, #19668, #19670, #19678, #19681, #19689, #19691, #20995, #21002, #21288, #21299 | condizione ridondante × 18 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #19314, #19402, #19404, #19422, #19433, #19446, #19680, #19690, #21003, #21013, #21020, #21162, #21470 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #19170 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19296, #19298, #19302, #19316, #19319, #19320, #19683, #19685, #19686 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #21471 `Ca <- (Al<=0.4, ID<=14, K<=0.1, Na<=0.8, Type<=1) [RHS<=2]` | #19171, #21465 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #19174, #20434, #20815 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19644 `Ca <- (Al<=0.8, ID<=6, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19175, #19646, #19663, #20630, #20816, #21040 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19642 `Ca <- (Al<=0.5, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=2]` | #19176 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19177 `Ca <- (Al<=0.8, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #20471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19178, #19428, #19712, #19715, #20472, #21370, #21406 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19295, #21016, #21164 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21405 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.7) [RHS<=2]` | #19180, #19419, #19430, #19725 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20523 `Ca <- (Al<=0.8, K<=1.2, Mg<=0, Na<=0.2) [RHS<=2]` | #19182, #19183, #20528, #21430 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #19184, #20671 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #20524, #20560 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #19186, #20343, #20564, #20762, #20925, #21100, #21131, #21332, #21336 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19187 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=1.3) [RHS<=2]` | #20345, #20507, #21134, #21316, #21321, #21325 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20616 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #19188, #19591, #19910, #19993, #20342, #20415, #20508, #20561, #20620, #20928, #21322, #21490, #21493, #21499 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19189 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #20330, #21348, #21444 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19190 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #20518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19191, #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19192 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.3, Na<=0) [RHS<=2]` | #19263, #19493, #19514, #19544, #19545, #19790, #19846, #19879, #20294, #20569, #20590, #20751, #20764 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19193, #19465, #19492, #19515, #19996, #20341, #20351, #20352, #20407, #20513, #20571, #20582, #20927, #21098, #21133, #21144, #21327, #21328, #21457 | condizione ridondante × 19 |
| RHS=Ca, soglia 2 | #21051 `Ca <- (Al<=0.4, ID<=15, Si<=0) [RHS<=2]` | #19194, #19229, #19230, #19334, #19745, #20181, #20183, #20600, #20603, #20901, #20902, #21053, #21175, #21176, #21177, #21331, #21383 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #21376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19336 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #19196, #19726, #19728, #20417, #21173, #21329 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19197 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=1.1) [RHS<=2]` | #19261, #20794, #21083 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20819 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.3, Na<=1.3) [RHS<=2]` | #19201, #20789, #21291, #21423 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19202 `Ca <- (Al<=0.8, Ba<=0, ID<=7, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19203 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19714 `Ca <- (Al<=0.8, ID<=9, K<=1.5, Mg<=1.5, Si<=0.1) [RHS<=2]` | #19204, #21519 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19205 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Si<=0.4) [RHS<=2]` | #19738, #21174 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19206, #19704 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21085 `Ca <- (Ba<=1, ID<=12, K<=1.5, Mg<=1.5, Na<=0.2) [RHS<=2]` | #19207, #19215, #20913, #20985, #21017, #21179 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21155 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #19208, #19649, #20642, #20838, #20888 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19214 `Ca <- (ID<=15, K<=0.6, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #19210, #20992, #21009, #21010, #21075, #21084 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19211, #19284, #19614, #19617, #19623, #19655, #19740, #19741, #19742, #20422, #20448, #20501, #20547, #20633, #20634, #20814, #20879, #20912, #20933, #20993, #21056, #21073, #21391, #21413, #21418, #21422, #21558, #21560, #21562 | condizione ridondante × 28; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20640 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #19212, #19638, #20639, #20650, #20652, #21006, #21028, #21078, #21167 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19213, #19723, #20176, #20179, #21303, #21410 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #19216, #19217, #19290, #20455, #20784, #20994, #21007, #21074, #21081, #21087, #21462 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19218 `Ca <- (ID<=15, K<=0.5, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #19219, #19226, #19227, #19305, #21024, #21041, #21043, #21044, #21045, #21089, #21090, #21302 | sbilanciata × 10; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19634 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19220, #21015, #21023, #21163, #21170 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20646 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #19221, #20632 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #19222, #19639, #19640, #19671, #20428, #20435, #20644, #20648, #20649, #21027, #21029, #21030, #21032, #21034, #21168 | condizione ridondante × 10; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19223 `Ca <- (ID<=10, K<=0, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=2]` | #19423, #19692, #21004, #21035, #21094, #21308 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19410 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #19224, #19412, #19424 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21411 `Ca <- (Al<=0.2, ID<=15, K<=0, Si<=0.7) [RHS<=2]` | #19225, #19724, #21036 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #19228, #21012, #21014, #21025, #21026, #21033, #21093 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20604 `Ca <- (Al<=1, Fe<=0, ID<=11, K<=1.3, Si<=0) [RHS<=2]` | #19231, #20598, #20599, #20601, #20605 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19232, #19255, #19258, #19259, #19260, #19603, #19604, #19605, #19613, #20454, #20456, #20457, #21306 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19233 `Ca <- (Al<=0.8, Ba<=0, ID<=9, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=2]` | #21394 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19708 `Ca <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.4, Si<=0.2) [RHS<=2]` | #19234, #19674, #20451, #20468 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20444 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19236, #19602 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20785 `Ca <- (Al<=0.7, Ba<=0, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #19237, #19239, #19241, #19242, #19243, #19244, #19245, #19246, #19247 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #21059 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #19238, #19453, #19675, #20121, #20123, #20188, #20449, #20783, #20916, #20987, #20990, #21072, #21284 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #20798 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19240, #19256, #19739 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19248, #19250, #19252, #19253, #19254, #19608, #20453 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20804 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #19249, #20806, #20808, #20809, #20810, #21091 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20459 `Ca <- (Ba<=0, ID<=14, Mg<=0.7, Na<=0.4, Si<=1.4) [RHS<=2]` | #19251, #20800 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20465 `Ca <- (Ba<=0, ID<=12, Mg<=0.8, Na<=1.4, Si<=1.4) [RHS<=2]` | #19257, #19606, #19607, #19610, #19612, #20390, #20458, #20460, #20463, #21295 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20655 `Ca <- (ID<=13, K<=0.3, Si<=0) [RHS<=2]` | #19265, #19270, #19572, #19918, #20367, #20368, #20398, #20399, #20403, #20545, #20546, #20841, #20903, #20914, #20930, #20938, #21158, #21159, #21270, #21506 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19266 `Ca <- (Ba<=0, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #19268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20394 `Ca <- (Fe<=0, ID<=9, K<=1.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19269, #20111, #20443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19564 `Ca <- (Al<=1.3, K<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=2]` | #19271 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19566 `Ca <- (Al<=1.3, K<=0, Na<=0.4, Si<=0.3, Type<=2) [RHS<=2]` | #19272 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19568 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #19273, #19274 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20835 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #19275, #19589, #19658 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21509 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #19277, #20544 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19279, #19425, #19473, #20335, #20473, #20787, #20839, #20889, #20929, #20958, #21042, #21071, #21086 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #21154 `Ca <- (ID<=1, K<=1.3, Na<=0.2) [RHS<=2]` | #19281 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19282 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #19581, #20383, #20385, #20821, #20829, #20830, #20905 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21265 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=1.5) [RHS<=2]` | #19285, #19444, #19651, #19673, #19706, #20177, #20637, #20645, #21559, #21563 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21001 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=2]` | #19286, #19666, #19667, #20170, #20180, #20436, #20437, #20438, #20781, #21000, #21008, #21079, #21080, #21082, #21286, #21287 | condizione ridondante × 9; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19703 `Ca <- (Al<=1.3, ID<=15, K<=0.5, Mg<=0.8, Na<=1.4, Si<=1.5) [RHS<=2]` | #19287, #19288, #19289, #19291, #19292, #19293, #19294, #19307, #19308, #19309, #19310, #19676, #19677, #19679, #19682, #19693, #19696, #19697, #19698, #19699, #19700, #19701, #19702, #21285, #21292, #21293, #21294, #21296, #21300 | sbilanciata × 29 |
| RHS=Ca, soglia 2 | #21297 `Ca <- (Ba<=1, ID<=13, K<=0.5, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #19297, #19299, #19684, #19687 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19688 `Ca <- (Al<=0.8, ID<=10, K<=0.4, Mg<=1.3, Na<=1.5, Si<=1.5) [RHS<=2]` | #19300, #19301, #19303, #19318, #21298 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20421 `Ca <- (ID<=9, K<=0.8, Mg<=1, Na<=1.4, Si<=1.3) [RHS<=2]` | #19304, #20418, #20420, #20426, #20427, #20429, #20430, #20431, #20433 | sbilanciata × 7; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19695 `Ca <- (Al<=1.3, ID<=15, K<=1.1, Mg<=1.5, Na<=0.8, Si<=0.4) [RHS<=2]` | #19306, #19694, #20628, #20629 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19317, #19665, #20780, #20951, #20997, #20998, #20999, #21165 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19321 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #19338, #19342, #19934, #20365, #20387, #20619, #20731, #20767, #20825, #20967 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19323 `Ca <- (Al<=0, K<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19324, #19356, #19578, #19756, #19936, #21117, #21312, #21365, #21496 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19329 `Ca <- (Al<=0.1, K<=0.1, Na<=0, Type<=2) [RHS<=2]` | #19574 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19331 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #19333, #19707, #19736, #19765, #20004, #20635, #20853, #20996, #21077, #21330 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19337 `Ca <- (ID<=10, K<=1.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19359, #19729, #19829, #20388, #21557 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20854 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19823 `Ca <- (Al<=1.1, K<=0.2, Mg<=1.4, Na<=1.2, Si<=0.2) [RHS<=2]` | #19340, #19382, #19384, #20009, #20077, #20089, #20200, #20224, #20674, #20689, #20705, #20857, #21189, #21217, #21218 | condizione ridondante × 11; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20361 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #19341, #19468, #19579, #19884, #19939, #19994, #20128, #20972, #21147 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19343 `Ca <- (Al<=0.7, Ba<=1, K<=1, Mg<=1.5, Si<=0) [RHS<=2]` | #19767, #19877, #19883, #19931, #20865 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19377, #19772, #19788, #20225, #20232, #20233, #20234, #20235, #20290, #20860, #20982, #21192, #21529, #21536 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #20380 `Ca <- (Al<=0, K<=0.3, Mg<=1.4, Si<=1.1) [RHS<=2]` | #19345, #19346, #19349, #19350, #19354, #19796, #19834, #19835, #19836, #19858, #19862, #19906, #19924, #19991, #19992, #20389, #20715, #20716, #21538, #21555 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19352 `Ca <- (Al<=0.1, Ba<=0, K<=0.5, Mg<=0.9, Si<=1.3) [RHS<=2]` | #19347, #19351, #20100, #20708, #20723, #20724, #20866, #20873, #21243, #21244, #21257 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19348 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20360 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #19353, #19485, #19774, #19789, #20158, #20379, #20556, #20842, #20962, #21151, #21152, #21498 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #20766 `Ca <- (Al<=0, Ba<=0, Mg<=1.3, Si<=1) [RHS<=2]` | #19355, #19357, #20978, #21358, #21556 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20554 `Ca <- (Ba<=0, Mg<=0.5, Na<=1.5, Si<=0) [RHS<=2]` | #19358, #19933, #20748, #20968, #21392, #21426 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20553 `Ca <- (Ba<=0, Mg<=0, Na<=1.5, Si<=0.2) [RHS<=2]` | #19360, #20623, #20777 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19362, #19497, #19885, #20209 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19830 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #19363, #19364, #19373, #19393, #19813, #19832, #20026, #20052, #20067, #21184 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20326 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #19365, #19366, #19367, #19755, #20333, #20662, #21182, #21194, #21199 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20756 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.5, Na<=0.8, Si<=0.9) [RHS<=2]` | #19368, #19369, #19370, #19488, #19491, #19513, #19557, #20207, #20208, #20591, #20673, #20677, #20704, #20743, #21233 | sbilanciata × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #21183 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=0.9, Si<=0.8, Type<=3) [RHS<=2]` | #19371 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21240 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.4, Type<=1) [RHS<=2]` | #19372, #20210, #21210 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19374, #19375, #19379, #20059, #20196 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19519 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=1.4, Si<=1.4) [RHS<=2]` | #19378, #19537, #19538, #19556, #19559, #19561, #20084, #20109, #20587, #20588, #20592 | condizione ridondante × 6; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20551 `Ca <- (Ba<=0, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #19380, #19769, #19819, #19820, #19821, #19863, #20204, #20222, #20223, #20226, #20752 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20274 `Ca <- (Al<=1.1, K<=1, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=4) [RHS<=2]` | #19381, #19394, #20271, #20272, #20275 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19383, #19387, #19822, #20079, #20730, #20733, #20734, #20745, #20966, #21187 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20371 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19385, #19770, #19801, #19803, #20219, #20236, #20776, #21190, #21215 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19386, #19771, #19780, #19782, #20012, #20025, #20212, #20377, #20729, #21191, #21221, #21528 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20687 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19388, #20091, #20750 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19531 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.3) [RHS<=2]` | #19389, #19498, #20020, #20021, #20033, #20034, #20092, #20105, #21346, #21347 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20159 `Ca <- (K<=0.8, Mg<=0.6, Na<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #19390, #20122, #20125, #20138, #20140, #20143, #20147, #20148, #20151, #20162, #20187, #20189, #20191, #20243, #20244, #20254, #20263, #20264, #20265, #20309, #20310, #20311, #20314, #20318, #20574, #20589, #20594 | condizione ridondante × 18; sbilanciata × 9 |
| RHS=Ca, soglia 2 | #20075 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.7, Si<=1.4) [RHS<=2]` | #19391, #20090 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392, #20030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19527 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #19490, #19529, #19530, #19553, #19563, #19840, #19841, #19843, #19847, #19848, #19850, #20015, #20056, #20057, #20058, #20206, #20295, #20296, #20298, #20312, #20720, #20721, #20749, #21246 | sbilanciata × 14; condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19472 `Ca <- (Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.4, Type<=0) [RHS<=2]` | #19396, #20597, #21255, #21256 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19397, #19407, #20529, #20960 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21408 `Ca <- (Al<=0.8, ID<=15, K<=0, Si<=0.3) [RHS<=2]` | #19401, #19448, #20942 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21267 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19408, #20532, #21517, #21518 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20893 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #19409, #19411, #21262 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #19414, #21280 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20890 `Ca <- (Al<=0.4, ID<=14, K<=0.1, Na<=0.1) [RHS<=2]` | #19417, #20886 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19427 `Ca <- (Al<=1.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=2]` | #20174, #20542, #20949 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21400 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=2]` | #19431, #20164, #20425, #21380 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #19435, #20483, #20940, #21507 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19438, #19447, #20175, #20897, #21424 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21407 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #19439, #21018 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21390 `Ca <- (Al<=0.1, ID<=4, Mg<=1.5, Si<=1.5) [RHS<=2]` | #19441, #19650, #19716, #21402, #21416 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21264 `Ca <- (ID<=6, K<=0, Na<=1.4, Si<=1) [RHS<=2]` | #19445, #20178, #20899 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21058 `Ca <- (K<=1.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=2]` | #19449, #19486, #19941, #19979, #20120, #20160 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19963 `Ca <- (Al<=0.2, Mg<=0.8, Na<=0.4, Si<=1.5, Type<=0) [RHS<=2]` | #19450, #20157, #20307 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20325 `Ca <- (K<=1.3, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19460, #19470, #19484, #19942, #19943, #19944, #19976, #21355, #21357, #21427, #21546 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19921 `Ca <- (Al<=0.7, Mg<=1.3, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #19452, #20118, #20130 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20124 `Ca <- (K<=1.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19454, #20190, #20252, #20315, #21227, #21253 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #19455, #20184, #20581 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19456 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #19496, #19806 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19457, #19462, #19534, #20334, #20575, #20701, #20727, #20765, #20920, #21201, #21222, #21339, #21340, #21345, #21437 | condizione ridondante × 15 |
| RHS=Ca, soglia 2 | #19458 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.1, Type<=2) [RHS<=2]` | #19469, #19521, #19523, #20668, #20709, #20753, #21203 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19459 `Ca <- (Ba<=0, Mg<=0, Na<=1.3, Si<=1.4, Type<=1) [RHS<=2]` | #19499, #19522, #19524, #20019, #20022, #20045, #20103, #20104, #20583, #21204 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #19461, #19476, #19477, #19479, #20338, #20348, #20918, #21251, #21252, #21254 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #19463 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.7, Type<=5) [RHS<=2]` | #19510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19467, #19495, #19516, #19533, #19551, #19837, #19881, #19900, #20055, #20080, #20579, #20755, #21237, #21238 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #21425 `Ca <- (Ba<=1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #20322, #21354 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19474 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #20153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #19475, #19478, #19960, #19980, #20146, #20150, #20327, #20917, #21136, #21313 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20563 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.2, Si<=1.4) [RHS<=2]` | #19480, #19554, #19890, #20259, #20726, #21236 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20336 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=0.7, Type<=1) [RHS<=2]` | #19481, #20337, #20593, #20922, #21118, #21342 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19487, #19542, #19547, #19815, #20197, #20199, #20273, #20737, #20739 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #19483, #20339, #21070, #21123, #21137, #21326 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494, #19872, #20046, #20276 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19500 `Ca <- (Ba<=0, K<=0.2, Mg<=0, Na<=1.3, Si<=1.4) [RHS<=2]` | #19506, #20023 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19501 `Ca <- (Ba<=1, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=2]` | #19792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21477 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887, #19983, #21500 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19503 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #20267, #21230 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20362 `Ca <- (Al<=0.5, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #19504, #19590, #19807, #19876, #19929, #20227, #20557, #20831, #20846, #20971, #20980, #21149, #21361, #21488, #21489, #21552 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #19505, #19895, #20408, #21434, #21435 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19532 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #19507, #19525, #19526, #19543, #19548, #20044, #20060, #20078, #20085, #20086, #20087, #20664, #20706, #20707, #20711, #20713, #20725, #20738, #20741, #20742, #20744, #20757, #21180, #21223, #21231, #21234, #21235 | sbilanciata × 16; condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19508 `Ca <- (Ba<=0, K<=0.5, Mg<=1.5, Na<=1, Si<=0.4) [RHS<=2]` | #20047 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19793 `Ca <- (Al<=1.3, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19511, #19797, #19875, #20299, #20580, #20691 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20921 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #19517, #21337, #21341, #21436, #21451 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #19546, #20035, #20081, #20095, #20106, #20107, #20585, #20596 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20558 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #19520, #20559, #20703 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19849 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=2]` | #19528, #19894, #20297, #20722 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20522 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19535, #19811, #20510, #20512, #20685, #20754, #21102, #21104, #21105, #21106, #21119 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #19536, #20344, #21132, #21449 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #20736, #20740 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20567 `Ca <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0) [RHS<=2]` | #19550, #20622, #20732, #20746, #20747, #20774, #20970 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20562 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #19552, #20576 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19555 `Ca <- (Ba<=1, K<=1.3, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #19791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19558 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=0.4, Si<=1.5) [RHS<=2]` | #20700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21318 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.1, Type<=4) [RHS<=2]` | #19560, #19880, #19905, #19978, #19981, #19982, #20340, #20413, #20514, #20519, #21448 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19562, #20410, #20919, #20923, #21112, #21114, #21450 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20824 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #19569, #19781, #19824, #19828, #19856, #19859, #19865, #19866, #19867, #20302, #21530, #21540 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #20847 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #19570, #19575, #20909, #20910 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20381 `Ca <- (Al<=0, K<=0.3, Mg<=1.5, Si<=0.7) [RHS<=2]` | #19577, #19586, #19594, #19595, #19870, #20320, #20386, #20479, #21111, #21324, #21478, #21497, #21537 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #19580 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #19583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20375 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.5, Si<=0) [RHS<=2]` | #19584, #19817, #19878, #19928, #19940, #20289, #20861, #20969, #20973 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19588 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #19593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19592 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=1, Type<=2) [RHS<=2]` | #19597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20382 `Ca <- (Al<=0, K<=0, Mg<=1.5, Si<=1.5) [RHS<=2]` | #19596, #19907, #20478, #20826, #20833 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20477 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #19599, #19600, #19601, #20848, #20849, #21129 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20461 `Ca <- (Ba<=0, ID<=10, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19609 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #19611, #20811, #21301 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19616 `Ca <- (ID<=15, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19661, #20369, #20474, #20991 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19618 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=1) [RHS<=2]` | #20419, #20631, #20782 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #19662, #20126, #20988, #21310 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20452, #20790 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #20651, #21088 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #21011, #21161 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21463 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #21031, #21169 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19645 `Ca <- (Al<=0.8, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20445 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #21022, #21038, #21172 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20820, #20894, #20898, #21377, #21414 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19747 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #19654 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20934 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #19656, #21415 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20823 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #19657, #19761 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21421 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #19669, #19672, #21289, #21520 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21389 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #19713 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21404 `Ca <- (Al<=0.1, ID<=6, K<=0.1, Si<=0.8) [RHS<=2]` | #19719, #19722 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21397 `Ca <- (Al<=0.1, ID<=4, K<=1.5, Si<=0.5) [RHS<=2]` | #19743, #20494 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20659 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.4, Si<=1.5) [RHS<=2]` | #19752, #19999, #20666, #20676, #21097 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #19753, #20069, #20346, #20660, #20681, #21455 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #19758, #20001, #21214 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19757, #20695 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19759 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #20260, #20702 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19760 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.3, Si<=1.1) [RHS<=2]` | #20003 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19763 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #20006 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #19766, #20850 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19768 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=1.3, Si<=0) [RHS<=2]` | #19775, #19930, #20288, #20875, #20984, #21258 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19773, #19882 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19783 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19873, #19874, #20010, #20066, #20201, #20202, #20283, #20291, #21193, #21205 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21526 `Ca <- (Al<=0.8, K<=0.2, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=2]` | #19778, #19861, #20011, #20205, #20300, #20301, #20859, #20868 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19779, #19784, #19860, #19864, #20024, #20203, #20211, #21206, #21533, #21535, #21549 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #21532 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Si<=0.3, Type<=2) [RHS<=2]` | #19785, #20014, #20061, #20213, #21550 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20370 `Ca <- (Al<=0.1, K<=0.2, Mg<=1, Si<=0.3) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20384, #21207, #21359 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20828 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0) [RHS<=2]` | #19787, #20627 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #19794, #19971, #20029, #20076, #21211, #21250 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690, #20735 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19808 `Ca <- (Al<=1.3, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #19798, #19809, #20218, #20656, #20658, #20692, #20758 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19799 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20063 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19800 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #20694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20657 `Ca <- (Al<=0.8, Ba<=2, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #19802, #19893, #20696, #20698 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #20230, #21220 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19888 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #19810, #19838, #19854, #19891, #20216, #20303, #21208 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19812 `Ca <- (Al<=1.3, K<=1, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=2]` | #20217, #20578, #21245 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19814 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=2]` | #19923, #20039, #20198, #20258 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #19818, #20016, #20017, #20305 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19827 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Na<=1.5, Si<=0.3) [RHS<=2]` | #20031, #20863, #20975, #21527 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #19831, #20038, #20042, #21229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20714 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19833, #19964, #20053, #20255 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19839 `Ca <- (Al<=0.4, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.5) [RHS<=2]` | #20718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #19842, #20037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20719 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19851 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.6, Si<=1.4) [RHS<=2]` | #19852, #19853, #19903, #19904, #19927, #19966, #20306, #20760, #21186 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19857 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #19892, #20220, #20228, #20229, #20231, #21188, #21216 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19868 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #20073, #20268 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20074 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871, #20378, #20769, #20965 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19889, #20098, #20350, #21344, #21453 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19898 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=2]` | #19896, #19897, #19901, #20093, #20270, #20304 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19908 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #21135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20613 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19909, #21485, #21494 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19912 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=1.5, Si<=0.1) [RHS<=2]` | #19968, #19969, #19970, #20321 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21479 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.6, Si<=0.2) [RHS<=2]` | #19913, #19937, #19995, #21369 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20131 `Ca <- (K<=0.2, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #19922, #19926, #20132, #20133, #20134, #20135, #20137, #20142, #20144, #20192, #20193, #20282 | sbilanciata × 9; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20549 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.6) [RHS<=2]` | #19932 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19935 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=1.2, Type<=4) [RHS<=2]` | #19955, #20054 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20155 `Ca <- (K<=0.4, Mg<=0.9, Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #19946, #19948, #20145, #20245, #20248, #20249, #20266, #20277, #20278 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19951, #19959, #20246, #20251, #21185 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19949 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.4, Si<=1.4, Type<=0) [RHS<=2]` | #19984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #19950, #19952, #21225, #21226, #21242 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #19953, #20156, #20161, #20240, #20241, #20242, #20247, #20253, #20280, #20281, #21063, #21109, #21110, #21124, #21128, #21130, #21228 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21062 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19956, #19957, #19961, #20250, #21108 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21317 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #19958, #20237, #20256, #20257, #20308, #21107 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19962 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #19972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19974 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19973, #19975 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21068 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #19977, #20152, #20154, #21122, #21138 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21146 `Ca <- (K<=1.3, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129, #20555, #21150, #21476 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19997 `Ca <- (Al<=0.9, Ba<=2, K<=1.3, Mg<=0, Na<=0.4, Si<=0.4) [RHS<=2]` | #20186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21475 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #19998, #20688 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20000 `Ca <- (Al<=0.5, Ba<=1, K<=1.3, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=2]` | #20002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20678 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.9, Si<=0.3) [RHS<=2]` | #20005 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20007 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.7) [RHS<=2]` | #20013, #20855 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20062 `Ca <- (Al<=0.3, Ba<=0, K<=0, Mg<=1.5, Na<=1.2, Si<=1.5) [RHS<=2]` | #20008, #20088 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20094 `Ca <- (Al<=0.7, Ba<=0, K<=1.5, Mg<=0.5, Na<=1.3, Si<=1.1) [RHS<=2]` | #20028, #20036, #20099, #20595, #21209, #21241 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #20509 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #20032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20050 `Ca <- (Al<=0.4, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=1) [RHS<=2]` | #20041, #20043, #20049, #20072, #20082, #20083 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21432 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=2]` | #20051, #20096, #20101, #20102, #21431 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20979 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.4, Type<=2) [RHS<=2]` | #20064, #20862, #20864, #20870, #20974 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21197 `Ca <- (Al<=1, Ba<=1, Mg<=0, Na<=0.9, Si<=0.9, Type<=4) [RHS<=2]` | #20068, #20070, #21195, #21196, #21198, #21200, #21249 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20071 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #20097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20763 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.3) [RHS<=2]` | #20108, #21202, #21343, #21439 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #20110, #20114, #20116, #20395, #20396, #20602, #20779, #21505 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20400 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #20112, #20393 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21366 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20323, #20324, #20621, #20625, #20626, #20851, #21356, #21428, #21523, #21539, #21545, #21547, #21551 | condizione ridondante × 11; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20141 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #20139, #20319, #21116, #21541 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20149 `Ca <- (K<=0.4, Mg<=0.7, Na<=1, Si<=1.5, Type<=0) [RHS<=2]` | #20279, #20316, #20317, #21120, #21127, #21140 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #20163, #20313, #21067, #21126, #21139 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20165 `Ca <- (ID<=12, K<=0.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #20169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20543 `Ca <- (Ba<=1, ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20166, #20172, #20530, #20533 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20167 `Ca <- (ID<=15, K<=0.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=2]` | #20537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20173 `Ca <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.3, Type<=1) [RHS<=2]` | #20416, #20609 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20194 `Ca <- (Al<=1.2, K<=1.2, Mg<=0, Na<=0.6, Si<=0.4, Type<=4) [RHS<=2]` | #21224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20215 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #21212, #21248 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20768 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #20221 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21115 `Ca <- (Al<=1.3, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #20238, #20728, #21433 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20661 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #20239, #20667, #20852, #20981, #21524 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21101 `Ca <- (Al<=1.1, K<=0.2, Mg<=0.3, Na<=0.6, Type<=1) [RHS<=2]` | #20261, #20262 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20269 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #21232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21534 `Ca <- (Al<=0.8, K<=1.3, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #20284, #20285, #20287, #20292, #20293, #20964 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20286 `Ca <- (Al<=1.3, K<=1.3, Mg<=1.5, Na<=1, Si<=0.2, Type<=1) [RHS<=2]` | #21219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21121 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #20328, #21099 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21443 `Ca <- (Al<=0.4, Ba<=1, K<=1, Mg<=0.3, Na<=0.9) [RHS<=2]` | #20329, #20331, #20686, #21213, #21350, #21438 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20332 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #20665, #20675, #21181 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21319 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #20347, #20505, #20670, #20672, #21456, #21486 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20359 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #20363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #21113, #21338, #21440, #21441 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20503 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #20411, #21334, #21335 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #21442, #21445, #21447 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #20423, #20424, #21263 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20641 `Ca <- (ID<=7, K<=1.1, Mg<=1.3, Na<=0.4) [RHS<=2]` | #20432, #21171 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #20447, #21381, #21514 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21095 `Ca <- (Ba<=0, ID<=15, K<=1.5, Mg<=0.4, Na<=0.3) [RHS<=2]` | #20462, #20469, #20475, #20791, #20812, #20817, #20818, #21096 | sbilanciata × 8 |
| RHS=Ca, soglia 2 | #20484 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #21508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20486, #21266, #21396 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #20496, #21282, #21512 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20497 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #21281, #21513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20498 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #21515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20506 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #21349, #21452, #21454 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20924, #20926, #21103, #21125 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20534 `Ca <- (Al<=0.4, ID<=13, Na<=0.5, Si<=0.1, Type<=0) [RHS<=2]` | #20535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21273 `Ca <- (ID<=13, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=2]` | #20539 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20584 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=1, Si<=1.5, Type<=1) [RHS<=2]` | #20586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21178 `Ca <- (Al<=0.8, Ba<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #20607, #20608, #21290, #21309 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #20615, #20761, #20771, #21481, #21495 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20638 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #20647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20773 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #20669, #21145, #21474 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679, #20684, #21480 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20680 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #20682, #20693, #20699, #20759 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20778 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #21504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20788 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20795, #21076 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20796 `Ca <- (Al<=0.3, Ba<=0, ID<=14, Mg<=0.8, Na<=0.5) [RHS<=2]` | #20799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20813 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20797, #21092 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20802 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #20807, #20944 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21019 `Ca <- (Al<=0.2, ID<=15, K<=1.5, Mg<=1.5, Na<=0.3) [RHS<=2]` | #20803, #21166 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20837 `Ca <- (Ba<=1, ID<=15, K<=0, Na<=0.1) [RHS<=2]` | #20878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20840 `Ca <- (K<=1.3, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #20907 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20856 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Si<=1.1, Type<=2) [RHS<=2]` | #20867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20858 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=2]` | #20869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20963 `Ca <- (Al<=0.1, Ba<=1, Mg<=1.3, Si<=1, Type<=1) [RHS<=2]` | #20871, #20872 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20983 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #20874 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21367 `Ca <- (Al<=0.5, Mg<=1.5, Si<=0, Type<=1) [RHS<=2]` | #20876, #21525, #21553, #21554 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20935 `Ca <- (ID<=2, K<=0, Si<=1.1, Type<=0) [RHS<=2]` | #21417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21057 `Ca <- (Al<=0.1, ID<=2, Si<=1.5) [RHS<=2]` | #20939 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20943 `Ca <- (Ba<=0, ID<=15, K<=0, Na<=1.4, Si<=0.8) [RHS<=2]` | #20947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20950 `Ca <- (Ba<=0, ID<=10, K<=0.1, Na<=0.7, Si<=1) [RHS<=2]` | #20945, #20946, #20953, #20955, #20956 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20976 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #20977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21239 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.3, Si<=1.4, Type<=1) [RHS<=2]` | #21333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21259 `Ca <- (ID<=15, K<=0, Na<=1.4, Si<=0.1) [RHS<=2]` | #21277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21274 `Ca <- (ID<=13, K<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #21261, #21409 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21307 `Ca <- (Ba<=0, ID<=15, K<=0.9, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #21304, #21305 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542, #21543 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21364, #21544, #21548 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21491 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.4, Si<=0) [RHS<=2]` | #21492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21567 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21866, #21877, #21878, #23321, #23323, #23821 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23633, #23760 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #21570, #22414, #23197, #23221, #23244, #23551, #23758 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21571 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #21879, #21881, #21894, #21900, #22059, #22401, #22431, #22443, #22458, #22545, #22573, #22783, #22824, #22833, #22905, #22919, #22924, #22943, #22945, #23107, #23205, #23256, #23338, #23341, #23343, #23393, #23396, #23561, #23779, #23780, #23783, #23817, #23822, #23830 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #21573 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #21839 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21574, #21587, #21629, #21840, #21841, #21853, #22130, #22131, #22255 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22096 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21577, #21596 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21578 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=1]` | #21937, #21954 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23721 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.2) [RHS<=1]` | #21579, #22065, #22308, #23048 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21580 `Ca <- (Al<=0.5, ID<=13, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #22066 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21614 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21581, #21849, #21850, #23049 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21582 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #21621, #21627, #21843, #22243, #23055 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22974 `Ca <- (ID<=10, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #21583, #21618, #21628, #21844, #22093, #22187, #22985, #22986, #23030 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21584 `Ca <- (Al<=0.5, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21708, #21845, #22068, #22242, #22955 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21585 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21803, #21848, #22151, #22223, #22994 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21588 `Ca <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #21842, #22132, #23594 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22278 `Ca <- (Al<=0.4, ID<=15, K<=1.3, Mg<=0.4, Si<=0.1) [RHS<=1]` | #21590, #21616, #21660, #21664, #21675, #21685, #21715, #21766, #22070, #22142, #22254, #22276, #22279, #22280, #22303, #22322 | sbilanciata × 8; condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21591 `Ca <- (Al<=0.8, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #21622, #22969, #22990, #22991, #23059, #23092 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #22097 `Ca <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=1]` | #21594, #21597, #21598, #21599, #21603, #21605, #21606, #21641, #21659, #21669, #21671, #21674, #21687, #21688, #21714, #21792, #21917, #21933, #21936, #21947, #21949, #22101, #22102, #22141, #22149, #22156, #22159, #22275, #22282, #22283, #22297, #22305, #23039, #23117, #23118, #23127, #23128, #23369, #23383, #23705, #23724 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #21595 `Ca <- (Al<=0.5, ID<=9, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=1]` | #21607, #22075, #22980, #23063 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21602 `Ca <- (Al<=0.2, ID<=9, Mg<=1.5, Na<=0.3, Si<=0.2) [RHS<=1]` | #23597 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21604 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21744, #21935, #22072, #22073, #22074, #22077, #22184, #22996, #23042, #23068, #23075 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21608 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #23043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23774 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #21610, #22868, #22993, #23793 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22104 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #21611, #21799, #22987, #23065, #23178, #23281, #23462 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22105 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #21612, #23045, #23095, #23444, #23488 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23077 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21613, #21749, #21752, #23599 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21615 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #22190 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23002 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.1, Si<=0.1) [RHS<=1]` | #21617, #21851, #21852, #23016, #23050, #23054 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21619, #21624, #21625, #21626, #21720, #21742, #21754, #21769, #21771, #22086, #23088, #23091 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #21620 `Ca <- (Al<=0.6, ID<=7, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #22241 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23060 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=1]` | #21623, #22194 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23701 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.2) [RHS<=1]` | #21630, #21907, #22261, #22290 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23706 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #21631, #21670, #21916, #22267 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21632, #21919, #21964, #22139, #22244, #22344, #23492 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23165 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #21633, #21924, #23361, #23569, #23699 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21634, #21962, #22345, #22371, #23512, #23674 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #23700 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #21635, #21637, #21905, #22140, #22266, #22343, #23491, #23586 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #23711 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #21639, #21946 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23184 `Ca <- (ID<=5, K<=0, Mg<=0.4, Na<=1.4) [RHS<=1]` | #21642, #21955, #23438 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21643 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #21863, #22103, #22332, #23186, #23442, #23457, #23799 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21644 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #21676, #21733, #22090, #22960, #23044, #23073, #23074, #23098, #23236, #23274, #23643, #23658, #23668 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #21647 `Ca <- (Ba<=0, ID<=7, Mg<=0, Si<=0.2) [RHS<=1]` | #21713, #21872, #23056, #23357, #23612, #23617, #23622, #23645, #23663, #23689 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #21684 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #21651, #21719, #21723, #21772, #21773, #21774, #21775, #21779 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23691 `Ca <- (Ba<=0, ID<=15, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #21652, #21683, #21740, #23371, #23376, #23493 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21653 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22273 `Ca <- (Al<=0.2, ID<=13, K<=1.3, Mg<=1.5, Si<=0.2) [RHS<=1]` | #21654, #22292, #22348, #23374 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21655 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=1.1) [RHS<=1]` | #22269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21657 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #21656, #21665, #22298 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22310 `Ca <- (Al<=0.5, ID<=15, K<=0.2, Mg<=1, Si<=0.2) [RHS<=1]` | #21658, #21764, #21768, #22122, #22126, #22152, #22213, #22246, #22248, #22274, #22309, #22329, #22365, #23649 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Ca, soglia 1 | #21661 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.5) [RHS<=1]` | #21662, #23367 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #21663, #22277 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21667 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=1]` | #22350, #23366, #23368, #23370, #23501 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21668 `Ca <- (Al<=0.2, Ba<=0, ID<=4, Mg<=1.5, Si<=0.4) [RHS<=1]` | #21716 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22299 `Ca <- (Al<=0.1, ID<=7, K<=1.3, Mg<=1.3, Si<=0.8) [RHS<=1]` | #21672, #21673, #22302 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23720 `Ca <- (Al<=0.7, ID<=2, K<=0.1, Si<=0.4) [RHS<=1]` | #21678, #22324, #22325, #22369, #22983, #23175, #23176, #23177, #23278, #23279, #23365, #23432, #23434 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23382 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #21679, #21689, #21794, #23089, #23273, #23286, #23356, #23463, #23688, #23693, #23694 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #21680 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21748, #21762, #21765, #23084 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21761, #21763, #21770 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21686 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1]` | #21712, #21718, #21746, #21747, #21760, #22160, #22175, #22206, #23375 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #21690 `Ca <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #21705, #21809, #23660, #23671 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23362 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #21691, #21958, #22774, #23572, #23702, #23729 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #21706, #21965, #21966, #21967, #21968, #22110, #22112, #22284, #22341, #22366, #22367, #22368, #23026, #23187, #23364, #23428, #23443, #23447, #23465, #23574, #23713, #23723, #23730, #23876, #23879, #23880, #23881 | condizione ridondante × 22; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21693 `Ca <- (ID<=4, K<=1.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #23097, #23429 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21694 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=1, Type<=0) [RHS<=1]` | #21828, #22236, #22995, #23431 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21695 `Ca <- (ID<=15, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #21814, #21815, #21822, #21830, #21835, #22174, #22225, #22957, #23162, #23163 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #21801, #23183, #23437 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23714 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #21697, #21908, #21961, #21963, #22117, #22138, #22249, #22265, #22287, #22321, #22979, #23035, #23168, #23426, #23439 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #21698, #21699, #23023, #23025 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21701 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #21827 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23181 `Ca <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #22107, #23489 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22108 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #21703, #22067, #22098, #23051, #23445, #23446, #23487 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21704 `Ca <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #21940, #22134, #22135, #22286, #23418, #23423, #23424, #23425, #23511, #23514, #23640, #23641 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22963 `Ca <- (Fe<=0, ID<=1, K<=1.3, Na<=1.4, Si<=0.4) [RHS<=1]` | #21707, #22932, #22961, #22962, #22966, #23148, #23149, #23798 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23057 `Ca <- (Ba<=1, ID<=13, Mg<=0.7, Na<=0.2, Si<=0.2) [RHS<=1]` | #21709, #22186, #23067 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #21717, #23686 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23066 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #21721, #21750, #22188, #23598 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21722, #21724, #21725, #21726, #21728, #21729, #21730, #21781, #23157, #23304, #23646, #23647, #23677 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #21727 `Ca <- (Al<=0.2, Ba<=0, ID<=13, Mg<=0.9, Na<=1.5, Si<=1.1) [RHS<=1]` | #23667 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21739 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #21731, #22063, #23595, #23615 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23170 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #21736, #21745, #23280, #23283, #23360, #23458, #23696 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23082 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=1]` | #21737, #21738, #21759, #21777, #23282, #23284, #23359 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23081 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #21743, #21756 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23078 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #21753, #21755, #23080 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23695 `Ca <- (Ba<=0, ID<=5, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #21776, #22064 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23085 `Ca <- (Ba<=0, ID<=7, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #21778 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23415 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21780, #22226, #22233, #23593, #23596, #23602, #23606 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22040 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #21785, #21969, #22385, #22594, #22596, #22600, #23313 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22024 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=1]` | #21786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23288 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #21787, #22052, #22257, #22383 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21855 `Ca <- (Al<=0, K<=0, Na<=0.3, Type<=0) [RHS<=1]` | #21788, #21868, #21896, #22035, #22046, #22054, #22056, #22933, #23108, #23831 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22378 `Ca <- (Al<=1.3, K<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21789, #22633 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23122 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #21790, #21904, #23093, #23123 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23384 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #21791, #21944, #23038, #23722 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21795 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #22100, #23173, #23577 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21796 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #23064 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21798 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21953, #23140, #23185 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #21800, #21915, #21920, #21922, #21959, #22128, #22143, #22205, #22235, #22970, #23011, #23024, #23036, #23435, #23441 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #22114 `Ca <- (ID<=4, K<=0.1, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #21802, #22210, #22293, #22312, #22972, #23014 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21804, #21836 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21825 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #21805, #21829, #22958, #23164 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21806 `Ca <- (ID<=6, K<=1.1, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23020 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #21807, #21808, #21816, #21821, #22165, #22199, #22216, #22219, #22221, #22977, #23007, #23019, #23152 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22318 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21810, #22209, #22214, #22220, #22360, #23873 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #21813 `Ca <- (ID<=15, K<=0.4, Mg<=1, Na<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #21811, #21812, #21818, #21823, #22361, #22362, #23650, #23673, #23874 | sbilanciata × 6; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23454 `Ca <- (K<=0.1, Mg<=1.4, Na<=0, Type<=0) [RHS<=1]` | #21817, #22759, #22762, #23588, #23603 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21819, #22178, #22191, #22196, #22222, #22976, #22992, #22997, #23004, #23027 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #23001 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #21824, #22125, #22978, #23003, #23012 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22763 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #21826, #22875 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21834 `Ca <- (ID<=11, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #21831, #22215, #22238, #23161 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21832 `Ca <- (ID<=15, K<=1.2, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23131 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #21846, #21847 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21858 `Ca <- (ID<=7, K<=1.3, Mg<=0, Si<=0.2) [RHS<=1]` | #21869, #22259, #22264, #22307, #23503 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21862 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #22319, #22988, #22989, #23621, #23624 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21864 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #22323, #22971 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23477 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #21870, #21875, #22392, #22394, #22396, #22397, #22430, #22502, #22513, #22561, #22572, #22588, #22604, #22782, #23316, #23348, #23413, #23480, #23838 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22041 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.2, Type<=1) [RHS<=1]` | #21873, #21971, #22380, #22381, #22389, #22398, #22425, #22602, #22638, #22722, #23315, #23812 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #23737, #23738 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21880 `Ca <- (Al<=0, Ba<=1, K<=0.5, Mg<=0.4, Si<=1.5) [RHS<=1]` | #21895, #23209, #23631, #23754 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21882 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=1.4) [RHS<=1]` | #23344 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23619 `Ca <- (Al<=0, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1]` | #21883, #21886, #21897, #22441, #22442, #22444, #22457, #22459, #22528, #22551, #22552, #22605, #22635, #22690, #22707, #22708, #22714, #22780, #22798, #22803, #22810, #22822, #22823, #22942, #22944, #23192, #23199, #23212, #23252, #23339, #23398, #23399, #23526, #23529, #23536, #23559, #23766, #23827, #23836, #23847 | condizione ridondante × 37; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23200 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #21884, #22007, #22008, #22609, #22610, #22688, #22718, #22720, #23206, #23214, #23319, #23327, #23337, #23540, #23549 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21887 `Ca <- (Al<=1.5, Ba<=0, K<=0.3, Mg<=0.7, Si<=0) [RHS<=1]` | #21893, #22051, #22562, #23317, #23414 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22922 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #21888, #22451, #23299, #23768 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21889, #22467, #22473 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21890 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22005, #22462 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21892 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.8, Si<=0.2) [RHS<=1]` | #21891, #22003, #22421, #22423, #22427, #22617, #22618, #22789, #22791 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22947 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1]` | #21898, #22402, #22410, #22432, #22440, #22465, #22519, #22521, #22523, #22525, #22529, #22539, #22571, #22585, #22781, #22950, #22951, #23342, #23402, #23568, #23777, #23778, #23784, #23785, #23839, #23866 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #21899, #22009, #22439, #22456, #22474, #22706, #22850, #22889, #23246, #23412, #23861 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #21901 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=1, Si<=0.3) [RHS<=1]` | #22710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21902 `Ca <- (Al<=0, Ba<=1, K<=0.7, Mg<=0.4, Si<=1) [RHS<=1]` | #22916, #23322, #23466 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21906 `Ca <- (Al<=0.3, ID<=13, K<=0, Na<=0.5, Si<=0.3) [RHS<=1]` | #22137 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23166 `Ca <- (ID<=7, K<=0, Mg<=0, Na<=1.5) [RHS<=1]` | #21909, #21910, #22262, #22335, #22968, #23032, #23037, #23422, #23440, #23590, #23734 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #23719 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #21918, #21921, #21938, #21960, #22256, #22330, #23728 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23709 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #21923, #22129 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23363 `Ca <- (ID<=1, K<=0, Si<=1.1, Type<=0) [RHS<=1]` | #21927, #21931, #22347, #23708 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23703 `Ca <- (Al<=0.3, ID<=15, K<=0, Si<=0.1) [RHS<=1]` | #21929, #22240, #23017 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21930 `Ca <- (Al<=0.3, ID<=6, K<=0, Na<=0.4, Si<=1.5) [RHS<=1]` | #21932, #22136, #22967, #23510 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21934 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #22981, #23111, #23114 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23136 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #21939, #23061, #23113 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23575 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #21941, #22113, #22370, #22773, #22999, #23576, #23882 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23379 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #21945, #23271, #23433, #23697 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23120 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #21957 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22603 `Ca <- (Al<=1.2, Ba<=0, K<=0, Mg<=1.4, Na<=1, Si<=0.4) [RHS<=1]` | #21970, #21972, #22004, #22693, #22694 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23248 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.4, Si<=0.7) [RHS<=1]` | #21973, #21975, #22645, #22679, #22686, #22701, #23213, #23223, #23539 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974, #23553 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22697 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #22628, #22642, #22678, #22704, #22713 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22515 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #21978, #21979, #22002, #22625, #22643, #22650, #22661, #22691 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #23328 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #21980, #22651, #23329 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21981 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.5, Type<=1) [RHS<=1]` | #21982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21984 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.7, Si<=0.9, Type<=1) [RHS<=1]` | #21983, #21996 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23747 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #21985, #21986, #22664, #22668, #22689, #23761 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23326 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Si<=0.9, Type<=2) [RHS<=1]` | #21987, #21997, #22001, #23325, #23333, #23628 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #21988, #21989, #21990, #22660, #22676, #22682 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21991 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #21993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23752 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #21998, #23523 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23210 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=1.1) [RHS<=1]` | #21999, #22000, #22623, #22630, #22631, #23208, #23330, #23331, #23332, #23632 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22937 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #22006, #22428, #22540, #22779, #22886, #22904, #22952, #23198, #23541, #23819 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22010 `Ca <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #22580, #22859 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22910 `Ca <- (K<=0.1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #22012, #22547, #22550, #23389, #23809, #23829 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22912 `Ca <- (K<=0.1, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #22013, #22015, #22752, #22819, #22821, #22852, #22856, #22857, #23395, #23408, #23534, #23554, #23555, #23820, #23834, #23848 | condizione ridondante × 16 |
| RHS=Ca, soglia 1 | #22584 `Ca <- (Al<=0.7, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22014, #22549 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22020 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22579, #22735, #22765 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23290 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #22023 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22025 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #23740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23101 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #22026, #22372, #22388, #22496, #22497, #22632, #22662, #22849, #23204, #23630, #23744, #23745, #23757 | condizione ridondante × 13 |
| RHS=Ca, soglia 1 | #22042 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #22436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22044 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #22744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23296 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #22045, #22599, #22736 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #22047, #22048, #22382, #22391, #22450, #22487, #22489, #22505, #22536, #22853, #22854, #22894, #22949, #23147, #23292, #23293, #23813, #23825, #23858, #23871 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22925 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #22060 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22062 `Ca <- (Ba<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.4, Type<=0) [RHS<=1]` | #22959 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22069 `Ca <- (Ba<=0, ID<=15, Mg<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22091, #23642, #23648, #23653, #23654, #23675, #23676 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22078 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22080, #22081, #22084, #22088, #23685, #23687 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23692 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #22082, #22083, #23372, #23373, #23657, #23659, #23661, #23662, #23664, #23665, #23666 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #22326 `Ca <- (Al<=0.3, ID<=7, K<=1.3, Mg<=1, Si<=0.3) [RHS<=1]` | #22087, #22228, #22230, #22301, #23608, #23613 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22106 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23134, #23285, #23581, #23803 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22294 `Ca <- (Al<=0.5, ID<=5, K<=0.1, Mg<=1.3, Si<=0.3) [RHS<=1]` | #22115, #22232 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23716 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #22116, #22295 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22118 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22119, #22121 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22359, #22363, #23505, #23506, #23877, #23878 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22124 `Ca <- (ID<=7, K<=1.3, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #23015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22296 `Ca <- (Al<=0.8, ID<=5, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #22127, #23018, #23610 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22177 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22133, #22176 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23421 `Ca <- (Al<=0.5, ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22144, #22162, #22163, #22180, #22237, #22239, #23420, #23516, #23672 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22145 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Mg<=1.1, Na<=0.4, Si<=0.5) [RHS<=1]` | #22146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22147 `Ca <- (Al<=0.2, ID<=11, K<=0.1, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #22250, #22251, #22252, #22253 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22148, #22150, #23669, #23670 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22153 `Ca <- (Al<=0.2, ID<=7, K<=1.3, Mg<=0.9, Na<=0.8, Si<=1.5) [RHS<=1]` | #22229, #22231 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #22154, #22155, #22157, #22158, #22168, #22224, #23154, #23155 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #22161 `Ca <- (Al<=0.5, ID<=12, K<=1.3, Mg<=0, Na<=0.2, Si<=0.9) [RHS<=1]` | #22164, #23156 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22169 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #22166, #22170, #22217 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22842 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22167, #22883 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22984 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #22171, #22311, #23022, #23504, #23587, #23589 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22760 `Ca <- (K<=0.3, Mg<=0, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #22181 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23008 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #22183, #22200 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22982 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #22185, #22218, #23021 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23005 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #22195, #23875 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23029 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #22197, #23000 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23013 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.4) [RHS<=1]` | #22198, #22207, #22211, #22316, #23006, #23028, #23616 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22317 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=0.7, Si<=0.3) [RHS<=1]` | #22208, #22212, #22331 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22245 `Ca <- (Al<=1.5, ID<=10, K<=0.3, Mg<=0, Na<=1.5, Si<=0.4) [RHS<=1]` | #22956, #23158, #23644 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22328 `Ca <- (Al<=0.5, ID<=8, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22247 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22271 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=0.9, Si<=1) [RHS<=1]` | #22270, #22272, #22281, #22333, #22337, #22349 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22291 `Ca <- (Al<=0.2, ID<=10, K<=0, Mg<=1.5, Si<=1.1) [RHS<=1]` | #22352, #23490 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22300 `Ca <- (Al<=0.1, ID<=8, K<=1.3, Mg<=1.2, Si<=0.9) [RHS<=1]` | #22304, #22336 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22313 `Ca <- (Al<=0.8, ID<=4, K<=1.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23381 `Ca <- (Al<=0, Ba<=0, ID<=4, Si<=0.9) [RHS<=1]` | #22338, #22339, #22340, #22356, #23270, #23272, #23417, #23427, #23717, #23725 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23502 `Ca <- (Al<=0.1, Ba<=1, ID<=15, K<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22351, #23494 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22358 `Ca <- (Al<=0.1, ID<=15, K<=0.5, Mg<=0.9, Si<=1.3, Type<=0) [RHS<=1]` | #22353, #22354, #22355, #22357, #23496, #23497, #23498, #23499, #23508 | sbilanciata × 9 |
| RHS=Ca, soglia 1 | #23495 `Ca <- (Al<=0.2, Ba<=1, ID<=15, K<=0.2, Mg<=1.3, Si<=0.4) [RHS<=1]` | #22364, #23507, #23678 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22373 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22375 `Ca <- (Al<=0.2, K<=1.3, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #22454, #23816 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22384 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #22593 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22387 `Ca <- (Al<=0.1, K<=0, Mg<=1.5, Na<=0.5, Si<=0.5) [RHS<=1]` | #23312 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22935 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #22393, #22522, #22578, #23635, #23810, #23814, #23859 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23264 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0) [RHS<=1]` | #22399, #22400, #22564, #23202, #23247, #23403, #23787 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832, #23522 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22407, #22517 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22409, #22429, #22437, #22438, #22466, #22481, #22512, #22514, #22627, #22840, #22851, #22890, #22891, #23211, #23216, #23217, #23232, #23548, #23565, #23862 | condizione ridondante × 20 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #22611 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22415 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #22416, #22575 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22417 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22612, #23220 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22419 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #22418, #22647, #22790 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23860 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #22420, #22503, #22532, #22615 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22463, #22508 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22486 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #22424, #22509, #22510, #22535, #22619, #22646, #22699, #23857, #23869, #23870 | sbilanciata × 6; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22426 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #22624 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22447 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #22434, #22566, #22587, #22702, #22827 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22435 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22446, #22449, #22626, #22636, #22712, #22826, #22829, #23318, #23320, #23345, #23537 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22445 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #22492, #22825, #23215, #23533 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22715, #22828, #23219, #23346 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22452, #22637, #22880, #23233, #23547 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22526, #22574, #22723, #22907 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23229 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #22460, #22530 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22464, #22665, #23234 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22613, #22614 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22475 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22469, #23235 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23231, #23546 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23266 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.2, Si<=0) [RHS<=1]` | #22477, #22527, #22586, #23479, #23636, #23776, #23792, #23796, #23797 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22484 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22478, #23238 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22480, #22717, #23245 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22491, #23544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22498 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23251 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #22501, #22516, #23243 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22537 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #22531, #23254, #23563 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22948 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #22533, #22534, #22888 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22538 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=1.5, Si<=0.1) [RHS<=1]` | #22906 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22542 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #22544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23227 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #22543, #22565, #22657, #23543 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22546 `Ca <- (Al<=0.1, Mg<=1.4, Na<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #23851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22554 `Ca <- (Al<=0.8, Mg<=1, Na<=0.2, Si<=0.1, Type<=0) [RHS<=1]` | #22733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22558 `Ca <- (Al<=0.8, Mg<=1.3, Na<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #22751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22567, #22577, #22589 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22576 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #22898, #23394, #23818 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23314 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.5, Si<=0.6, Type<=1) [RHS<=1]` | #22595, #22598, #22703, #22716, #22721, #23347, #23349 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22607 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #22634, #22654, #22655 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23222 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=1]` | #22608, #22629, #22639, #23207, #23560 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22698 `Ca <- (Al<=1.3, Ba<=0, K<=0.1, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #22616, #22648 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22620 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #22621, #22622, #22641, #22653, #22670, #22673, #22681 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #22640 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #22649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23746 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22652, #22675, #22685 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22656 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8) [RHS<=1]` | #22663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23226 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #22658 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23194 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=1]` | #22659 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22666 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.5, Si<=0.3) [RHS<=1]` | #23335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22669 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #22671, #22672, #22674 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23749 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22684, #23739 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23218 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #22695, #23564 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23392 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #22709, #23334 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23755 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #22719, #23400 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22965 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #22724, #23169, #23267, #23456, #23623 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22725 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.4, Si<=0.4) [RHS<=1]` | #22778, #23268 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23452 `Ca <- (K<=0, Mg<=0.2, Na<=1.5, Type<=0) [RHS<=1]` | #22727, #22730, #22795, #22897, #22903, #22908, #23467, #23867 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22771 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.3, Si<=1.2, Type<=0) [RHS<=1]` | #22728, #22729, #22741, #22742, #22766, #22772, #22785, #22792, #22793, #22794, #22845, #22866, #22871, #22873, #22877, #22882, #22892, #22895, #22899, #22900, #22901, #22902 | condizione ridondante × 16; sbilanciata × 6 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #22732, #22737, #23471 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22754 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #22738, #22739, #22764, #22768, #22844, #22872, #22876, #22881, #22896 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23453 `Ca <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #22743, #22770, #23842, #23843 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22786, #22787, #22820, #22847, #22858, #22884, #22911, #23550, #23828, #23852, #23854, #23863, #23865 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22755 `Ca <- (K<=1.3, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22870 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22846 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22784, #22836, #22841, #23521, #23545 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #22788 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22834, #22863, #22864, #23520, #23557 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23826 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22796, #22799, #22800, #22801, #22804, #22805, #22806, #22807, #22808, #22838, #23837, #23841, #23844 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23473 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22797, #22802, #22917, #23404, #23405, #23475, #23525, #23528, #23835, #23840 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23411 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #22809, #23406, #23524, #23527, #23530, #23542, #23567, #23845, #23855 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22831 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22811, #22830, #22843, #22861, #22885, #23517, #23552 | sbilanciata × 7 |
| RHS=Ca, soglia 1 | #22812 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #23531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22813 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=0.4, Si<=0.9, Type<=0) [RHS<=1]` | #22814, #22815, #23532 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22817 `Ca <- (Al<=0.1, K<=0, Mg<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #22818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837, #23538 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23472 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #22879 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22887 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #23562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22893 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #23566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22918 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #23474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23052 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #23083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #23053, #23679, #23684, #23690 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23086 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=1.1, Si<=0.2) [RHS<=1]` | #23609 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23105 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #23110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23129 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #23582, #23585, #23800 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #23190 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23191 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=1]` | #23742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23261 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #23618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23324 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.3, Si<=1.1, Type<=3) [RHS<=1]` | #23626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23385 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #23731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23823 `Ca <- (Al<=0.1, K<=1.3, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #23397, #23407, #23832, #23846, #23856 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #23409 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23401, #23410, #23535, #23853, #23868 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23726 `Ca <- (Al<=0.1, ID<=5, K<=0, Si<=1.5) [RHS<=1]` | #23464 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23469 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #23872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23500 `Ca <- (Al<=0.2, Ba<=0, ID<=15, K<=0, Mg<=1.5, Si<=1.1) [RHS<=1]` | #23513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23518 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #23519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23611 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23607, #23614, #23656 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23736 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23627 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23741 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #23629 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23651 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=1]` | #23652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23764 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #23770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24104 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #23890, #23942, #24028, #24430 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #23894 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0]` | #23901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24014 `Ca <- (Al<=0, Ba<=0, ID<=2, Si<=0.3) [RHS<=0]` | #23895, #23918, #23919, #23920, #23923, #23924, #23931, #23934, #23935, #23936, #23937, #23944, #23948, #23955, #23962, #23979, #23980, #23983, #24023, #24024, #24033, #24131, #24164, #24166, #24219, #24254, #24487, #24493 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #23896 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #23951, #23959, #24222 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #23925 `Ca <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24006, #24169 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #23929 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23930 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #23952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23940 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #24443, #24473 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24464 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #23958, #24379, #24383 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24175 `Ca <- (Al<=0.4, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #23969, #24177, #24198, #24352, #24353, #24392 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24176 `Ca <- (Al<=0.3, ID<=14, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0]` | #23970, #24179 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23972 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #24013, #24016, #24018, #24019, #24020, #24025, #24026, #24029, #24056, #24059, #24060, #24061, #24062, #24071, #24077, #24094, #24096, #24097, #24101, #24117, #24123, #24143, #24151, #24162, #24205, #24206, #24207, #24213, #24215, #24218, #24269, #24275, #24276, #24279, #24327, #24330, #24355, #24372, #24411, #24445, #24450, #24480, #24498, #24499 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #23975 `Ca <- (ID<=1, K<=1.3, Mg<=0.1, Na<=0.1) [RHS<=0]` | #23989, #24069, #24070, #24235 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24067 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #24004 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24012 `Ca <- (Ba<=0, ID<=2, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #24035, #24058, #24080 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #24027 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #24039, #24098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24037 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #24216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24083 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #24447 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24105 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #24106, #24107, #24112, #24163, #24165, #24196, #24242, #24448, #24488, #24494 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #24278 `Ca <- (ID<=2, K<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #24130, #24138, #24171, #24403 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #24217 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.7) [RHS<=0]` | #24133, #24321 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24212 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #24134, #24135, #24142, #24214, #24226, #24268, #24329, #24361, #24500 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24221 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #24140, #24141, #24147 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24149 `Ca <- (Al<=0.4, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #24150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24155 `Ca <- (Al<=0.4, ID<=15, K<=0.4, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #24180, #24304 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24157 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #24158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24228 `Ca <- (Al<=0.2, ID<=2, K<=0.5, Mg<=0.1, Si<=0.2) [RHS<=0]` | #24412, #24415 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24310 `Ca <- (Al<=0.2, K<=0, Mg<=0.2, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0]` | #24316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24322 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #24323, #24342 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24404 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #24343, #24431 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #24377 `Ca <- (Al<=0.3, Ba<=0, ID<=14, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24508 `Ba <- (Fe<=15) [RHS<=3]` | #24502, #24503, #24504, #24505, #24506, #24507, #24510 | sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24841 `Ba <- (ID<=15, K<=0.5, Na<=0.6) [RHS<=2]` | #24511, #24633 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24512 `Ba <- (Al<=1.3, ID<=15, Na<=0.4) [RHS<=2]` | #24957 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24546, #24564 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24867 `Ba <- (Mg<=1.5, Si<=0) [RHS<=2]` | #24514, #24658, #24758 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24951 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #24515, #24541, #24730 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24952 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #24516, #24542, #24543, #24547, #24565, #24636, #24643, #24680, #24704, #24732, #24739, #24857, #24888, #24909, #24930, #24933 | condizione ridondante × 16 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24548, #24598, #24642, #24856 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24518, #24624, #24659, #24722, #24821, #24845, #24866, #24895, #24938, #24941 | condizione ridondante × 10 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24815 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #24521 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24523, #24524, #24525, #24529, #24530, #24531, #24533, #24534, #24627, #24678, #24690, #24691, #24706, #24740, #24789, #24819, #24837, #24843, #24848, #24868, #24870, #24885, #24886, #24887, #24893, #24897, #24898, #24910, #24934, #24958 | condizione ridondante × 22; sbilanciata × 8 |
| RHS=Ba, soglia 2 | #24807 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #24532, #24601, #24603, #24606, #24787, #24808, #24817, #24820 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24535, #24824 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24889, #24890, #24891, #24900, #24954 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24689 `Ba <- (Al<=0.4, K<=1.3, Mg<=1.3, Na<=0.6) [RHS<=2]` | #24538, #24615 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24932 `Ba <- (Al<=0.1, Ca<=4, Type<=0) [RHS<=2]` | #24540, #24637 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24544, #24640, #24641, #24902, #24905, #24918 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24549 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=2]` | #24613, #24692, #24697, #24833, #24907, #24912 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24836 `Ba <- (K<=1, Mg<=1.3, Na<=1, Si<=1.5) [RHS<=2]` | #24550, #24588, #24629, #24630, #24631, #24675, #24679, #24698, #24711, #24714, #24765, #24766, #24776, #24829, #24834, #24864, #24875 | sbilanciata × 10; condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24551, #24556, #24672, #24681, #24718, #24781 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24552, #24677, #24716, #24767, #24784, #24830, #24873, #24878, #24880, #24881 | condizione ridondante × 10 |
| RHS=Ba, soglia 2 | #24605 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #24553, #24561, #24574, #24587, #24595, #24669, #24688, #24693, #24694, #24696, #24717, #24775, #24780, #24810, #24825, #24865, #24906, #24913 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24554 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #24563, #24724, #24942, #24946 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24557, #24558, #24628, #24654, #24783, #24827, #24849, #24947 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24559 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24560, #24914 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566, #24582 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24701 `Ba <- (Al<=0.2, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #24567, #24579, #24662, #24745, #24792 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24568, #24575, #24576, #24578, #24590, #24607, #24664, #24702, #24708, #24768 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24831 `Ba <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #24569, #24647, #24703, #24769, #24828, #24876, #24879, #24882, #24959 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24860 `Ba <- (Al<=0.5, Ca<=2, Si<=1.5, Type<=3) [RHS<=2]` | #24570, #24572, #24581, #24584, #24585, #24683, #24710, #24791, #24794 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24755 `Ba <- (Al<=0.4, K<=1.3, Na<=0.7, Si<=0.5) [RHS<=2]` | #24571, #24621, #24670 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24899 `Ba <- (Al<=0.1, K<=1.1, Na<=0.6) [RHS<=2]` | #24573, #24712, #24752 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24915 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24577, #24592, #24700, #24715, #24735, #24770, #24772 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24583, #24589, #24793, #24795, #24796 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24586, #24695, #24779, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24949 `Ba <- (Ca<=1, K<=0.7, Si<=0.1) [RHS<=2]` | #24591, #24596, #24597, #24600, #24651, #24665, #24668, #24707, #24709, #24757, #24759, #24762, #24854, #24859, #24863, #24937 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24593, #24666, #24855 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24620, #24650, #24667, #24676, #24761 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24599, #24610, #24638, #24644, #24673, #24725, #24760, #24782, #24798, #24803, #24920 | condizione ridondante × 11 |
| RHS=Ba, soglia 2 | #24728 `Ba <- (Al<=0.7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #24602, #24611, #24774, #24786 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24608, #24639, #24645, #24656, #24773, #24800, #24801, #24832, #24945 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24609, #24771, #24777, #24919 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24929 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=2]` | #24612, #24903, #24935 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24614, #24661, #24853, #24862 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24847 `Ba <- (Al<=0.2, Ca<=1, K<=0.7, Si<=1.5) [RHS<=2]` | #24616, #24674, #24705, #24741, #24746, #24748, #24846, #24861 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24649, #24671, #24742 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24751 `Ba <- (Al<=0.2, K<=1.3, Na<=0.7, Si<=0.7) [RHS<=2]` | #24622, #24753, #24754 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626, #24685, #24872 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24632 `Ba <- (Ca<=1, ID<=15, Si<=1.5) [RHS<=2]` | #24736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24635 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #24731, #24790, #24869, #24908, #24911 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24948 `Ba <- (Ca<=2, K<=0.6, Si<=0.5) [RHS<=2]` | #24646, #24657, #24826, #24874 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24660 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #24901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24928 `Ba <- (Al<=0.2, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #24682, #24904 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24840 `Ba <- (ID<=15, K<=0.1, Na<=1.4) [RHS<=2]` | #24687, #24785, #24818, #24852, #24924 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24943 `Ba <- (ID<=15, Na<=1.5, Si<=1.5) [RHS<=2]` | #24713, #24811, #24812, #24923 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24723 `Ba <- (Na<=1.5, Si<=0, Type<=4) [RHS<=2]` | #24917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24729, #24738, #24749, #24750, #24844 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24763, #24842, #24884, #24892, #24926 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24799 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #24921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24960 `Ba <- (Al<=0.8, ID<=8, Na<=0) [RHS<=1]` | #25743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24961 `Ba <- (Al<=0.7, ID<=15, Na<=0) [RHS<=1]` | #25611, #25920 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25150, #25497, #25612 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25740 `Ba <- (ID<=1, K<=1.3, Na<=0.6) [RHS<=1]` | #24964, #25713, #25802 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25816 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #24966, #25084, #25226, #25227, #25232, #25831 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24967, #24997, #25023, #25076, #25077, #25082, #25085, #25125, #25126, #25127, #25516, #25517, #25600, #25603, #25636, #25720, #25725, #25726, #25728, #25788 | condizione ridondante × 20 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25471 `Ba <- (Al<=0.5, ID<=9, Na<=0.5, Si<=0.9) [RHS<=1]` | #24970, #25099, #25234, #25254, #25468, #25569, #25877 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #24971, #25007, #25060, #25239, #25483, #25690, #25881 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24996 `Ba <- (Ca<=2, ID<=15, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24972, #25069, #25118, #25245, #25264, #25292, #25423, #25487, #25538, #25617, #25694, #25699 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25478 `Ba <- (Al<=0.4, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #24973, #25061 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25115 `Ba <- (Al<=0.6, ID<=6, Mg<=1.5, Na<=0.4) [RHS<=1]` | #24974, #25248, #25488 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25113 `Ba <- (Al<=0.8, ID<=7, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24975, #25114, #25489 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24978 `Ba <- (Al<=0.7, ID<=15, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #24976, #25294, #25716 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25147 `Ba <- (Al<=0.6, ID<=15, Si<=0.3, Type<=0) [RHS<=1]` | #24977 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24979, #24980, #25157, #25715 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #24986, #25374, #25375 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25377 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #24983, #25605, #25915 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24988 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #25018, #25298, #25328, #25445, #25591, #25834 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25544 `Ba <- (Ca<=2, ID<=11, K<=0.7, Na<=0.2) [RHS<=1]` | #24990, #25068, #25117, #25244, #25249, #25262, #25291, #25490, #25493, #25700, #25776 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25111 `Ba <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24991, #25479, #25887 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25696 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25543 `Ba <- (Ca<=1, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #24993, #25614, #25692 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24994 `Ba <- (Ca<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=1]` | #25135 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25741 `Ba <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #24995 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25184 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #24998, #24999, #25000, #25001, #25002, #25013, #25014, #25033, #25036, #25057, #25120, #25123, #25195, #25196, #25197, #25198, #25203, #25204, #25205, #25206, #25209, #25210, #25211, #25212, #25214, #25218, #25220, #25224, #25317, #25318, #25319, #25332, #25333, #25336, #25337, #25338, #25339, #25340, #25341, #25342, #25343, #25344, #25345, #25346, #25347, #25348, #25349, #25350, #25351, #25352, #25353, #25355, #25356, #25360, #25362, #25363, #25364, #25381, #25383, #25385, #25387, #25389, #25391, #25393, #25395, #25397, #25400, #25405, #25407, #25409, #25411, #25413, #25415, #25430, #25434, #25436, #25439, #25441, #25449, #25450, #25451, #25519, #25521, #25526, #25535, #25562, #25595, #25623, #25634, #25638, #25640, #25642, #25644, #25646, #25648, #25650, #25652, #25654, #25658, #25660, #25663, #25665, #25667, #25669, #25673, #25732, #25766, #25767, #25768, #25769, #25773, #25779, #25785, #25790, #25813, #25823, #25844, #25856 | condizione ridondante × 113; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #25460 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #25003, #25071, #25421, #25456, #25457, #25540, #25619, #25620, #25681, #25797, #25860, #25862, #25865 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25513 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #25004, #25149, #25369, #25858, #25863, #25884 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25864 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #25005 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25542 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #25006, #25008, #25009, #25134, #25422, #25530, #25545, #25565, #25616, #25618, #25629, #25678, #25688, #25693, #25697, #25698, #25885 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25695 `Ba <- (Al<=1.3, ID<=15, K<=1.2, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25420, #25687, #25691 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25015, #25701 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25175, #25308 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25017 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #25094, #25777 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25020, #25817, #25820, #25832, #25926 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25313, #25625, #25724, #25730, #25818 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25185 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #25022, #25024, #25096, #25733, #25774, #25824, #25825, #25827 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25026 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #25428, #25853 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25027 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25130, #25132, #25427, #25685 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25889 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #25028, #25050, #25161, #25301, #25527, #25795, #25897 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25792 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #25030, #25160, #25162, #25193, #25315, #25357, #25358, #25365, #25419, #25444, #25675, #25793 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25635 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25180, #25902, #25903 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25034 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #25037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25035 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #25320, #25448 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25931 `Ba <- (Al<=0.7, K<=0.6, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25039, #25041, #25142, #25143, #25144, #25933, #25941 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25833 `Ba <- (Al<=0.3, Mg<=1, Si<=1.5, Type<=0) [RHS<=1]` | #25040, #25461 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25321 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=1.5) [RHS<=1]` | #25042, #25043, #25814 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25786 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #25044, #25167, #25168, #25169, #25189, #25192, #25417, #25418, #25586, #25904, #25939, #25940 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25546 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #25047, #25173, #25454, #25621, #25729 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25582 `Ba <- (Al<=0.9, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25054, #25078, #25081, #25086, #25091, #25092, #25354, #25524, #25583, #25587, #25589 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25051 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #25052, #25335, #25432, #25523, #25571, #25574 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25055 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #25164, #25177, #25575 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25324, #25465, #25573, #25752, #25753, #25918, #25938 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25102 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #25059, #25233, #25258, #25470, #25492, #25567, #25689, #25775, #25807, #25879, #25880 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #25062, #25263, #25475 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25256 `Ba <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.4) [RHS<=1]` | #25063, #25141, #25146, #25801 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25871 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.5) [RHS<=1]` | #25064 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25868 `Ba <- (Al<=0.7, ID<=10, K<=1.3, Si<=0.8) [RHS<=1]` | #25065, #25136, #25875 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25873 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.5) [RHS<=1]` | #25066, #25067, #25128, #25371, #25373, #25872 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25070, #25152, #25261, #25505, #25531, #25869, #25870 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25072 `Ba <- (Ca<=2, K<=1.3, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25280, #25286, #25287, #25304, #25305, #25306, #25930, #25935, #25936, #25937 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073, #25188, #25190, #25584 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25229, #25230, #25928 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25087, #25093, #25166, #25176, #25181, #25329, #25579, #25580, #25810, #25898, #25901 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25124 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #25088, #25089, #25090, #25172, #25326, #25433, #25462, #25464, #25525, #25581, #25585, #25661 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25705 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #25098, #25467 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25706 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #25100, #25473, #25878 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25101 `Ba <- (Al<=0.8, ID<=4, Mg<=1, Na<=0.5) [RHS<=1]` | #25257, #25469, #25494, #25495, #25496 | sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25116 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #25103, #25250, #25491, #25888 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25484 `Ba <- (Al<=0.2, ID<=15, Na<=0.3, Si<=1.4) [RHS<=1]` | #25105, #25106, #25240, #25613 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25107 `Ba <- (Al<=0.4, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25241, #25481, #25679 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25109 `Ba <- (Al<=0.1, ID<=11, Mg<=1.5, Na<=0.5) [RHS<=1]` | #25482, #25615 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25924 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #25112, #25151, #25498, #25610, #25742, #25886 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25159, #25425 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25131 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0.3, Si<=1) [RHS<=1]` | #25138, #25139, #25140, #25426 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25133 `Ba <- (Al<=1.3, ID<=15, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25145 `Ba <- (Ca<=3, ID<=15, K<=0.1, Type<=0) [RHS<=1]` | #25529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25154, #25876 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25268 `Ba <- (Ca<=1, ID<=13, Na<=0.8, Si<=0.4) [RHS<=1]` | #25155, #25246, #25501 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25259 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.5) [RHS<=1]` | #25156, #25235, #25514, #25566, #25570 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25163 `Ba <- (Al<=1.3, K<=0, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #25165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25174 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.4, Na<=0.4, Si<=0.5) [RHS<=1]` | #25300 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25452, #25826 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25191, #25225 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25194, #25446, #25631, #25762, #25763, #25821, #25845 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25593 `Ba <- (Al<=0.1, Ca<=0, Na<=1.3) [RHS<=1]` | #25199, #25200, #25207, #25208, #25213, #25270, #25271, #25334, #25380, #25382, #25384, #25386, #25388, #25390, #25392, #25394, #25396, #25399, #25403, #25406, #25408, #25410, #25412, #25414, #25429, #25431, #25435, #25437, #25440, #25518, #25520, #25522, #25561, #25633, #25637, #25639, #25641, #25643, #25645, #25647, #25649, #25651, #25653, #25656, #25659, #25662, #25664, #25666, #25668, #25672, #25674, #25723, #25758, #25759, #25764, #25778, #25783, #25789, #25791, #25822, #25846, #25848, #25893, #25894 | condizione ridondante × 59; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #25594 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #25219, #25221, #25223, #25359, #25361, #25765, #25770, #25771, #25892 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25231 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25236, #25502 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25242 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Na<=0.5, Si<=1.5) [RHS<=1]` | #25680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25243, #25247, #25370, #25372, #25485 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25515 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #25251, #25476 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25504 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.5) [RHS<=1]` | #25252 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25253, #25500, #25837, #25849 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25474, #25480, #25568, #25838, #25851 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25272 `Ba <- (K<=1.3, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25281, #25311, #25828 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25942 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25274, #25282, #25290, #25466, #25604, #25609, #25932, #25943 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25275 `Ba <- (K<=1.3, Mg<=1.5, Si<=0, Type<=1) [RHS<=1]` | #25288, #25289, #25607 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25276 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #25314, #25316, #25325, #25736, #25737 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25278 `Ba <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25303, #25934 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25284 `Ba <- (K<=1.2, Mg<=1, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #25279, #25285, #25302, #25309, #25927, #25929 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25477 `Ba <- (Al<=0.7, ID<=15, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25295 `Ba <- (Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #25558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25376 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #25322, #25331, #25576, #25577, #25734, #25911, #25913, #25914 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25330 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25459 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #25366, #25528, #25799, #25867 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25367, #25510, #25854, #25857, #25874 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25368, #25503, #25852 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25424, #25808, #25809 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25442 `Ba <- (Al<=0, ID<=15) [RHS<=1]` | #25549 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25455, #25541, #25557, #25717, #25749, #25796, #25861 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25553 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #25463, #25588, #25761, #25819 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25486, #25532 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25922 `Ba <- (Ca<=2, ID<=3, Na<=0.5) [RHS<=1]` | #25537, #25539, #25556, #25745, #25923 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #25554, #25803 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #25555, #25806 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25805 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25572 `Ba <- (Al<=0, K<=1.3, Na<=0.6, Si<=0.5) [RHS<=1]` | #25906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25606 `Ba <- (K<=1.3, Na<=0.6, Si<=0, Type<=4) [RHS<=1]` | #25912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25622 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #25812 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25627 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #25702 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25683 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #25836 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25883 `Ba <- (Al<=1.2, Ca<=1, ID<=15, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25739, #25855 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25840 `Ba <- (Ca<=1, ID<=15, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25800 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25839 `Ba <- (Ca<=1, ID<=7, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25944 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #25946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25945 `Ba <- (Al<=0, ID<=15, Na<=0.5) [RHS<=0]` | #25991, #26020, #26022, #26024, #26035, #26037, #26039, #26064, #26066, #26067, #26111, #26146, #26161, #26166, #26171, #26218, #26221 | condizione ridondante × 17 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25949, #26242, #26243 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #25950, #25967, #26121, #26178, #26254 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26174 `Ba <- (Al<=0.6, ID<=1, Mg<=0.2, Si<=0.1) [RHS<=0]` | #25951, #26055, #26058, #26061, #26159 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #26250 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #25952, #26034, #26105, #26251 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25953 `Ba <- (Al<=0.2, ID<=15, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #26030, #26032, #26040, #26100, #26106, #26231 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #25958 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #25976, #26091, #26211 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25961 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #26180 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25963 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #26003, #26131, #26132 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26071 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #25966, #26010, #26117, #26118, #26126, #26130 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25969 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #26004, #26147, #26260, #26269 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #25977, #25987, #26073, #26079, #26089, #26149 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25973 `Ba <- (Al<=0.2, K<=0.3, Na<=0.8, Si<=0) [RHS<=0]` | #26090, #26150, #26192, #26214 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26152 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #25974, #26052, #26053, #26074, #26154, #26207, #26208, #26216, #26228, #26229, #26230 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25979 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #26081, #26128, #26145 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25988 `Ba <- (Al<=0.2, ID<=15, K<=1.3, Na<=0) [RHS<=0]` | #26234, #26255 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018, #26041, #26107, #26167, #26233 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26012 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #26183, #26249, #26264 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #26013 `Ba <- (Al<=0.1, ID<=15, Si<=0) [RHS<=0]` | #26015, #26133, #26172, #26212, #26215, #26244, #26248 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26026 `Ba <- (Al<=0.2, ID<=8, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #26027, #26029, #26059, #26099, #26103, #26157, #26232 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #26028, #26054, #26057, #26060, #26102, #26158 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #26179 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.8) [RHS<=0]` | #26033, #26062 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26048 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.4, Type<=0) [RHS<=0]` | #26049, #26080, #26127, #26267 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #26252 `Ba <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0]` | #26068, #26101, #26160, #26262 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26137 `Ba <- (Al<=0.2, Mg<=1.5, Si<=0, Type<=1) [RHS<=0]` | #26082, #26097, #26098 | condizione ridondante × 3 |
| RHS=Fe, soglia 1 | #26278 `Fe <- (RI<=1.5) [RHS<=1]` | #26273, #26275, #26277, #26279, #26281 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26339, #26469, #26470, #26576 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26423 `Fe <- (Al<=0.5, ID<=4, K<=0.7) [RHS<=0]` | #26284, #26341 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26604 `Fe <- (Ca<=2, ID<=5, Na<=0.3) [RHS<=0]` | #26286, #26522 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26288 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #26289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26290 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #26378, #26541 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26291 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #26330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26588 `Fe <- (Ca<=4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26293, #26400 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26294 `Fe <- (Al<=0.7, Na<=0.4, Si<=0.4) [RHS<=0]` | #26439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26331 `Fe <- (Al<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26295, #26314, #26326, #26449 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26296 `Fe <- (Al<=1.4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26397, #26587 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26298 `Fe <- (Mg<=0.1, Na<=1.5) [RHS<=0]` | #26537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26359, #26379, #26405, #26441, #26497, #26611 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #26300 `Fe <- (Mg<=1.5, Si<=0.1, Type<=2) [RHS<=0]` | #26317, #26562 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26563 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #26301, #26316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26425 `Fe <- (Al<=0.2, K<=0.7, Type<=1) [RHS<=0]` | #26302, #26419 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26446 `Fe <- (Al<=0.2, Mg<=1.4, Na<=1.5) [RHS<=0]` | #26303, #26308, #26309, #26310, #26329, #26335, #26371, #26406, #26414, #26417, #26418, #26447, #26466, #26523, #26528, #26558, #26561, #26615 | condizione ridondante × 13; sbilanciata × 5 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26304, #26338, #26340, #26346, #26460, #26471, #26513, #26515, #26556 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26391 `Fe <- (ID<=7, Mg<=1.5, Type<=0) [RHS<=0]` | #26305, #26461, #26496, #26516 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26311, #26458, #26462, #26552 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26312 `Fe <- (ID<=15, K<=0.7, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26313, #26352 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26332 `Fe <- (Al<=0.4, Mg<=1.4, Si<=0.2) [RHS<=0]` | #26315, #26327 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26586 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #26318, #26319, #26323, #26344, #26354, #26357, #26358, #26374, #26384, #26407, #26529, #26535, #26540, #26595 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26321 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #26320, #26385, #26504 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26465, #26584 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26328, #26401, #26415, #26593 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26444 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #26336, #26387, #26468, #26473, #26483, #26567 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26337 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26494 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #26342, #26424 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26343, #26373, #26436, #26539, #26560, #26564, #26565 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #26345 `Fe <- (Ca<=2, ID<=12, K<=0.7, Si<=0.4) [RHS<=0]` | #26361, #26362, #26364 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26555 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #26347, #26370, #26518, #26546, #26547 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26502 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #26348, #26368, #26451, #26557, #26614 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26456 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #26350, #26459, #26551, #26553, #26581, #26582 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26427 `Fe <- (Al<=0.5, ID<=15, Na<=1.5, Si<=0.4) [RHS<=0]` | #26351, #26578 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26589 `Fe <- (Al<=0.5, Mg<=1.4, Na<=1.5, Si<=0.4) [RHS<=0]` | #26353, #26356, #26377, #26386, #26404, #26531, #26590, #26591, #26592 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26434 `Fe <- (Al<=0.3, Ca<=0, ID<=9, Si<=1.5) [RHS<=0]` | #26363 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26612 `Fe <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=0]` | #26365, #26549 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26372 `Fe <- (Ca<=2, ID<=13, Si<=0.1) [RHS<=0]` | #26499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26402 `Fe <- (Ca<=0, K<=0, Na<=1.5) [RHS<=0]` | #26375, #26534, #26594 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26568 `Fe <- (K<=0.2, Mg<=1.5, Si<=0.4) [RHS<=0]` | #26376, #26474, #26505, #26506, #26507, #26572 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26422 `Fe <- (Al<=0.2, ID<=13, K<=0.6) [RHS<=0]` | #26381, #26392, #26421, #26573, #26577 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26416 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.5) [RHS<=0]` | #26388, #26390, #26525, #26532 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26481 `Fe <- (K<=0, Mg<=1.2, Na<=1.5) [RHS<=0]` | #26389, #26448, #26450 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26393 `Fe <- (Al<=0.4, ID<=6, Mg<=1.5) [RHS<=0]` | #26435 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26395 `Fe <- (Al<=0.3, ID<=9, Mg<=1.5) [RHS<=0]` | #26485, #26583 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26396 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #26426, #26536 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26398, #26464 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #26524 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26412, #26495 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26431 `Fe <- (Al<=0.4, ID<=9, Na<=1.2, Si<=0.7) [RHS<=0]` | #26428, #26429 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26477 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #26432, #26603 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26511 `Fe <- (ID<=4, Mg<=0.7, Na<=1.5) [RHS<=0]` | #26433 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26527 `Fe <- (Al<=0.7, Ca<=1, K<=0.1, Na<=0) [RHS<=0]` | #26437 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26509 `Fe <- (Al<=0, Mg<=1.5) [RHS<=0]` | #26445, #26616 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26548, #26575 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26455 `Fe <- (ID<=13, K<=0.3, Si<=0.1) [RHS<=0]` | #26490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26597 `Fe <- (Ca<=1, K<=0, Si<=0.9) [RHS<=0]` | #26463, #26559 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26476 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #26605 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26503 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26487 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #26492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26493 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #26542, #26544 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26500 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #26498, #26613 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26501 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #26517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26510 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #26574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533, #26569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26543 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #26545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26610 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #26554 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26566, #26571 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26579 `Fe <- (Al<=0.7, ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #26625 `Type <- (Fe<=15) [RHS<=6]` | #26619, #26621, #26622, #26623, #26624, #26626 | sbilanciata × 6 |
| RHS=Type, soglia 5 | #26627 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26629, #26635, #26638, #26644 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26639, #26640, #26642 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #26645 `Type <- (Mg<=0.3, Na<=0.1, Si<=0.2) [RHS<=5]` | #26637, #26643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 3 | #26671 `Type <- (Ba<=0, Mg<=0, Na<=0) [RHS<=3]` | #26667 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26768 `Type <- (ID<=15, Na<=0.3, Si<=0.9) [RHS<=2]` | #26674, #26675 | sbilanciata × 2 |
| RHS=Type, soglia 2 | #26676 `Type <- (Al<=0.5, Ca<=0, ID<=15) [RHS<=2]` | #26707, #26767 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26682 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #26677, #26678, #26701, #26712, #26713, #26725, #26766, #26769 | condizione ridondante × 8 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26710 `Type <- (ID<=13) [RHS<=2]` | #26764, #26765 | condizione ridondante × 2 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26726, #26749 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26943 `Type <- (ID<=3, Mg<=1.5, Si<=1.4) [RHS<=1]` | #26774, #26775, #26845, #26899, #26921, #26939, #27018 | sbilanciata × 7 |
| RHS=Type, soglia 1 | #27099 `Type <- (ID<=7, Na<=0.5, Si<=1.4) [RHS<=1]` | #26776, #26965, #26981, #27007, #27072 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27089 `Type <- (ID<=8, Na<=0.3, Si<=1.4) [RHS<=1]` | #26777, #26966, #26982, #27073 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26778 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #26972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27048 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #26779, #26964, #26980, #27071, #27088 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #27098 `Type <- (ID<=3, Na<=0.8, Si<=1.4) [RHS<=1]` | #26780, #26898, #26957, #26961, #26968, #26971, #26983, #27006, #27075 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #26904, #27060, #27082, #27084 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26784 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #27083 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26788 `Type <- (Al<=1.5, ID<=13, Na<=0) [RHS<=1]` | #26973, #26984, #26999, #27059, #27077, #27097 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26789, #26837, #26844, #26858, #26880, #26911, #26920, #26935, #26947, #26948, #27016 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26942 `Type <- (ID<=15, Mg<=1, Si<=1.5) [RHS<=1]` | #26790, #26832, #26855, #26881, #26929, #26949, #27012 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27109 `Type <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.4) [RHS<=1]` | #26791, #26792, #26805, #27020 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #27105 `Type <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.6) [RHS<=1]` | #26793, #27027, #27061 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794, #26819 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26802 `Type <- (Al<=0.7, Ba<=0, ID<=15, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26795, #26803 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27030 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26796, #26932, #27021 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26797 `Type <- (ID<=1, Si<=1.4) [RHS<=1]` | #26804, #26850, #26885, #26912, #27050 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26913 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #26798, #26922, #26923 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26851 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #26799, #26814, #26937, #26938, #26959, #26974, #26977, #26994, #27001, #27010, #27013, #27014, #27022, #27056, #27076, #27101, #27111 | condizione ridondante × 17 |
| RHS=Type, soglia 1 | #27074 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #26800, #27000 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26820 `Type <- (ID<=8, Mg<=1.5, Na<=0.5, Si<=1.4) [RHS<=1]` | #26806, #26830, #26853, #26924, #27085 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26823 `Type <- (ID<=15, Mg<=1.5, Na<=0.1, Si<=1.5) [RHS<=1]` | #26807, #26834, #26854, #26934 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26808 `Type <- (Ca<=1, ID<=13, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26872, #26992, #26993 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26811 `Type <- (Ca<=2, ID<=13, Mg<=1.4, Na<=0.5) [RHS<=1]` | #26809, #26927 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26822 `Type <- (ID<=13, Mg<=1.5, Na<=0.2, Si<=1.4) [RHS<=1]` | #26810, #26856, #26931 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26824, #26836, #26857, #26936 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26905 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #26818, #26900, #26944, #26997, #27029, #27079, #27081, #27087, #27092, #27102, #27108 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26821 `Type <- (ID<=15, Mg<=1.4, Na<=0.3, Si<=0.9) [RHS<=1]` | #26825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26828 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Na<=1.5) [RHS<=1]` | #26826, #26827, #26876, #26877, #26882, #27045 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26829 `Type <- (ID<=15, K<=0, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26835, #26878 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26833 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #26838, #26963, #26995, #27033 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26901 `Type <- (Al<=1, ID<=7, Si<=0.1) [RHS<=1]` | #26839, #26902 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26975, #27003, #27005, #27040, #27093 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26879 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26847, #26989 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27078 `Type <- (Ca<=0, ID<=15, Na<=0.1) [RHS<=1]` | #26848, #26852, #26875, #26951, #27024 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26859, #27086 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26861 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #27038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27036 `Type <- (Al<=0.1, ID<=13, K<=0, Si<=1.2) [RHS<=1]` | #26866, #26886, #27054 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26926 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.7) [RHS<=1]` | #26871, #26928, #26987 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27046 `Type <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26873, #26887 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26915 `Type <- (Fe<=0, ID<=15, K<=0.1, Mg<=1.3) [RHS<=1]` | #26874, #26914 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26889 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #26893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26892 `Type <- (Al<=0.4, ID<=13, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #26894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27042 `Type <- (Al<=0.1, ID<=13, K<=0.1, Si<=0.6) [RHS<=1]` | #26895 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27039 `Type <- (Al<=0.4, ID<=13, K<=0, Si<=0.4) [RHS<=1]` | #26896, #26958, #27043 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27034 `Type <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=1]` | #26897 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26907, #26908, #26917, #26918, #27023, #27025, #27069, #27070 | condizione ridondante × 8 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26925, #27063, #27064, #27104 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #27015 `Type <- (Al<=0.8, ID<=15, Mg<=0.5) [RHS<=1]` | #26933, #26954, #27026 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26950 `Type <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.4, Na<=1.5) [RHS<=1]` | #27011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26991 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27091 `Type <- (ID<=9, Na<=0.2, Si<=0.3) [RHS<=1]` | #26996, #27080 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #27103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27066 `Type <- (Al<=0.5, Fe<=0, ID<=14, Mg<=1.4) [RHS<=1]` | #27067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27410 `Type <- (ID<=1, Na<=0.7, Si<=1.4) [RHS<=0]` | #27113, #27278, #27316, #27325, #27436 | sbilanciata × 5 |
| RHS=Type, soglia 0 | #27437 `Type <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=0]` | #27114, #27279, #27315 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27438 `Type <- (Ca<=1, ID<=3, Na<=0.2) [RHS<=0]` | #27116, #27317, #27412 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27181 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #27117, #27318, #27413, #27416, #27439 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27415 `Type <- (ID<=2, Na<=0.2, Si<=1.4) [RHS<=0]` | #27119, #27281, #27320, #27326, #27441 | sbilanciata × 5 |
| RHS=Type, soglia 0 | #27140 `Type <- (ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0]` | #27127, #27132, #27133, #27141, #27147, #27157, #27158, #27165, #27197, #27256, #27269, #27311, #27391, #27428, #27431 | sbilanciata × 8; condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27131 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27139, #27156, #27273 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27134 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27142, #27160, #27274 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27257 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #27148, #27159, #27189, #27276, #27280, #27430 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27149 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #27150, #27151, #27193, #27201, #27205, #27207, #27218, #27249, #27290, #27312, #27333, #27355, #27358, #27374, #27381 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=Type, soglia 0 | #27336 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #27152, #27253, #27313, #27321, #27346, #27392, #27402, #27423 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27153 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.4) [RHS<=0]` | #27155, #27254, #27255, #27425, #27426 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Type, soglia 0 | #27417 `Type <- (Al<=0.1, ID<=10, K<=0, Mg<=0) [RHS<=0]` | #27163, #27216, #27378 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27252 `Type <- (Ca<=0, ID<=12, K<=0, Mg<=0) [RHS<=0]` | #27167, #27203, #27206, #27208, #27250, #27258, #27259, #27331, #27342, #27343, #27344, #27345, #27364, #27375, #27377, #27379, #27380 | condizione ridondante × 17 |
| RHS=Type, soglia 0 | #27215 `Type <- (Al<=0.1, ID<=15, K<=0, Mg<=0, Na<=0.3) [RHS<=0]` | #27171 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27261 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #27186, #27187, #27309, #27387, #27388, #27389 | condizione ridondante × 6 |
| RHS=Type, soglia 0 | #27209 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #27353, #27411 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27213 `Type <- (Al<=1.5, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0]` | #27221, #27284, #27297 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27420 `Type <- (Al<=0.2, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #27214, #27220 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27419 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #27219, #27285 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27222 `Type <- (Al<=0.6, ID<=11, K<=0, Mg<=0, Na<=0.4) [RHS<=0]` | #27234, #27291, #27334, #27359, #27373, #27376 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27424 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #27227 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27251 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #27283, #27332, #27357, #27383 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27271 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27314 `Type <- (ID<=2, K<=0, Na<=1.4) [RHS<=0]` | #27335, #27365, #27409, #27429 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27338 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #27349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 26273 | `Fe <- (Al<=1.5) [RHS<=1]` | 2134 |
| 26276 | `Fe <- (Si<=1.5) [RHS<=1]` | 1684 |

Copertura: Cov(A→B) = 78.62%, Cov(B→A) = 91.16%; il minimo è 78.62%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 10446 regole riduce il termine quadratico di circa **6.9 volte** ((27445/10446)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4810 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_4/soglia_15/rfd_potate_glass_107_4_soglia_15.csv`
