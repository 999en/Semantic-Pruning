# Potatura semantica delle RFD — glass_107_5, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_107_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 13453 |
| RFD rimosse | 13992 |
| Riduzione | 51.0% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 13453 |
| Cluster con più di una RFD | 4130 |
| Cluster da una sola RFD | 9323 |
| RFD con donor set vuoto (non fuse) | 7348 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.16x |

## Lettura del risultato

La riduzione è 51.0% (13992 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 4130 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=K, soglia RHS=1.5. Cluster di 5 regole; rappresentante scelta: #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11618 | `K <- (Al<=1.4, Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | 5 | 778 | 0.4096 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 11622 | `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | 4 | 831 | 0.4157 | 0.0000 | **rappresentante** |

La regola #11618 ha 5 attributi LHS contro 4 di #11622, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 35 regole; rappresentante scelta: #17637 `Ca <- (Ba<=2, Mg<=1.2, Si<=1.4, Type<=2) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17337 | `Ca <- (K<=0.4, Mg<=1.5, Si<=1.5, Type<=3) [RHS<=4]` | 4 | 752 | 5.3877 | 0.1773 | sbilanciata (somma distanze 5.3877 contro 3.0835) |
| 17358 | `Ca <- (Al<=0.9, K<=0.4, Mg<=1.5, Si<=1.5) [RHS<=4]` | 4 | 763 | 5.5305 | 0.1879 | sbilanciata (somma distanze 5.5305 contro 3.0835) |
| 17637 | `Ca <- (Ba<=2, Mg<=1.2, Si<=1.4, Type<=2) [RHS<=4]` | 4 | 898 | 3.0835 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #17637 ha la somma di distanze minima (3.0835). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #17358 (5.5305). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #220 `Na <- (ID<=1, K<=0.1, Si<=1) [RHS<=1.5]` | #12, #14, #15, #310, #349 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #325 `Na <- (Ca<=0, ID<=7, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #13, #47, #49, #142, #155, #179, #180, #184, #193, #202, #251, #255, #260, #281, #282, #287, #326, #333 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #19 `Na <- (Al<=0.4, Ca<=0, K<=0.3, Mg<=1.4, Type<=0) [RHS<=1.5]` | #37, #64, #69, #70, #72, #77, #84, #86, #90, #118, #119, #126, #127, #129, #190 | condizione ridondante × 6; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.5 | #238 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Type<=0) [RHS<=1.5]` | #20, #29, #74, #80, #120, #240 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #21 `Na <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=1.4, Type<=0) [RHS<=1.5]` | #63, #79, #117, #192 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #22 `Na <- (Al<=0, Ca<=4, K<=0.4, Mg<=0.1, Type<=1) [RHS<=1.5]` | #374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #239 `Na <- (Al<=0, Ca<=1, Mg<=0.7, Type<=0) [RHS<=1.5]` | #23, #32, #33, #34, #38, #321, #379, #380, #381 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #377 `Na <- (Al<=0.2, K<=0, Mg<=1.5, Si<=1.1, Type<=0) [RHS<=1.5]` | #24, #108, #110 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #363 `Na <- (Ca<=1, K<=0, Mg<=0.8, Type<=0) [RHS<=1.5]` | #25, #96, #98 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #375 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1.1, Type<=1) [RHS<=1.5]` | #26, #376 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #311 `Na <- (Al<=0.1, Ca<=0, K<=0.1, Type<=0) [RHS<=1.5]` | #27, #195 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #213 `Na <- (Al<=0.1, K<=0, Si<=1.1, Type<=1) [RHS<=1.5]` | #28, #196, #197, #382 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #360 `Na <- (Ca<=0, K<=0.2, Mg<=1.5, Type<=0) [RHS<=1.5]` | #35, #59, #91, #97, #125, #191 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #147 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.7) [RHS<=1.5]` | #36, #88, #89, #94, #146, #308, #364 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #44 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8, Type<=0) [RHS<=1.5]` | #39, #43 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #167 `Na <- (Al<=0.9, Ca<=1, ID<=15, Mg<=0.3, Si<=0.7) [RHS<=1.5]` | #40, #42, #136, #138, #140, #170, #177, #199 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #137, #264, #266 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #154 `Na <- (Al<=0.3, Ca<=0, ID<=15, Mg<=1.3, Si<=1.1) [RHS<=1.5]` | #45, #48, #50, #143, #144, #156, #171, #181, #246, #262, #263, #271, #275, #279, #280, #283, #288, #289 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #46, #173, #178, #256, #258, #259, #273, #285, #286 | condizione ridondante × 9 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #51, #141, #276 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #104, #373 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #53 `Na <- (ID<=1, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #105, #352 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #222 `Na <- (ID<=1, K<=0, Si<=1.1) [RHS<=1.5]` | #55, #83, #300 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #302 `Na <- (Al<=0.9, Ca<=0, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #56, #62, #106, #109, #304, #305, #307, #309 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #57 `Na <- (Al<=0.3, Ca<=0, Mg<=1, Si<=1, Type<=1) [RHS<=1.5]` | #187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #208 `Na <- (Al<=0.9, Ca<=0, Mg<=0.4, Si<=0.2) [RHS<=1.5]` | #58, #60, #107, #232, #303 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #320 `Na <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #61 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #65 `Na <- (Al<=0.3, Ca<=0, Mg<=0.8, Si<=0.7, Type<=3) [RHS<=1.5]` | #66, #67, #189 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #68 `Na <- (Al<=0.3, Ca<=2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #71, #114, #115 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #188 `Na <- (Ba<=0, Ca<=0, K<=0.3, Mg<=0.2, Type<=1) [RHS<=1.5]` | #75, #85, #121, #123, #124, #130 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #233 `Na <- (Ca<=0, Mg<=0.3, Si<=0.6, Type<=0) [RHS<=1.5]` | #76, #78, #81, #92, #116, #128, #235 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #87 `Na <- (Ca<=2, K<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.5]` | #231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #99 `Na <- (Al<=0.7, ID<=7, K<=0.7, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #372 `Na <- (ID<=15, Mg<=1.3, Si<=0.2, Type<=0) [RHS<=1.5]` | #100, #102, #265, #267 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #334 `Na <- (Al<=0.9, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1.5]` | #101, #166 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #348 `Na <- (Al<=0.7, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #103, #131, #329, #358, #370 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #113 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #133, #135, #152, #162, #277 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #169 `Na <- (Al<=0.2, Ca<=2, ID<=15, Mg<=0.2, Si<=0.9) [RHS<=1.5]` | #134 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #139, #172, #176, #203, #257, #272 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #148 `Na <- (Ca<=1, Fe<=0, ID<=4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #228 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #151, #274, #284 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #157 `Na <- (Al<=0.4, Ca<=1, ID<=15, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #160 `Na <- (Al<=0.3, Ca<=2, ID<=13, Mg<=0.7, Si<=0.4) [RHS<=1.5]` | #159, #161 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #204, #245, #247, #249, #250 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #164 `Na <- (Al<=0.7, Ca<=2, ID<=12, Mg<=0.4, Si<=0.6) [RHS<=1.5]` | #165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #330 `Na <- (Ca<=1, ID<=14, Mg<=0, Si<=1) [RHS<=1.5]` | #168, #175, #253 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #254 `Na <- (Ca<=1, ID<=15, K<=0.9, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #183, #200, #248 | sbilanciata × 3 |
| RHS=Na, soglia 1.5 | #218 `Na <- (ID<=7, K<=0.5, Si<=0.1) [RHS<=1.5]` | #185, #292 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #209 `Na <- (Al<=0.7, Ca<=0, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #301, #361 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #212 `Na <- (Al<=0, K<=0, Si<=1.4, Type<=1) [RHS<=1.5]` | #312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #353 `Na <- (Al<=0.9, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.5]` | #214, #242, #243, #291 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #217 `Na <- (Al<=0.3, K<=0, Si<=0) [RHS<=1.5]` | #298 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #221 `Na <- (ID<=3, K<=0, Si<=0.3) [RHS<=1.5]` | #355 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #225 `Na <- (Al<=0.9, Ca<=0, Fe<=0, ID<=15, Mg<=1.3, Si<=0.9) [RHS<=1.5]` | #229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #236 `Na <- (Al<=0, Ca<=3, Mg<=0.1, Type<=1) [RHS<=1.5]` | #237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #356 `Na <- (Al<=0.9, ID<=11, K<=0.2, Si<=0.1) [RHS<=1.5]` | #241, #340 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #278 `Na <- (Al<=0.4, Ca<=1, ID<=15, K<=0.5, Mg<=0.7, Si<=0.7) [RHS<=1.5]` | #269, #270 | sbilanciata × 2 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #339 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #297 `Na <- (Al<=0, Ca<=3, K<=0.4, Si<=0.1) [RHS<=1.5]` | #369 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #336 `Na <- (Al<=0.4, ID<=11, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #365 `Na <- (Al<=0.7, Ca<=0, Fe<=0, Mg<=1, Si<=0.6, Type<=3) [RHS<=1.5]` | #367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #387 `Na <- (Al<=0.4, Ca<=0, ID<=15, K<=0.3, Mg<=0.5) [RHS<=1.4]` | #384, #389, #399, #412, #413, #416, #417, #420, #450, #452, #457, #478, #484, #491, #497, #498, #501, #504, #638, #677, #678 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1.4 | #641 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=1.4]` | #385, #432, #553, #610, #674 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #571 `Na <- (Ca<=0, ID<=2, K<=0.1) [RHS<=1.4]` | #388, #390, #391, #392, #400, #403, #428, #458, #462, #499, #502, #503, #508, #509, #637, #639, #640, #676, #679 | condizione ridondante × 19 |
| RHS=Na, soglia 1.4 | #472 `Na <- (Al<=0, ID<=4, Si<=1.1) [RHS<=1.4]` | #393, #396, #418, #422, #549, #621, #626, #628, #630, #653, #654, #681, #683 | condizione ridondante × 13 |
| RHS=Na, soglia 1.4 | #651 `Na <- (Al<=0.1, Ca<=0, ID<=13, Mg<=0.7) [RHS<=1.4]` | #394, #395, #401, #406, #419, #423, #424, #482, #489, #500, #521, #522, #616, #620, #652, #655 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #541 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=1.1) [RHS<=1.4]` | #397, #483, #520 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #405 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0, Type<=3) [RHS<=1.4]` | #398, #692 | sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #446 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.4]` | #407, #409, #410, #414, #448, #449, #477, #487, #488, #496 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Na, soglia 1.4 | #603 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.8) [RHS<=1.4]` | #408, #415, #447, #561, #563, #612, #622 | condizione ridondante × 7 |
| RHS=Na, soglia 1.4 | #453 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=0.2, Si<=0.8) [RHS<=1.4]` | #411, #451 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #625 `Na <- (Al<=0, ID<=13, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #425, #548, #556, #627, #629, #656, #657, #682 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.4 | #661 `Na <- (Al<=0.1, Ca<=2, ID<=13, K<=0) [RHS<=1.4]` | #427 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #510 `Na <- (Ca<=1, ID<=13, K<=0, Mg<=1.5) [RHS<=1.4]` | #429, #443, #445, #463, #507, #550, #552 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #611 `Na <- (Ca<=1, K<=0, Mg<=0) [RHS<=1.4]` | #430, #573, #670 | condizione ridondante × 3 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #433, #434, #436, #437, #470, #644 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #481 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.3, Mg<=0.3, Si<=1) [RHS<=1.4]` | #439, #475, #480 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #495 `Na <- (Al<=0.5, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #440, #476 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #474 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #442, #492, #494 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #555 `Na <- (Al<=0.8, ID<=15, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #444, #455, #460 | sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #461 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #454, #542, #554 | sbilanciata × 3 |
| RHS=Na, soglia 1.4 | #464 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Si<=1, Type<=0) [RHS<=1.4]` | #465, #466 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #570 `Na <- (Al<=0, Ca<=5, Si<=0.4, Type<=1) [RHS<=1.4]` | #468, #600, #601, #665, #666, #694 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #471 `Na <- (Al<=0, ID<=15, Si<=0.4) [RHS<=1.4]` | #473, #526, #636, #642, #684 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #479, #547, #568, #618, #680 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #545 `Na <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.4, Si<=0.2) [RHS<=1.4]` | #485, #543, #569 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #544 `Na <- (Al<=0.8, ID<=15, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=1.4]` | #490 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #514, #575, #581, #690, #696 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #513 `Na <- (Ca<=1, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #515 `Na <- (Ca<=0, K<=0.3, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #517, #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #523 `Na <- (ID<=15, Mg<=1.3, Si<=0) [RHS<=1.4]` | #567, #588, #671 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #672 `Na <- (Ca<=1, K<=0, Si<=0.1) [RHS<=1.4]` | #524, #663, #664, #699 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #614 `Na <- (Al<=0.5, Ca<=2, ID<=10, Mg<=0, Si<=1) [RHS<=1.4]` | #528, #584 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #532 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #576 `Na <- (Al<=0.5, Ca<=0, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #533, #539, #579, #582 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #551 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=0.2, Si<=1.1) [RHS<=1.4]` | #688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #560 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=0.6) [RHS<=1.4]` | #624 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #613 `Na <- (Ca<=2, ID<=11, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.4]` | #562 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #572 `Na <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #574, #578 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #580 `Na <- (Al<=0.1, Ca<=0, K<=0.5, Mg<=1.3, Si<=0.7) [RHS<=1.4]` | #662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #689, #700 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #599 `Na <- (Al<=0, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=1.4]` | #686 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #633 `Na <- (Al<=0.1, ID<=12, Mg<=0.4, Si<=1) [RHS<=1.4]` | #617, #634, #635 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #619 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #673 `Na <- (Al<=0.1, K<=0, Si<=0.8, Type<=1) [RHS<=1.4]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #707 `Na <- (ID<=8, Si<=0) [RHS<=1.3]` | #732, #797, #799, #856, #874, #909, #930, #990, #996 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #974 `Na <- (Al<=0.1, ID<=5, K<=0, Si<=1.5) [RHS<=1.3]` | #709, #846 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #828 `Na <- (Al<=0.2, ID<=8, K<=0, Mg<=1.5, Si<=0.9) [RHS<=1.3]` | #710, #833 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #727 `Na <- (Al<=0, Ca<=4, Mg<=0, Type<=0) [RHS<=1.3]` | #711, #728, #873 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #864 `Na <- (Ca<=0, ID<=2, K<=0.1, Si<=1.1) [RHS<=1.3]` | #714, #715, #716, #717, #740, #751, #756, #767, #768, #769, #772, #777, #781, #948 | condizione ridondante × 14 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #718, #770 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #719 `Na <- (Ca<=2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #739 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=1.5, Si<=0.8) [RHS<=1.3]` | #720, #721, #722, #737, #749, #750 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Na, soglia 1.3 | #743 `Na <- (Ca<=1, ID<=15, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #723, #784, #787 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #922 `Na <- (Ca<=1, ID<=10, Mg<=0, Si<=1) [RHS<=1.3]` | #724, #753, #947 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #733 `Na <- (Al<=0, Si<=0.3, Type<=1) [RHS<=1.3]` | #955 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #736, #745, #747, #801, #832 | condizione ridondante × 5 |
| RHS=Na, soglia 1.3 | #836 `Na <- (Al<=0.7, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #738, #845 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #744, #849 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #842 `Na <- (Al<=0.7, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #748, #844 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #795 `Na <- (Ca<=2, K<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=1.3]` | #754, #888 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #757 `Na <- (Al<=0.1, Ca<=0, Mg<=1.3, Si<=0.9, Type<=0) [RHS<=1.3]` | #758, #760 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #859 `Na <- (Al<=0.1, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1.3]` | #759, #762, #764, #805, #806, #811, #879, #897, #958, #963, #985 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #914 `Na <- (Al<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=1.3]` | #761, #920, #1021 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #941 `Na <- (Al<=0.4, Ca<=2, ID<=14, Mg<=0, Si<=1) [RHS<=1.3]` | #763, #774, #809, #851, #942, #943, #945 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #776, #780 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #779, #825, #835, #869, #939, #1004 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #785, #800, #839, #848, #870 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #841 `Na <- (Al<=0.2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #786 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #789 `Na <- (Ca<=0, K<=0.2, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #889, #901, #1015, #1029, #1039 | condizione ridondante × 6 |
| RHS=Na, soglia 1.3 | #875 `Na <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #792 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #908 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1.3]` | #793 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #798 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=3) [RHS<=1.3]` | #853, #961, #968, #1018 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1006 `Na <- (Al<=0, K<=0.1, Mg<=1.3, Si<=1.2, Type<=1) [RHS<=1.3]` | #802, #1007, #1026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #907 `Na <- (Ca<=0, K<=0.2, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #803, #807, #816, #876, #878, #887, #892, #893, #894, #899 | condizione ridondante × 10 |
| RHS=Na, soglia 1.3 | #877 `Na <- (Al<=0.5, Ca<=0, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #804, #886, #890 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #818, #819 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #822 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Mg<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #812, #823 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #813 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #815, #817 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #1010 `Na <- (Al<=0.2, K<=0.3, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=1.3]` | #820 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #824 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #867 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #826 `Na <- (Al<=0.1, ID<=15, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #829 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Si<=1.1) [RHS<=1.3]` | #1012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #830 `Na <- (Al<=0.2, ID<=15, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #831 `Na <- (Al<=0.8, ID<=5, K<=0, Mg<=0.3, Si<=0.6) [RHS<=1.3]` | #850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #921 `Na <- (Ca<=1, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #847 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #954 `Na <- (Al<=0.8, ID<=11, Mg<=0, Si<=0.3) [RHS<=1.3]` | #852, #938, #979, #980, #1005 | condizione ridondante × 5 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #858 `Na <- (Al<=0.1, Ca<=0, K<=0.4, Si<=0.2) [RHS<=1.3]` | #880, #881, #984 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #959 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #925 `Na <- (Al<=0.1, K<=0, Mg<=1, Si<=0.7) [RHS<=1.3]` | #863, #971 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #865 `Na <- (Al<=0, ID<=5, K<=0.3, Mg<=1.5, Si<=1.1, Type<=1) [RHS<=1.3]` | #866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #882 `Na <- (Al<=0.4, Ca<=1, K<=0, Mg<=1.3, Si<=0.7) [RHS<=1.3]` | #1030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #950 `Na <- (Al<=0.5, ID<=15, Mg<=0, Si<=0.3) [RHS<=1.3]` | #885, #916, #1035 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #969 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1, Type<=4) [RHS<=1.3]` | #903, #904, #967, #970, #1002, #1016, #1019 | sbilanciata × 7 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #1009, #1020, #1025 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #927 `Na <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1.3]` | #962, #991 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #928 `Na <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1.3]` | #935, #988 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #932 `Na <- (Al<=0.1, K<=0, Mg<=0, Si<=0.9) [RHS<=1.3]` | #1038 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #936 `Na <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1.3]` | #1017 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #952 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.3) [RHS<=1.3]` | #946 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #957 `Na <- (Al<=0.1, Ca<=4, K<=0, Si<=0.8, Type<=1) [RHS<=1.3]` | #1023, #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #975 `Na <- (Al<=0.1, ID<=15, K<=0, Si<=1.1) [RHS<=1.3]` | #989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #992 `Na <- (Al<=0.1, K<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #1011, #1028 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #1008 `Na <- (Al<=0, K<=0.2, Mg<=1.5, Si<=1.2, Type<=0) [RHS<=1.3]` | #1032, #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #1036 `Na <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #1022, #1031 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1301 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #1043, #1089 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1044 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #1083, #1230, #1265 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #1045 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #1080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1046 `Na <- (Ba<=2, ID<=2, Mg<=0, Si<=0.4) [RHS<=1.2]` | #1082, #1232, #1262 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1122 `Na <- (Al<=0, ID<=3, Si<=1.5) [RHS<=1.2]` | #1050, #1052, #1053, #1057, #1058, #1066, #1067, #1068, #1154, #1155, #1160, #1161, #1189, #1271, #1289, #1292, #1305 | condizione ridondante × 17 |
| RHS=Na, soglia 1.2 | #1284 `Na <- (Al<=0, Ca<=2, ID<=15, K<=0) [RHS<=1.2]` | #1051, #1056, #1242 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1131 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #1060, #1061, #1070, #1071, #1146, #1149, #1165 | condizione ridondante × 7 |
| RHS=Na, soglia 1.2 | #1198 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #1062, #1063, #1094, #1125, #1126, #1152, #1205, #1207, #1352 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064, #1101 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1225 `Na <- (Ca<=1, ID<=3, Mg<=0, Si<=1) [RHS<=1.2]` | #1065, #1174, #1214, #1248, #1258 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1069, #1106, #1244, #1245, #1257, #1344, #1356 | condizione ridondante × 7 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1130, #1147, #1166, #1293 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1183 `Na <- (Ca<=2, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1073, #1098, #1156, #1298 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1184 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #1074, #1104, #1157, #1312 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1091, #1306, #1332 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1185, #1307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1078 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #1186, #1310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1140 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #1079 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1081 `Na <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #1132, #1170 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1085, #1088, #1118, #1119, #1330, #1331 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1087 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1304 `Na <- (Al<=0.2, ID<=3, K<=0, Si<=0.9) [RHS<=1.2]` | #1090, #1159, #1188, #1285 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1093 `Na <- (Ca<=1, ID<=9, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #1124 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1096 `Na <- (Ca<=0, ID<=3, K<=0.4, Mg<=0.1, Si<=1) [RHS<=1.2]` | #1102, #1129 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1182 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1099, #1254 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1168 `Na <- (Al<=0.7, ID<=15, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=1.2]` | #1105, #1148 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1107 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1218 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #1111, #1249, #1255, #1266 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1121 `Na <- (Al<=0, ID<=15, Si<=0.3) [RHS<=1.2]` | #1163, #1297 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1162 `Na <- (Al<=0.2, ID<=3, K<=0.4, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1127, #1128 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1134 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.5) [RHS<=1.2]` | #1145, #1164 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1142 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #1136, #1318, #1320, #1353 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1143 `Na <- (Ca<=4, K<=0, Si<=0, Type<=1) [RHS<=1.2]` | #1200, #1201, #1210, #1215, #1236, #1319, #1354 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1144 `Na <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.2]` | #1169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1171 `Na <- (Al<=0, Ca<=4, ID<=3) [RHS<=1.2]` | #1190, #1274, #1283, #1300, #1342 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1173, #1213, #1243, #1260, #1261, #1275, #1343 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1176 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #1234, #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1181 `Na <- (Ca<=1, ID<=15, K<=0, Si<=0.1) [RHS<=1.2]` | #1338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1276 `Na <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1191, #1345 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1192 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #1220, #1224, #1317, #1333, #1355 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1202 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #1212, #1233 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1208 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #1235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1219 `Na <- (Al<=0.4, Mg<=0, Si<=0.2, Type<=0) [RHS<=1.2]` | #1267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1223 `Na <- (Al<=0.1, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.2]` | #1270, #1272 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1241 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #1337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1349 `Na <- (Al<=0, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #1347, #1350, #1351 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1410 `Na <- (ID<=11, K<=0.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #1357, #1414 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1406 `Na <- (ID<=15, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1358, #1423, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 7 |
| RHS=Na, soglia 1.1 | #1359 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1360 `Na <- (Al<=0.5, ID<=15, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1450 `Na <- (Al<=0.1, ID<=1, K<=0, Si<=1.5) [RHS<=1.1]` | #1362, #1453 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1442 `Na <- (Al<=0.5, ID<=14, K<=0.1, Si<=0.1) [RHS<=1.1]` | #1363, #1421, #1422, #1459 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1381 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #1364, #1407, #1443, #1454 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1427 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #1368, #1375, #1376, #1379, #1382, #1386, #1392, #1402, #1456, #1458, #1472 | condizione ridondante × 11 |
| RHS=Na, soglia 1.1 | #1369 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1371 `Na <- (Ca<=1, ID<=14, K<=0, Si<=0.1) [RHS<=1.1]` | #1411, #1444 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1374 `Na <- (ID<=5, Si<=0) [RHS<=1.1]` | #1385, #1393, #1397, #1398, #1426, #1430, #1431, #1465, #1480, #1482, #1483 | condizione ridondante × 11 |
| RHS=Na, soglia 1.1 | #1380 `Na <- (ID<=15, K<=0.4, Si<=0) [RHS<=1.1]` | #1391, #1435, #1445, #1478 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1429, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1474 `Na <- (Al<=0.4, K<=0.2, Si<=0, Type<=0) [RHS<=1.1]` | #1415 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1425 `Na <- (ID<=1, K<=0, Mg<=0, Si<=1.1) [RHS<=1.1]` | #1469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1432 `Na <- (Al<=0.2, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.1]` | #1441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1436 `Na <- (Al<=0.3, Ca<=3, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1437, #1440, #1484, #1485, #1486 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1446 `Na <- (Al<=0.4, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.1]` | #1447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1449 `Na <- (Al<=0.3, ID<=11, K<=0.4, Si<=0.1) [RHS<=1.1]` | #1451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1535 `Na <- (Al<=0.2, ID<=14, K<=0.1, Si<=0.1) [RHS<=1]` | #1490, #1518, #1520 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1491 `Na <- (Al<=0.7, ID<=15, K<=0, Mg<=0.2, Si<=0.1) [RHS<=1]` | #1497, #1531, #1533 | sbilanciata × 3 |
| RHS=Na, soglia 1 | #1505 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #1494, #1512, #1525, #1529, #1530, #1536, #1539, #1542 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1508 `Na <- (K<=0, Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #1495, #1547 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #1534 `Na <- (Al<=0.5, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1499, #1521 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1500 | condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1501 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #1502, #1514, #1522, #1538, #1541 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1504 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #1511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #1507 `Na <- (Al<=0.3, Ba<=0, K<=0, Si<=0.1, Type<=0) [RHS<=1]` | #1515 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1555 `Na <- (Al<=0.2, ID<=14, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1558, #1564, #1611, #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #1556 `Na <- (Al<=0.7, ID<=7, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.9]` | #1560, #1584, #1585 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.9 | #1578 `Na <- (Al<=0.1, ID<=14, Mg<=1.3, Si<=0.1) [RHS<=0.9]` | #1559, #1572, #1592, #1594 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1568, #1590, #1591, #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #1565 `Na <- (ID<=4, K<=0.2, Si<=0) [RHS<=0.9]` | #1576, #1588, #1589, #1595 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #1579 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1569, #1608 | condizione ridondante × 2 |
| RHS=Na, soglia 0.8 | #1651 `Na <- (Al<=0.1, ID<=5, Si<=0.1) [RHS<=0.8]` | #1618, #1619 | condizione ridondante × 2 |
| RHS=Na, soglia 0.8 | #1621 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #1631, #1646 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.8 | #1625 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #1656, #1660 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1627 `Na <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.8]` | #1639, #1652, #1659 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #1663 `Na <- (Al<=0.4, ID<=15, K<=0, Mg<=1.5, Si<=0) [RHS<=0.7]` | #1664, #1697 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.7 | #1689 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #1670, #1679 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #1721 `Na <- (ID<=7, K<=0, Si<=0) [RHS<=0.6]` | #1703, #1704, #1708, #1709, #1712, #1734, #1745, #1747 | condizione ridondante × 8 |
| RHS=Na, soglia 0.6 | #1710 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=1.5, Si<=0.1) [RHS<=0.6]` | #1711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #1744 `Na <- (Al<=0.1, ID<=4, K<=0, Si<=0.1) [RHS<=0.6]` | #1717, #1718 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #1719 `Na <- (Ca<=2, ID<=2, K<=0, Si<=0.1) [RHS<=0.6]` | #1726, #1746 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #1756 `Na <- (Al<=0.1, ID<=15, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #1758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.5 | #1766 `Na <- (Al<=0.1, ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=0.5]` | #1769 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2039 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.7) [RHS<=1.5]` | #1829, #1860, #2052, #2127 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1905 `Mg <- (Al<=0.2, Ca<=2, Na<=0, Si<=0.4) [RHS<=1.5]` | #1831, #1833, #1834, #1906, #1960, #1961, #1969, #1989, #1992 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1832 `Mg <- (Al<=0, Ba<=0, Ca<=1, Na<=1.5, Si<=1.1, Type<=3) [RHS<=1.5]` | #2095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1973 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1835, #1999 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1848 `Mg <- (Al<=0, K<=0, Na<=0.9, Type<=2) [RHS<=1.5]` | #1838, #2026, #2033, #2036, #2074, #2099 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1840, #1873, #1879, #1967, #2075 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1916 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1843, #1859, #1914, #2009, #2012, #2100 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1845 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1946, #1947, #1957, #2077, #2078, #2083, #2085, #2089, #2090, #2096 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1855 `Mg <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #2004 `Mg <- (Al<=0.4, ID<=2, K<=0) [RHS<=1.5]` | #1858, #2047, #2119, #2123 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1885 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Si<=0.1) [RHS<=1.5]` | #2025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1890 `Mg <- (Al<=0.3, Ba<=0, ID<=4, K<=0.1, Na<=1, Si<=0.2) [RHS<=1.5]` | #1893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1897 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.5]` | #1959 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1952, #1972, #1994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1899, #1958, #1966, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1900 `Mg <- (Al<=0.8, Ca<=1, Na<=0.4, Si<=0) [RHS<=1.5]` | #1901, #2000 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2019 `Mg <- (Al<=0.6, Ca<=1, ID<=12, Si<=0) [RHS<=1.5]` | #1909, #1910, #1911, #1912, #1945, #2020, #2104 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1918 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.5, Si<=1) [RHS<=1.5]` | #1929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1919 `Mg <- (Al<=0.8, Ca<=1, ID<=13, Na<=0.8, Si<=0) [RHS<=1.5]` | #2098 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1927 `Mg <- (Al<=0.6, Ca<=1, ID<=6, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #2024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1928 `Mg <- (Al<=0.3, Ca<=1, ID<=11, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1943 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #1930, #2017, #2045, #2062 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1932 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #2101, #2116 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #2113 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1953 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=1.1, Si<=0) [RHS<=1.5]` | #2086, #2138 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1984 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.2, Type<=4) [RHS<=1.5]` | #1954, #1956, #1974, #2058 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1955 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1, Si<=0) [RHS<=1.5]` | #2087 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1965 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=1.5) [RHS<=1.5]` | #2030, #2082, #2088 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1970 `Mg <- (Al<=0.1, Ca<=2, K<=0, Na<=1, Si<=0.1) [RHS<=1.5]` | #2135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1996 `Mg <- (Al<=0.1, Ca<=3, Na<=0, Si<=1.5, Type<=2) [RHS<=1.5]` | #2107, #2142, #2143 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2014 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #2013, #2016, #2069, #2070 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2021 `Mg <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Na<=0.5, Si<=0) [RHS<=1.5]` | #2139, #2146 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2040 `Mg <- (Al<=0, ID<=10, K<=0.1, Na<=1.1) [RHS<=1.5]` | #2060 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2046 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #2063, #2064 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2109 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=3) [RHS<=1.5]` | #2137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2252 `Mg <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1, Si<=0.8) [RHS<=1.4]` | #2148, #2177, #2284 | sbilanciata × 3 |
| RHS=Mg, soglia 1.4 | #2270 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Si<=0, Type<=0) [RHS<=1.4]` | #2149 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2150 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1.3, Si<=0, Type<=3) [RHS<=1.4]` | #2263, #2265 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2194, #2212 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2161 `Mg <- (Al<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.4]` | #2154, #2165, #2180, #2181, #2190, #2213, #2226, #2234, #2243, #2247, #2255, #2257, #2282, #2286, #2287 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.4 | #2202 `Mg <- (Al<=0, Na<=0.2, Si<=0.3, Type<=1) [RHS<=1.4]` | #2155, #2214 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.4 | #2232 `Mg <- (Al<=0.5, Ca<=1, ID<=12, Si<=0) [RHS<=1.4]` | #2156, #2268, #2272 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2159 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #2196, #2200 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2279 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.5) [RHS<=1.4]` | #2166 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2280 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Si<=0.8) [RHS<=1.4]` | #2167, #2168, #2244 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2188 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2275 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.4]` | #2199 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2216 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2261 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2393, #2496, #2535, #2551 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2358 `Mg <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0) [RHS<=1.3]` | #2300, #2434, #2435, #2465, #2540 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.3 | #2301 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=1.3, Si<=0, Type<=3) [RHS<=1.3]` | #2513 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2626 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, K<=0.4, Si<=0) [RHS<=1.3]` | #2302, #2514, #2516 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2600 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.4, Type<=3) [RHS<=1.3]` | #2304, #2562, #2564, #2571, #2573, #2627 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2352 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0) [RHS<=1.3]` | #2305, #2409, #2436, #2568, #2572 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.3 | #2348 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=0.5) [RHS<=1.3]` | #2307, #2308, #2309, #2356, #2357, #2366, #2406, #2411, #2420, #2422, #2458, #2459, #2463, #2470, #2472, #2478 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2444, #2538, #2541 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2323 `Mg <- (Ca<=1, K<=0.2, Na<=0.1, Si<=0) [RHS<=1.3]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2503 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Type<=0) [RHS<=1.3]` | #2330, #2611 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2334 `Mg <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.3, Type<=1) [RHS<=1.3]` | #2340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2527 `Mg <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2336, #2339, #2545 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2528 `Mg <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1.3]` | #2338, #2597 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2425 `Mg <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1.3]` | #2343, #2371 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2353 `Mg <- (Al<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2370, #2437, #2461 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2354 `Mg <- (Al<=0, Ca<=1, Na<=0.4, Si<=0.5) [RHS<=1.3]` | #2410 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378, #2384, #2398 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2385 `Mg <- (Al<=0.4, Ca<=1, ID<=4, Na<=0.4, Si<=1) [RHS<=1.3]` | #2389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2390 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=1.3]` | #2590 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2396, #2479, #2485, #2493, #2557 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2486, #2507 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2405 `Mg <- (Al<=0, Ba<=1, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=1.3]` | #2560, #2567 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2407 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.3]` | #2414, #2575 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2428, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2438 `Mg <- (Al<=0, Ca<=1, K<=0.4, Na<=0.4, Si<=1.1) [RHS<=1.3]` | #2462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2530 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2446, #2500 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2615 `Mg <- (Ca<=4, Fe<=0, ID<=1, Na<=0.9) [RHS<=1.3]` | #2455, #2536 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2480, #2612 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2481 `Mg <- (Al<=0.1, Ca<=4, ID<=3, Na<=0.4) [RHS<=1.3]` | #2494, #2534, #2552 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2488 `Mg <- (Al<=0.3, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1.3]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2632 `Mg <- (Al<=0.5, Ba<=0, Ca<=1, ID<=15, K<=0.4, Si<=0) [RHS<=1.2]` | #2654, #2746 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2636 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=1.3, Si<=0, Type<=2) [RHS<=1.2]` | #2692, #2714 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2648 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #2637, #2708, #2719 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2656 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #2642, #2643, #2644, #2645, #2657, #2659, #2660, #2661, #2662, #2677, #2720, #2723, #2725, #2726, #2727, #2730, #2734, #2735, #2736, #2737, #2739, #2744 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.2 | #2681 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #2702, #2710 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #2700 `Mg <- (Al<=0.8, Ca<=1, K<=0.2, Na<=0.4, Si<=0, Type<=2) [RHS<=1.2]` | #2701, #2706 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.1 | #2882 `Mg <- (ID<=13, Na<=0.2, Si<=0) [RHS<=1.1]` | #2756, #2774, #2810 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #2768 `Mg <- (Al<=0.9, Ca<=2, ID<=2, Na<=0.7, Si<=0.5) [RHS<=1.1]` | #2850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2809 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2772, #2804 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2775, #2883 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2782 `Mg <- (Al<=0.5, Ba<=0, Ca<=1, ID<=15, Na<=1.5, Si<=0) [RHS<=1.1]` | #2865, #2866 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2880 `Mg <- (ID<=2, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #2805, #2807 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #2812 `Mg <- (Al<=0.6, Ca<=4, ID<=2, Na<=0.2) [RHS<=1.1]` | #2815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2885 `Mg <- (Al<=0.1, ID<=2, Na<=0.7) [RHS<=1]` | #2914 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2886 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #2989 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2966 `Mg <- (Al<=0.8, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=1]` | #2888, #2891, #3063 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #3021 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #2910, #3017, #3054 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2933, #2978, #2994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #3100 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #2972 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2975 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #3020, #3093 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #2981, #2993, #3055 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #2979 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.7) [RHS<=1]` | #3019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #2980 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #3015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2995 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3091 `Mg <- (ID<=2, K<=0.1, Na<=0.2) [RHS<=1]` | #3016 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #3058 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #3108 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3404 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3149, #3154, #3408 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3348 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #3150 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3152 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #3155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3322 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #3168, #3234 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3169 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3240 `Mg <- (Al<=0.3, Ca<=2, ID<=15, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3171, #3311, #3314 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #3334 `Mg <- (Al<=0, Ca<=1, ID<=14, Si<=0.5) [RHS<=0.9]` | #3210, #3230, #3403, #3406, #3407 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #3336 `Mg <- (Al<=0.5, Ca<=1, ID<=8, Si<=0) [RHS<=0.9]` | #3215, #3224, #3253, #3257, #3337, #3392, #3401, #3454, #3455, #3457, #3472, #3503, #3504 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3246 `Mg <- (Ca<=1, ID<=15, Na<=0.3, Si<=0) [RHS<=0.9]` | #3218, #3229 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3221 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #3222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3225 `Mg <- (Al<=0.8, Ca<=1, ID<=13, Na<=0.6, Si<=0) [RHS<=0.9]` | #3226, #3231, #3458 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3243 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3228, #3236, #3244 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3237, #3238, #3459, #3460 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #3239 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3242 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3328 `Mg <- (Ca<=1, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #3331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3508 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #3525, #3526, #3528, #3552, #3560, #3561, #3566, #3579, #3580, #3584, #3679, #3716, #3721 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.8 | #3576 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #3530 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3557, #3745 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3674 `Mg <- (ID<=1, K<=0.3, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3591, #3680, #3717 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.8 | #3651 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3647, #3656, #3741, #3743 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3650 `Mg <- (Ca<=1, Na<=0.1, Si<=0, Type<=0) [RHS<=0.8]` | #3712, #3727, #3730, #3732 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3761, #3869 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3811, #3817, #3900, #3901, #3904, #3905 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3849 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #3895, #3898 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.7 | #3885 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #3887, #3908 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #4225 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #4061 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #4143 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #4062, #4091, #4113, #4121, #4122, #4125, #4126, #4127, #4192, #4200, #4203, #4211 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4063, #4124, #4174, #4180, #4193, #4221 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.5 | #4218 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #4112, #4123, #4229 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4298 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4264, #4299 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #4271 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #4292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4313 `Mg <- (Ca<=2, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #4375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4380 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4339 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=0.3]` | #4354, #4395 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4341 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4415 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4399 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #4381 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4416 `Mg <- (Al<=0.5, Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #4417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4484 `Mg <- (Ba<=0, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #4443, #4471, #4472 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4657, #4674, #4690, #4692, #4709, #4721, #4737, #4764, #4771, #4785, #4786, #4788, #4791, #4821 | condizione ridondante × 15 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4650, #4659, #4686, #4710, #4724, #4765, #4766, #4790, #4823, #4825 | condizione ridondante × 10 |
| RHS=Al, soglia 1.5 | #4754 `Al <- (ID<=7, Mg<=1.5, Si<=1.4) [RHS<=1.5]` | #4595, #4597, #4598, #4621, #4622, #4697, #4711, #4716, #4740, #4753, #4756, #4797, #4798 | condizione ridondante × 13 |
| RHS=Al, soglia 1.5 | #4675 `Al <- (Ca<=1, ID<=14, Si<=1) [RHS<=1.5]` | #4596, #4599, #4628, #4783, #4799 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4655 `Al <- (Ca<=3, ID<=2, Mg<=0.8) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4687, #4715, #4767, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4701, #4712, #4742, #4751, #4773, #4789 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4603, #4713, #4714 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4680, #4719, #4729, #4731, #4732, #4734, #4736, #4747, #4748, #4749, #4813 | condizione ridondante × 11 |
| RHS=Al, soglia 1.5 | #4665 `Al <- (Ba<=1, ID<=15, Na<=0) [RHS<=1.5]` | #4607 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4792 `Al <- (Ba<=0, Ca<=1, Na<=0.3, Si<=0.8) [RHS<=1.5]` | #4608, #4636, #4637 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4610 `Al <- (Ba<=0, Ca<=5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4678, #4694 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4611 `Al <- (Ba<=0, Ca<=0, Na<=0.7, Type<=3) [RHS<=1.5]` | #4632, #4670, #4794, #4828 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4777 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1.5]` | #4612 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4613, #4728 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4614, #4620, #4720, #4726, #4803 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4615, #4667 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4664, #4688 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4626 `Al <- (Ba<=0, Ca<=3, ID<=7, Mg<=1.5) [RHS<=1.5]` | #4618, #4624, #4695, #4752, #4755, #4816 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4619 `Al <- (Ba<=0, Ca<=0, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #4633, #4635, #4671, #4704, #4725, #4808, #4809 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.5 | #4683 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4623, #4682, #4730, #4814 | sbilanciata × 4 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4654, #4738, #4782 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4627 `Al <- (Ba<=0, ID<=8, Si<=1) [RHS<=1.5]` | #4658, #4691, #4722, #4723, #4819 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4812 `Al <- (Ba<=0, Ca<=1, Si<=0.5, Type<=1) [RHS<=1.5]` | #4631, #4702 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4774 `Al <- (Ca<=5, Na<=0.6, Type<=0) [RHS<=1.5]` | #4639, #4641, #4676, #4699, #4727, #4759 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4640 `Al <- (K<=0.4, Na<=1.5, Type<=0) [RHS<=1.5]` | #4741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4693 `Al <- (ID<=15, Si<=1, Type<=0) [RHS<=1.5]` | #4642, #4661, #4735, #4739, #4778 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4824 `Al <- (Ca<=1, ID<=14, Na<=0.7) [RHS<=1.5]` | #4643, #4672, #4684, #4685, #4696, #4770 | condizione ridondante × 6 |
| RHS=Al, soglia 1.5 | #4646 `Al <- (ID<=13, K<=1.5, Na<=0.5, Type<=0) [RHS<=1.5]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4689 `Al <- (Ca<=5, ID<=5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4648, #4649 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4717 `Al <- (Ca<=0, ID<=4) [RHS<=1.5]` | #4651, #4673, #4781 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4784 `Al <- (Ca<=3, ID<=3, K<=1) [RHS<=1.5]` | #4662, #4772 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4663 `Al <- (Ba<=0, Si<=1, Type<=0) [RHS<=1.5]` | #4677, #4761, #4807 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4669 `Al <- (Ca<=0, K<=0.4, Type<=0) [RHS<=1.5]` | #4800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4700 `Al <- (Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.5]` | #4818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4703 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.6, Type<=3) [RHS<=1.5]` | #4705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4706 `Al <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4815 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4780 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4776 `Al <- (Ca<=0, Na<=0.5, Type<=1) [RHS<=1.5]` | #4779 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4796 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #4830 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4831 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.6, Type<=3) [RHS<=1.4]` | #4833 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4874 `Al <- (Ba<=0, Ca<=1, Na<=0.9, Si<=0.2, Type<=3) [RHS<=1.4]` | #4834 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4920, #4929, #4938 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4857 `Al <- (Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #4840, #4841, #4845, #4847, #4859, #4860, #4877, #4905, #4906, #4934 | condizione ridondante × 10 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4842, #4849, #4881, #4895, #4919, #4935, #4937 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.4 | #4890 `Al <- (ID<=15, Mg<=0.2, Na<=0) [RHS<=1.4]` | #4843, #4880, #4899, #4946 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4863 `Al <- (K<=0, Mg<=1.5, Na<=0) [RHS<=1.4]` | #4844, #4921 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4852 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #4846, #4856 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4864 `Al <- (Ca<=2, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4850, #4867, #4902, #4924, #4931 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4904 `Al <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4862, #4878, #4907, #4925, #4926, #4927, #4932 | condizione ridondante × 9 |
| RHS=Al, soglia 1.4 | #4923 `Al <- (Ba<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=1.4]` | #4853, #4913, #4933 | sbilanciata × 3 |
| RHS=Al, soglia 1.4 | #4854 `Al <- (Ba<=0, K<=0.5, Na<=0.2, Si<=0.7) [RHS<=1.4]` | #4912, #4942, #4943 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4941 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4869 `Al <- (Na<=0, Si<=0.3) [RHS<=1.4]` | #4955 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4871, #4909 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944, #4945 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4936 `Al <- (Ca<=3, ID<=13, Na<=0.1) [RHS<=1.4]` | #4896, #4939 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4903 `Al <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.4]` | #4922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4940 `Al <- (Ba<=0, Ca<=1, K<=0, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #4952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5066 `Al <- (Ba<=0, Ca<=0, Si<=0.6, Type<=1) [RHS<=1.3]` | #4958, #4959 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961, #5080 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #5039 `Al <- (Ba<=0, Mg<=0.2, Na<=0) [RHS<=1.3]` | #4963, #4975, #4983, #5063, #5092 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #4991 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=0.3) [RHS<=1.3]` | #4966, #5007, #5042 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #4977 `Al <- (Ca<=2, Mg<=0.6, Na<=0, Type<=4) [RHS<=1.3]` | #4967, #4976, #4987, #4988, #4990, #5013, #5045, #5065, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #4969 `Al <- (Ba<=0, Ca<=1, Fe<=0, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #5043 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5046 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #4974, #5041, #5064 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4993 `Al <- (Ca<=1, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=1.3]` | #4978, #5016, #5031, #5033, #5089 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4979, #4980, #5015, #5018, #5020 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5024, #5030, #5032, #5061 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4985 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.3]` | #5077 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4986 `Al <- (Ca<=0, Mg<=1.5, Na<=0.2) [RHS<=1.3]` | #5027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4992 `Al <- (Ba<=0, Ca<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #5005, #5053, #5056, #5075 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035, #5070 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #5082 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #5002, #5038, #5062, #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5012 `Al <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #5017, #5090 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5022 `Al <- (ID<=2, Mg<=1, Na<=0.3) [RHS<=1.3]` | #5029, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #5026 `Al <- (Ca<=0, Na<=0.3, Type<=1) [RHS<=1.3]` | #5034, #5037 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5091 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5047 `Al <- (Ba<=0, K<=0.1, Na<=0, Type<=5) [RHS<=1.3]` | #5055, #5078, #5088 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5049 `Al <- (Ca<=1, ID<=15, Si<=0.6, Type<=1) [RHS<=1.3]` | #5057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5131 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #5094, #5155 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5231 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5097 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5099 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5121, #5142, #5146, #5176, #5181, #5187, #5232, #5244, #5250 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5100 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #5120, #5144 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5124, #5125, #5143 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5103, #5105, #5202 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5106, #5130, #5198 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5107 `Al <- (Ca<=1, Mg<=0.7, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5108, #5200 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5110 `Al <- (Ca<=0, Mg<=1.4, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5226 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5205 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #5112, #5172 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5219, #5220 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5158 `Al <- (K<=0.5, Na<=0.2, Si<=0) [RHS<=1.2]` | #5116, #5135, #5159, #5173, #5221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5248 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5123 `Al <- (Ba<=0, Ca<=0, Na<=1.5, Si<=0.6, Type<=1) [RHS<=1.2]` | #5126, #5184 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5174 `Al <- (Na<=0.1, Si<=1.5, Type<=0) [RHS<=1.2]` | #5127, #5199, #5217 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5129, #5134, #5157, #5190, #5238, #5241 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5132 `Al <- (Ba<=1, Ca<=3, ID<=15, Na<=0) [RHS<=1.2]` | #5189, #5204 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5239 `Al <- (Ba<=0, ID<=15, Na<=0.2, Si<=1.5) [RHS<=1.2]` | #5133, #5191 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5160 `Al <- (ID<=15, Si<=0.6, Type<=0) [RHS<=1.2]` | #5137, #5153, #5225, #5229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5185 `Al <- (Ca<=1, ID<=15, K<=0.7, Na<=0.3) [RHS<=1.2]` | #5141, #5154, #5162 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5192, #5193 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5194, #5195, #5209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5234 `Al <- (Ba<=0, Ca<=6, Si<=0.5, Type<=0) [RHS<=1.2]` | #5161, #5233 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5163, #5164, #5188, #5203, #5206, #5208 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5210 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5166 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5247 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.6, Si<=0.3) [RHS<=1.2]` | #5182 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397, #5511 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5513 `Al <- (ID<=9, Na<=0.2, Si<=1.4) [RHS<=1.1]` | #5253, #5267, #5398, #5401, #5403, #5465 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5266 `Al <- (ID<=15, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.1]` | #5254, #5307, #5325, #5342, #5349 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5255 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5354, #5457 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308, #5343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5350, #5374, #5413, #5454, #5510 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5336, #5423 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5260 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #5259, #5299 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5311 `Al <- (Ca<=1, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #5261, #5262, #5283, #5387, #5389, #5405 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #5269 `Al <- (Ba<=0, Ca<=0, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5263, #5333, #5385, #5388, #5390, #5393, #5396, #5406 | condizione ridondante × 8 |
| RHS=Al, soglia 1.1 | #5331 `Al <- (Ca<=1, ID<=15, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5265, #5371, #5373, #5407, #5434, #5439, #5470 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5467, #5489 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5273 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5275, #5443, #5444, #5482, #5483, #5485, #5490 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5276 `Al <- (Ca<=0, Mg<=1.4, Na<=0.3, Si<=1.3) [RHS<=1.1]` | #5424, #5435, #5494 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5278 `Al <- (Ca<=1, Mg<=0.4, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5381, #5392 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5280 `Al <- (Ca<=0, Mg<=1.5, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #5312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5384 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #5281, #5428 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5282 `Al <- (Ca<=0, Mg<=1.4, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #5338, #5492 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5287 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #5362, #5365 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5288 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #5358, #5450 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5522 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5291 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #5495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5461 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5293, #5346, #5377, #5379, #5422, #5462 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5486, #5487, #5491, #5493 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5347 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.1]` | #5297 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5348 `Al <- (Ba<=0, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5298, #5420, #5429 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5368 `Al <- (Ba<=1, Mg<=0.3, Na<=0, Si<=0.2) [RHS<=1.1]` | #5300 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5409, #5417, #5426, #5432, #5449, #5478, #5481, #5499, #5502 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5375 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #5303, #5416, #5448, #5473, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5304, #5309, #5414, #5506 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5305 `Al <- (ID<=10, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306, #5402 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5310 `Al <- (Ba<=0, Ca<=2, ID<=15, Na<=0.1) [RHS<=1.1]` | #5411, #5509 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5359, #5445 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5321, #5326, #5330, #5355, #5370, #5469 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5327 `Al <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #5320, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5332, #5334, #5524 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5337, #5500 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5505 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5508 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5351, #5410, #5442, #5456, #5459 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5353 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5357, #5363, #5419, #5421, #5433, #5452, #5453, #5475 | condizione ridondante × 8 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5378 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #5394 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5380 `Al <- (Ba<=0, Ca<=0, K<=0.3, Si<=0.6, Type<=3) [RHS<=1.1]` | #5395 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5528 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.6, Si<=0.3) [RHS<=1.1]` | #5391 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5404 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5438 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5415 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5468, #5514 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5530 `Al <- (Ba<=1, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5800, #5808, #5819, #5842, #5871 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5600 `Al <- (Ca<=2, ID<=3, Na<=0.8, Si<=0.4) [RHS<=1]` | #5531, #5685, #5818, #5841, #5862 | sbilanciata × 5 |
| RHS=Al, soglia 1 | #5843 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #5532, #5653, #5723 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5865 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5534, #5612, #5651, #5652, #5695, #5696, #5731, #5769, #5770, #5789, #5790 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5535 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5603 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.7) [RHS<=1]` | #5536, #5650, #5683, #5857 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5537, #5604, #5613, #5656, #5784, #5869, #5891 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #5538 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5892, #5893 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5623 `Al <- (Ca<=0, ID<=15, Si<=0.4) [RHS<=1]` | #5539, #5638, #5847, #5883 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5733, #5763, #5806, #5848, #5852 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5681 `Al <- (Ca<=2, ID<=12, K<=0.7, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5665, #5674, #5680, #5682, #5690, #5760, #5798, #5801, #5825 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5859 `Al <- (Ca<=1, Na<=0, Si<=0.9) [RHS<=1]` | #5542, #5546, #5578, #5614, #5620, #5621, #5666, #5667, #5670, #5671, #5672, #5735, #5737, #5739, #5740, #5747, #5775, #5805, #5836 | condizione ridondante × 19 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5544 `Al <- (Ba<=1, K<=1.5, Na<=0, Si<=0.2) [RHS<=1]` | #5545, #5570, #5582, #5686 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5548, #5730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5551, #5555, #5557, #5711, #5753 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5552 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #5593, #5610, #5679, #5754, #5759 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5553 `Al <- (ID<=15, Na<=1, Si<=0, Type<=0) [RHS<=1]` | #5821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5781 `Al <- (ID<=8, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5554, #5717, #5755, #5823, #5890 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5556, #5750, #5812 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5587, #5772, #5850 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5743 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #5561, #5563, #5590, #5741, #5774, #5831, #5833 | condizione ridondante × 7 |
| RHS=Al, soglia 1 | #5839 `Al <- (Mg<=1.5, Na<=0.3, Si<=0) [RHS<=1]` | #5566 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634, #5716 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5615 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5573, #5826 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5829 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5577 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #5705 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5644, #5745 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5691, #5751, #5761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5752 `Al <- (ID<=15, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #5595, #5694, #5762 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5624 `Al <- (Ca<=0, ID<=13, Si<=0.6) [RHS<=1]` | #5596, #5607, #5611, #5820 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5598 `Al <- (Ca<=1, ID<=13, K<=0, Si<=0.6) [RHS<=1]` | #5693 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5599, #5675, #5678, #5722, #5726, #5757, #5799, #5811, #5824, #5861 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Al, soglia 1 | #5872 `Al <- (Ba<=1, ID<=7, Na<=0.6, Si<=0.4) [RHS<=1]` | #5601, #5647, #5658, #5815 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5617, #5677, #5689, #5727, #5796 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5692, #5710 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5619 `Al <- (ID<=12, K<=1.2, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #5673, #5797 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5625 `Al <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5864 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5635, #5664 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5867 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.7) [RHS<=1]` | #5637, #5640, #5655, #5657, #5662, #5780, #5783, #5786 | condizione ridondante × 8 |
| RHS=Al, soglia 1 | #5777 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #5645, #5687, #5860 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5816 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #5648, #5813 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5817 `Al <- (ID<=7, K<=0.7, Na<=0.3, Si<=1) [RHS<=1]` | #5649, #5720, #5791, #5814 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5659, #5768, #5788 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5874 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.4) [RHS<=1]` | #5661 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5807 `Al <- (Ca<=1, Na<=0, Si<=1.1, Type<=5) [RHS<=1]` | #5668, #5736, #5738, #5785, #5838, #5881 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5803, #5828, #5851 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5701 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #5849 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5878 `Al <- (Ba<=0, Ca<=0, K<=0.3, Na<=0.2, Si<=0.5) [RHS<=1]` | #5706 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5712, #5718 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5782 `Al <- (ID<=6, Mg<=1.5, Si<=0.2) [RHS<=1]` | #5713 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5886 `Al <- (ID<=10, Na<=0.2, Si<=0.4) [RHS<=1]` | #5719 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5728 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #5725, #5758 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5863 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #5764 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5766 `Al <- (Ba<=0, ID<=13, K<=0.4, Na<=0.3, Si<=0.7) [RHS<=1]` | #5765, #5767, #5787 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #5779 `Al <- (K<=1.5, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5853, #5854 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5804 `Al <- (Ca<=0, Na<=0.2, Type<=0) [RHS<=1]` | #5793 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #6075, #6149, #6326 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6327 `Al <- (Ca<=2, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5895, #5935, #6055, #6061, #6077, #6151 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5896, #6133, #6310, #6338 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #5899, #6065, #6071, #6137, #6259 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6080 `Al <- (Ba<=1, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #5901, #6067, #6072, #6170, #6255, #6371 | sbilanciata × 6 |
| RHS=Al, soglia 0.9 | #6376 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #5902, #6005, #6118, #6123, #6132, #6139, #6141, #6237, #6273, #6282, #6352, #6363 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5903 `Al <- (ID<=15, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #5988, #6070, #6096, #6300 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5904 `Al <- (Ca<=0, ID<=6, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #5905, #6052, #6066, #6155, #6160, #6169, #6177, #6178, #6220, #6337 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6385 `Al <- (ID<=9, Na<=0.1, Si<=1) [RHS<=0.9]` | #5906, #6126 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5907 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #6368 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5908 `Al <- (Ca<=2, ID<=4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6088, #6140, #6257 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6364 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #5909, #6125 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6268 `Al <- (ID<=10, Mg<=0.2, Na<=0) [RHS<=0.9]` | #5910, #5918, #5957, #6100, #6194 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #5911 `Al <- (Ca<=2, ID<=13, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #6082, #6256, #6260 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #6108, #6191, #6210, #6228, #6278, #6340, #6346 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6350 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #5914, #5915, #5987, #6021, #6104, #6216 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #5916 `Al <- (Ca<=2, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.9]` | #5989, #6231 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5917, #5931, #5990, #6184 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5920 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #5945, #5956, #5977, #6297 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6001 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #5922, #5923, #6109, #6190, #6240, #6276, #6277 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6146 `Al <- (ID<=8, K<=0.3, Si<=0) [RHS<=0.9]` | #5927, #5938, #5948, #6011, #6128, #6204, #6247, #6305, #6308, #6336, #6339, #6378 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5928 `Al <- (Ba<=0, Ca<=0, ID<=13, Mg<=0.2, Si<=0.6) [RHS<=0.9]` | #6040, #6042, #6049 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5929 `Al <- (ID<=12, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5932 `Al <- (ID<=9, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #6234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5934 `Al <- (ID<=2, K<=0.4, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #6053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #5937, #6060, #6180, #6185, #6203, #6208, #6224 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #5939 `Al <- (ID<=7, K<=0.7, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #6130, #6161, #6226, #6370 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #5940 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6323 `Al <- (Mg<=0.1, Na<=0.3, Si<=0) [RHS<=0.9]` | #5942 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5946 `Al <- (Ca<=1, Mg<=1.5, Na<=0, Si<=0.5) [RHS<=0.9]` | #5980, #6142 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5951 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #6292 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6046 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #5954, #5994, #6038, #6102, #6263, #6296, #6322 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144, #6383 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5961 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #6360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5962 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #5963, #6014, #6015, #6312, #6313 | sbilanciata × 5 |
| RHS=Al, soglia 0.9 | #5964 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6112, #6244 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5965, #5972, #6016, #6017, #6018, #6122, #6317 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #6242 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #5967, #6013, #6019, #6020, #6201, #6239, #6243, #6318, #6344 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5968 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #6314, #6319 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6349 `Al <- (Mg<=0, Na<=1.1, Si<=0.2, Type<=0) [RHS<=0.9]` | #5971, #6030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6045 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #5978, #6041, #6309, #6389 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #5979 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.9]` | #5981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6271 `Al <- (ID<=7, K<=1.5, Na<=0) [RHS<=0.9]` | #5982, #6097, #6299, #6366 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6150 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5983, #5984, #5985 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5986 `Al <- (Ba<=0, ID<=13, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5991 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #6199, #6345 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5995 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #5999, #6212, #6222 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6000 `Al <- (Ca<=1, ID<=15, K<=0, Si<=0.3) [RHS<=0.9]` | #5996, #6223 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6225 `Al <- (Ca<=1, ID<=10, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=0.9]` | #5997, #6187 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6266, #6269, #6342, #6374 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6274 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6010 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6091, #6285, #6354 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023, #6105 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106, #6219 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6028 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #6037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6044 `Al <- (Ca<=0, Fe<=0, ID<=7, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #6050 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6328 `Al <- (Ca<=0, ID<=12, Mg<=0.2, Si<=0.6) [RHS<=0.9]` | #6051, #6158, #6215, #6331, #6333 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6056 `Al <- (ID<=6, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6058 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6175 `Al <- (Ca<=2, ID<=7, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6059, #6064 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6173 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6063, #6083, #6172 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6367 `Al <- (ID<=14, Mg<=0.1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #6068, #6074, #6165, #6258, #6369 | sbilanciata × 5 |
| RHS=Al, soglia 0.9 | #6069 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0, Na<=0.3) [RHS<=0.9]` | #6295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6073 `Al <- (Ca<=2, ID<=13, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6089, #6171 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6252 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6078, #6251 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6079 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6081, #6254 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6086 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #6085, #6302, #6311 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6114 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.2, Type<=4) [RHS<=0.9]` | #6359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6119, #6135, #6283 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6246 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6124, #6245, #6284, #6286, #6388 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6131 `Al <- (ID<=10, Mg<=0.1, Na<=0.1, Si<=1.5) [RHS<=0.9]` | #6138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6134, #6250 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6330 `Al <- (Ca<=0, ID<=7, Mg<=1.5, Si<=0.5) [RHS<=0.9]` | #6152, #6153, #6154, #6157, #6159 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #6332 `Al <- (Ca<=0, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #6156 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6162 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=1.1, Si<=0.3) [RHS<=0.9]` | #6182, #6189, #6217 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6163 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6166 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6387 `Al <- (ID<=12, Mg<=0.3, Si<=0.1, Type<=0) [RHS<=0.9]` | #6167, #6188, #6334, #6372, #6373 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6186 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.9]` | #6168, #6236 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6193 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6195 `Al <- (Ba<=1, K<=0, Na<=0, Si<=1.3, Type<=3) [RHS<=0.9]` | #6196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6241, #6343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6230, #6355 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6261 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #6365, #6375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6382 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #6287 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6430, #6531, #6706 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6391 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=0.8]` | #6432, #6433, #6434, #6441, #6510, #6557, #6594, #6595, #6635, #6665, #6696, #6723, #6726 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6619 `Al <- (K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.8]` | #6393, #6499, #6537, #6568 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6536 `Al <- (Ca<=1, ID<=15, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6394, #6605, #6659 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6577 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #6395, #6396, #6538, #6580, #6584, #6681 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6397 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6455 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6402, #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6400 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6540 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6403 `Al <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0) [RHS<=0.8]` | #6473, #6502, #6503, #6504, #6616 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6470 `Al <- (Ba<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.8]` | #6404, #6411, #6420, #6428, #6429, #6465 | sbilanciata × 6 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6421, #6466 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6592 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6406, #6419, #6464, #6611 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6589 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #6407, #6422 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6602 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.8]` | #6408, #6467, #6642 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6608 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6409, #6426, #6468, #6533 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6609 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6410, #6427, #6469 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6413 `Al <- (Ba<=0, K<=0, Na<=0, Si<=1.3) [RHS<=0.8]` | #6450, #6474, #6565, #6622 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6414 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6448, #6451, #6566, #6623, #6698 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6472 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #6415, #6506, #6524, #6567 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6545, #6586, #6636, #6707, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6607, #6643 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6598 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6418 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6721 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #6424, #6479, #6544, #6630, #6683, #6728 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #6436 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #6709 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6561 `Al <- (Ba<=1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6437, #6454, #6492, #6511, #6710 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6558 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6446, #6460, #6570, #6571, #6574, #6627, #6628, #6651, #6653 | condizione ridondante × 9 |
| RHS=Al, soglia 0.8 | #6522 `Al <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.8]` | #6452 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6453 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.8]` | #6519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6572, #6652 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6518 `Al <- (K<=0.2, Na<=0.1, Si<=0) [RHS<=0.8]` | #6457, #6493, #6714 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6523 `Al <- (Ba<=1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #6458, #6459, #6495, #6496, #6618, #6621, #6675, #6717, #6718 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6507 `Al <- (K<=1.3, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #6461, #6508, #6633, #6727 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6471 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.8]` | #6520, #6521 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6477, #6617 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6480 `Al <- (Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.8]` | #6631, #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6483, #6669, #6688, #6733, #6743 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6690 `Al <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6485, #6680, #6735 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6500, #6556, #6673 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6738 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6487, #6489, #6569, #6640, #6686, #6739 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6576 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6488, #6582, #6679 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6692 `Al <- (ID<=15, K<=1.3, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6490, #6554, #6610, #6615, #6691, #6740 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6620 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #6491 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6494, #6514, #6695, #6697, #6715 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6667 `Al <- (K<=0.2, Mg<=1.5, Na<=0.3, Si<=0) [RHS<=0.8]` | #6497, #6498, #6515, #6702, #6719 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #6505 `Al <- (Ca<=0, ID<=1, Si<=0.6) [RHS<=0.8]` | #6724 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6682 `Al <- (ID<=1, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #6525, #6543, #6588 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6530 `Al <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6527, #6535, #6644 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6528 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6555, #6599, #6603, #6614 | sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #6529 `Al <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6548, #6597 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6539 `Al <- (Ca<=2, ID<=13, K<=0, Mg<=0.1, Na<=0.2) [RHS<=0.8]` | #6660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6541 `Al <- (Ba<=1, ID<=13, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #6606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6542 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=0.9) [RHS<=0.8]` | #6662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6546 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6705 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6742 `Al <- (Ca<=2, ID<=15, Na<=0) [RHS<=0.8]` | #6549, #6639, #6657, #6677, #6678, #6731, #6737 | condizione ridondante × 7 |
| RHS=Al, soglia 0.8 | #6550 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #6551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6562 `Al <- (Ba<=1, ID<=1, Si<=0.1, Type<=0) [RHS<=0.8]` | #6632, #6689, #6734 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6672 `Al <- (ID<=10, K<=0.5, Na<=0) [RHS<=0.8]` | #6585, #6693 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6624 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #6629, #6647, #6648 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6736 `Al <- (Ba<=0, ID<=15, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6637, #6704 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6747 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #6778, #6781, #6895, #6923, #7116 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6779, #6782, #6916, #7102 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6753 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6757, #6892, #6906, #6983 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7008 `Al <- (Ba<=0, ID<=15, K<=0.4, Na<=0) [RHS<=0.7]` | #6755, #6818, #6852, #6936, #7057 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #6805 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #6758, #6769, #6810, #6848, #6849, #6850, #6987, #7033, #7107 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6990 `Al <- (Ca<=1, ID<=13, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #6759, #6772, #6773, #6811, #6921, #7004 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #6991 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6760, #6767, #6775, #6812 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6897 `Al <- (ID<=15, K<=1.3, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6761, #6768, #6770, #6813, #6930, #6992, #6994 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6762 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0) [RHS<=0.7]` | #6948 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #7121, #7143 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6766 `Al <- (ID<=13, K<=0, Mg<=0, Na<=0.3, Si<=0.7, Type<=0) [RHS<=0.7]` | #7034, #7036, #7096 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #7114 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #6774, #6825, #6913, #6929, #7119 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #6783 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.7]` | #7052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7016 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #6788, #6975 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6790 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.1, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6789, #6792, #6873, #7061 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6817 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #6794, #6795, #6831, #6872, #6884 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6925 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6796, #6797, #6880, #6888, #7098 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #6970, #6971, #7042 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6808 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #7013, #7142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7047 `Al <- (Ba<=0, ID<=15, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #6814, #7100, #7101 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6815 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.7]` | #6879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6927 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6816, #6883 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6819 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #6832, #6876, #6878 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6820 `Al <- (Ba<=0, ID<=13, Mg<=0.2, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.7]` | #6877, #6889 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6822 `Al <- (Ba<=0, Ca<=1, ID<=15, Na<=0) [RHS<=0.7]` | #6833, #6952, #7032, #7128 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6824, #6900, #6965, #7018, #7076 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6858 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #6826, #6914, #6931, #7120 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6828 `Al <- (Ca<=0, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #6918, #6919, #6989 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #7019, #7092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #6984, #7023, #7055, #7103, #7138 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7010, #7085, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7091 `Al <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #6836, #6910, #7088, #7133 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6932, #7038, #7089, #7130 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6844 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #6838, #6944, #7026, #7082, #7086, #7090, #7132 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6843 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #6928, #6993, #7080, #7095, #7129 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6845 `Al <- (Ba<=1, Fe<=0, ID<=1, Na<=1.4, Si<=0.1) [RHS<=0.7]` | #6870, #6985, #7125 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6860 `Al <- (Ba<=0, K<=0, Na<=0, Type<=0) [RHS<=0.7]` | #6851, #7011 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #7073, #7084 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #7074 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6854, #6898, #6915, #6963, #7077 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6856 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.7]` | #7030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6865 `Al <- (Ba<=0, ID<=15, K<=0.5, Na<=0, Type<=0) [RHS<=0.7]` | #6890, #6940, #6949, #6950, #6976, #6977, #6978, #7020 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #6866 `Al <- (Ba<=0, ID<=7, K<=1.5, Na<=0, Type<=0) [RHS<=0.7]` | #6891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6868 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=0.3) [RHS<=0.7]` | #7124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6922 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=0.8) [RHS<=0.7]` | #6875, #6951, #7046, #7049 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6937 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #6886 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6980 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #6894, #6982, #7075 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6924 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #6896, #6912, #7001, #7005 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7079 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #6899 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6926 `Al <- (Ba<=1, ID<=7, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6903, #7000, #7006 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7093 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6908, #6999 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6909, #6945 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6911 `Al <- (ID<=2, K<=1.3, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=0.7]` | #6943, #7122 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6920 `Al <- (Ba<=1, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #6986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6934 `Al <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #7022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7134 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6941 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6968 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.7]` | #6973, #6974 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7017 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.7]` | #6972, #7031 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7037 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #6979, #7025, #7050 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7021 `Al <- (Ba<=0, ID<=9, K<=0.1, Na<=0.2, Si<=1) [RHS<=0.7]` | #7099 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7078 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #7024 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7027 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7135 `Al <- (Ba<=0, ID<=13, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7028 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7212 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #7144, #7145, #7147, #7153, #7154, #7214 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7180 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #7146, #7150, #7151, #7160, #7161, #7235, #7236, #7245, #7248, #7252, #7254, #7255, #7259, #7260, #7276, #7277, #7309, #7374, #7375, #7376, #7389, #7401, #7409, #7412, #7413, #7453, #7461, #7463, #7464, #7476, #7537 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 15 |
| RHS=Al, soglia 0.6 | #7278 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7148, #7287 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7444 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #7149, #7213, #7216, #7280, #7282, #7288 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7171, #7176, #7208, #7362, #7519 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7324 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #7173, #7175, #7210 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7320 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #7174, #7355, #7364 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7179, #7249, #7253, #7256, #7383, #7388, #7526, #7554 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7184 `Al <- (Ba<=0, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.6]` | #7349, #7424, #7533 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7354 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7185, #7187, #7356, #7452, #7479, #7481 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7344 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0) [RHS<=0.6]` | #7191, #7357, #7363, #7488, #7518, #7531 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7466, #7490 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7195 `Al <- (Ca<=2, ID<=15, Mg<=1.5, Na<=0, Si<=0.2) [RHS<=0.6]` | #7311, #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7198 `Al <- (Ca<=2, ID<=15, Mg<=0.2, Na<=0, Si<=0.3) [RHS<=0.6]` | #7460, #7504 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7202 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #7462, #7483 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7257, #7258, #7261, #7274, #7307, #7373, #7509 | condizione ridondante × 7 |
| RHS=Al, soglia 0.6 | #7209 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #7516 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7218 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #7470, #7521, #7551 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7527 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #7220, #7473, #7506, #7550 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7224 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #7263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7228 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #7327, #7360 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7377 `Al <- (Ba<=0, ID<=10, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #7237, #7406, #7539 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7371 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7239, #7402 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7240 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #7410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7292 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.5, Si<=0.5, Type<=0) [RHS<=0.6]` | #7241, #7426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7502 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7242, #7300, #7329, #7411, #7435, #7436 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #7243 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #7404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7244 `Al <- (Ba<=1, ID<=13, K<=0, Na<=0, Si<=0.5) [RHS<=0.6]` | #7480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7246 `Al <- (Ba<=0, ID<=15, K<=0, Na<=0, Si<=0.6) [RHS<=0.6]` | #7275, #7392 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7270 `Al <- (Ca<=2, ID<=13, K<=0, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #7368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7284 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #7472, #7515, #7553 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7499 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #7293, #7304, #7370, #7408, #7416, #7417, #7540, #7543 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #7485 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7294, #7431 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7295, #7372, #7430 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7505 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #7296, #7331, #7507 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7297, #7303, #7381, #7382 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7298 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.6]` | #7403 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7497 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #7301, #7440 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7310 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #7302, #7330, #7432, #7503 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7359, #7467, #7494, #7528 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7361 `Al <- (ID<=1, K<=0.4, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #7465 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7369 `Al <- (Ba<=0, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #7419, #7541 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7496 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #7378, #7379, #7434 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7420 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=0.2, Na<=0) [RHS<=0.6]` | #7538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7520 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0.6]` | #7441 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7495 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7685 `Al <- (Ba<=0, Mg<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.5]` | #7563, #7565, #7566, #7686, #7698 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7688 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #7564, #7703 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7715 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #7571, #7576, #7577, #7639, #7653, #7662, #7665, #7668, #7669, #7670, #7683, #7711, #7718, #7744, #7745, #7746, #7750, #7751, #7759, #7766, #7768, #7776, #7779, #7784, #7803, #7838 | condizione ridondante × 26 |
| RHS=Al, soglia 0.5 | #7580 `Al <- (Ca<=0, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.5]` | #7606, #7658, #7722 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7589 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #7594, #7641 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7590 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.5]` | #7597, #7617, #7628, #7629, #7642, #7645, #7673, #7762, #7807, #7811, #7814, #7828, #7857, #7859, #7860 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7716 `Al <- (ID<=2, K<=0, Na<=0.1) [RHS<=0.5]` | #7592, #7593, #7651, #7652, #7742, #7743, #7754, #7756, #7818, #7820 | condizione ridondante × 10 |
| RHS=Al, soglia 0.5 | #7595 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #7615, #7823, #7844 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7731 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7598, #7660, #7671, #7672, #7692, #7714, #7757, #7765, #7767, #7775, #7777, #7780, #7787, #7821, #7873, #7878, #7888, #7889, #7890 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7599 `Al <- (Ba<=0, ID<=10, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #7616, #7650, #7713, #7810, #7845, #7879 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7603 `Al <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0, Si<=0.3) [RHS<=0.5]` | #7623, #7709, #7774, #7831, #7852, #7854 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7729 `Al <- (Ca<=2, ID<=6, Na<=0.2, Si<=0) [RHS<=0.5]` | #7608, #7609, #7624, #7626, #7633, #7749, #7752, #7760, #7802, #7804, #7805, #7815, #7817, #7827, #7834, #7855, #7864, #7868, #7872 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #7748 `Al <- (ID<=2, K<=1.3, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #7614, #7840 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7618 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #7812, #7839, #7841 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #7631 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7819, #7865 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7646 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.5]` | #7674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7663 `Al <- (Ba<=1, ID<=12, K<=0, Na<=0, Si<=0.5) [RHS<=0.5]` | #7858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7664 `Al <- (Ba<=0, ID<=14, K<=0, Na<=0, Si<=0.6) [RHS<=0.5]` | #7684, #7785 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7842 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #7705, #7771 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7874 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #7734, #7843, #7866 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7747 `Al <- (ID<=10, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7824 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7778 `Al <- (Ba<=0, ID<=14, K<=0.1, Mg<=0.2, Na<=0, Si<=0.6) [RHS<=0.5]` | #7788, #7875 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7822 `Al <- (ID<=1, K<=0, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.5]` | #7783, #7790, #7877, #7882, #7887 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #7850 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #7793 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7809 `Al <- (ID<=5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7813 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7871 `Al <- (Ba<=1, ID<=2, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #7869 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7993 `Al <- (ID<=8, K<=0.2, Na<=0.2, Si<=0) [RHS<=0.4]` | #7906, #7996, #8032, #8039, #8040, #8044, #8050, #8056 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #8034 `Al <- (ID<=3, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #7907, #7908, #8035, #8058, #8059, #8062 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #7926 `Al <- (ID<=14, K<=0, Mg<=0, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.4]` | #7946, #7947, #8015 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #7932 `Al <- (Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.2) [RHS<=0.4]` | #7966, #7970, #7974, #8002, #8010, #8011, #8013, #8014, #8022, #8043, #8045, #8084, #8089 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.4 | #8068 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #8007 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #8024 `Al <- (Ba<=0, Ca<=1, ID<=14, K<=0, Mg<=0.2, Na<=0) [RHS<=0.4]` | #8083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #8094 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #8102, #8129, #8132, #8135, #8136, #8140, #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.3 | #8106 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #8134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.2 | #8187 `Al <- (ID<=1, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #8203, #8216 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8609 `Si <- (Al<=0.7, Ca<=4, Mg<=0.3, Na<=0.2) [RHS<=1.5]` | #8252, #8431, #8592 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8253 `Si <- (Al<=0, Ca<=1, Mg<=1.5, Na<=1.1, Type<=0) [RHS<=1.5]` | #8274, #8297, #8305, #8307, #8526 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.5 | #8254 `Si <- (Al<=0.1, Ca<=1, Mg<=1.5, Na<=0.8, Type<=0) [RHS<=1.5]` | #8530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8474 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.5]` | #8255, #8257, #8475, #8507 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8380 `Si <- (Al<=0.1, Ca<=2, K<=0.4, Mg<=0) [RHS<=1.5]` | #8259, #8433, #8591, #8615 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8261 `Si <- (Al<=0, Ca<=1, Mg<=0.8, Na<=0.6, Type<=3) [RHS<=1.5]` | #8262, #8267, #8283, #8387, #8559 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8264 `Si <- (Al<=0, Ca<=1, Mg<=0.9, Na<=1.1, Type<=0) [RHS<=1.5]` | #8276, #8298, #8300, #8303, #8483 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.5 | #8265 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.8, Type<=1) [RHS<=1.5]` | #8366, #8561 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8272 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8415, #8480 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8280 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8299, #8363, #8364 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8452 `Si <- (ID<=15, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8281, #8282, #8287, #8348, #8414, #8453, #8454, #8477, #8478, #8479, #8494 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8444, #8460, #8491, #8567, #8623 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8285 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.1, Mg<=0) [RHS<=1.5]` | #8288, #8443, #8580, #8602, #8658 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8286 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.1, Mg<=0) [RHS<=1.5]` | #8581, #8603 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8381 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0) [RHS<=1.5]` | #8290, #8323, #8473, #8638 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8291 `Si <- (Al<=1.4, Ba<=0, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8449 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8518 `Si <- (K<=0, Mg<=0.2, Na<=1.5, Type<=3) [RHS<=1.5]` | #8295, #8527 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8641 `Si <- (Ca<=3, K<=0, Mg<=0.2, Type<=0) [RHS<=1.5]` | #8296, #8639 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8301, #8302, #8514, #8516, #8642 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8353 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1.5]` | #8304, #8451, #8497, #8600, #8647 | condizione ridondante × 5 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8310 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8604 `Si <- (Al<=0.7, Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=1.5]` | #8315 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8606 `Si <- (Al<=0.2, Ca<=0, Mg<=0.7, Na<=0.6) [RHS<=1.5]` | #8316, #8464, #8467 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8317, #8318, #8319, #8324, #8333, #8338, #8374 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8466, #8614 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8427 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8327, #8519 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8423 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8328 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8356 `Si <- (Ca<=1, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=1.5]` | #8331, #8607 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8608 `Si <- (Al<=0.1, Ca<=0, Mg<=0.5, Na<=1.1) [RHS<=1.5]` | #8332, #8470, #8612 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8376 `Si <- (Al<=1.1, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8337, #8377, #8424 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8343 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0, Type<=0) [RHS<=1.5]` | #8551 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8344 `Si <- (Al<=0, Ba<=0, Ca<=4, Mg<=0.3, Type<=0) [RHS<=1.5]` | #8529, #8621 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8595 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0) [RHS<=1.5]` | #8345 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8590 `Si <- (Al<=0, Mg<=0.6, Na<=1.1, Type<=0) [RHS<=1.5]` | #8346, #8553 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8354 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8448, #8496 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8651, #8652, #8657 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8358 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=1.5]` | #8359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8501 `Si <- (Ca<=0, K<=0.1, Mg<=1.5, Na<=0.9, Type<=0) [RHS<=1.5]` | #8360, #8362, #8502 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8499 `Si <- (Ca<=0, K<=0.1, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1.5]` | #8361, #8505, #8511 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8367 `Si <- (Al<=0.2, Ca<=1, K<=0.1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8383 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0.4) [RHS<=1.5]` | #8379, #8426, #8428, #8469, #8610 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8386 `Si <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.5]` | #8552 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8396, #8402 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8397 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8517 `Si <- (Ca<=0, K<=0.1, Mg<=0.1, Na<=1.2, Type<=3) [RHS<=1.5]` | #8398, #8399, #8400, #8554, #8555, #8556 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8434 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8482, #8653, #8654, #8655 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8545 `Si <- (Al<=0, Ca<=1, ID<=5) [RHS<=1.5]` | #8439, #8628, #8631 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8447 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.5]` | #8484 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8617 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=1) [RHS<=1.5]` | #8458, #8495, #8573 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8459 `Si <- (Al<=0.2, Ba<=2, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8582, #8588 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8461, #8538, #8568, #8601 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8472 `Si <- (Al<=0.2, Ba<=2, Ca<=1, Mg<=0.1, Na<=0.8) [RHS<=1.5]` | #8465, #8570, #8571, #8636 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8493 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8485, #8626 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8633 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0) [RHS<=1.5]` | #8488 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8503 `Si <- (Ca<=2, K<=0, Mg<=0.4, Na<=0.8, Type<=3) [RHS<=1.5]` | #8513, #8525 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8508 `Si <- (Ca<=1, K<=0.7, Mg<=0.8, Na<=0.4, Type<=1) [RHS<=1.5]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8531, #8549 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8535, #8542, #8566, #8624, #8625 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8537 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=1, Na<=1.5) [RHS<=1.5]` | #8622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8558, #8572 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8575 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=9, Mg<=0.3, Na<=1.1) [RHS<=1.5]` | #8574, #8577, #8583 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8649 `Si <- (Al<=0.3, Ca<=1, ID<=15, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8579 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8661 `Si <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.3, Type<=3) [RHS<=1.4]` | #8660, #8670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8672 `Si <- (Al<=1.2, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.4]` | #8799, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8754 `Si <- (Al<=0.1, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8675, #8692, #8781 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8679 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.5, Type<=0) [RHS<=1.4]` | #8680, #8824, #8825 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8682 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #8815, #8820 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793, #8877 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8739 `Si <- (Al<=0, ID<=15, Mg<=0.3, Na<=1.5) [RHS<=1.4]` | #8686, #8811, #8895, #8897 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8756 `Si <- (Al<=0, Ca<=2, K<=0.4, Mg<=0) [RHS<=1.4]` | #8687, #8691, #8694, #8758, #8759, #8760, #8761, #8876, #8898, #8899 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8688 `Si <- (Al<=0.2, Ba<=0, Ca<=4, K<=0, Mg<=0) [RHS<=1.4]` | #8870, #8900 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8828 `Si <- (Ca<=0, K<=0.1, Mg<=0.7, Na<=0.6, Type<=1) [RHS<=1.4]` | #8698, #8701, #8702, #8705, #8752, #8770 | condizione ridondante × 6 |
| RHS=Si, soglia 1.4 | #8827 `Si <- (Ca<=1, K<=0.1, Mg<=0.2, Na<=0.4, Type<=3) [RHS<=1.4]` | #8706 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8707, #8708, #8726, #8822 | condizione ridondante × 4 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8710, #8715, #8733, #8734, #8735, #8736 | condizione ridondante × 6 |
| RHS=Si, soglia 1.4 | #8882 `Si <- (Al<=0.1, Ca<=0, Mg<=0.3, Na<=0.9) [RHS<=1.4]` | #8711, #8718, #8721, #8722, #8804, #8806, #8883 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8850 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #8712, #8713, #8727, #8732, #8884 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8880 `Si <- (Al<=0.2, Ca<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8728, #8805, #8892 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8729 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8742 `Si <- (Ca<=3, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1.4]` | #8730, #8780, #8836, #8837, #8845 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8741 `Si <- (Ca<=1, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #8731, #8890 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8867 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.4]` | #8744 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8749 `Si <- (Al<=0.2, Ca<=0, K<=0.1, Mg<=0.7, Na<=0.7, Type<=1) [RHS<=1.4]` | #8753, #8852, #8853 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8851 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8868 `Si <- (Al<=0, Mg<=0.3, Na<=1.1, Type<=0) [RHS<=1.4]` | #8765 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8776 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.4]` | #8814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8782, #8886 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8881 `Si <- (Al<=0, Ca<=1, Mg<=0.3, Na<=1.1) [RHS<=1.4]` | #8784, #8807 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8787 `Si <- (Al<=0.1, K<=0.4, Mg<=0, Na<=0.7) [RHS<=1.4]` | #8879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8789, #8891 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8887 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8902 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8802, #8906 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8844 `Si <- (Al<=0.1, K<=0.2, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8873 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8857 `Si <- (Al<=0.4, Ba<=0, Ca<=1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=1.4]` | #8861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8905 `Si <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.8) [RHS<=1.4]` | #8858 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8901 `Si <- (Al<=1, Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.4]` | #8903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8920 `Si <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #8922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8923, #8930, #9268 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9134 `Si <- (Ca<=1, Mg<=0.9, Na<=0.2, Type<=2) [RHS<=1.3]` | #8924, #8929 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9117 `Si <- (Al<=0, Ca<=1, Na<=0.4, Type<=0) [RHS<=1.3]` | #8927, #8928, #8973 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9291 `Si <- (Al<=0.7, Ca<=4, Mg<=0.3, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9267 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #8933, #9064, #9143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8937 `Si <- (Ca<=2, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9104, #9115 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9103, #9116 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #8940 `Si <- (Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9061, #9207 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8942 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1.3]` | #8977, #9052, #9183 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8943 `Si <- (Al<=0, Ca<=1, K<=0.1, Na<=0.8, Type<=0) [RHS<=1.3]` | #9033, #9044 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9016 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.8) [RHS<=1.3]` | #8950, #9040, #9041, #9043, #9088, #9149, #9188, #9197, #9315 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9167 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.3]` | #8957, #8958, #8960, #8974 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8959 `Si <- (Al<=0.1, Ca<=1, ID<=11, K<=0, Mg<=0.5) [RHS<=1.3]` | #8970, #8972 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9089 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.6) [RHS<=1.3]` | #8961, #9096, #9236, #9237, #9257, #9277 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9302 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0) [RHS<=1.3]` | #8962, #8971, #9146 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9301 `Si <- (Al<=0, Ca<=1, ID<=11, K<=0) [RHS<=1.3]` | #8963 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965, #8969 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8966 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9308 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.7) [RHS<=1.3]` | #8967 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8975, #9027, #9078, #9107, #9284, #9285, #9286 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8976 `Si <- (Al<=0, Na<=0.3, Type<=0) [RHS<=1.3]` | #9269 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9180 `Si <- (Ca<=0, K<=0.1, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=1.3]` | #8980, #9186, #9187 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9130 `Si <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.3]` | #8983, #8984, #8985, #8993, #9000, #9005, #9010, #9216, #9240, #9248, #9279, #9280, #9281 | condizione ridondante × 13 |
| RHS=Si, soglia 1.3 | #9282 `Si <- (Al<=0.1, Ca<=0, Mg<=0.3, Na<=0.5) [RHS<=1.3]` | #8986, #8988, #9125, #9287 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9222 `Si <- (Al<=0.2, Ca<=0, K<=1.5, Na<=0.3) [RHS<=1.3]` | #8994, #8998, #9009, #9127, #9129, #9250 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9001, #9003, #9135, #9292 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9013 `Si <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #9011, #9060, #9066, #9068, #9112 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Si, soglia 1.3 | #9215 `Si <- (Al<=0, Ca<=1, ID<=4) [RHS<=1.3]` | #9015, #9019, #9080, #9300 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9017 `Si <- (Al<=0.2, ID<=9, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9121, #9168 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9105 `Si <- (Ca<=1, ID<=4, K<=0.5, Na<=0.5) [RHS<=1.3]` | #9020, #9028, #9113, #9153, #9165, #9170, #9202, #9206, #9208, #9316 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9021 `Si <- (Al<=0.3, ID<=1, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9095, #9124 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9024 `Si <- (Ca<=3, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9054, #9073 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9131 `Si <- (Ca<=0, Mg<=0.9, Na<=0.2) [RHS<=1.3]` | #9026 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9265 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.3]` | #9029, #9192 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9195 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #9030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9177 `Si <- (Ca<=0, K<=0.1, Mg<=0.1, Na<=0.8, Type<=3) [RHS<=1.3]` | #9031, #9226 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9198 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.8, Type<=1) [RHS<=1.3]` | #9034 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9139 `Si <- (Ca<=0, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.3]` | #9039 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9045 `Si <- (Al<=0.2, Ba<=0, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9126, #9224 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9196, #9225 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9059 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9055, #9063, #9142, #9258 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9114 `Si <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9067 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #9283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9079 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.7) [RHS<=1.3]` | #9148, #9209, #9313 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #9085, #9210 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9093 `Si <- (Al<=0.2, Ba<=0, Ca<=3, ID<=11, K<=0, Mg<=0.4) [RHS<=1.3]` | #9094, #9234 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9228 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9097, #9133 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9099 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.3]` | #9147, #9163 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9106 `Si <- (Al<=0.7, Mg<=0.4, Na<=0) [RHS<=1.3]` | #9261 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9120 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.3]` | #9243, #9246 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9123 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9122, #9252 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9172, #9181 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9273 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9169 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9190 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9174, #9200 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9178 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9193 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.7, Type<=0) [RHS<=1.3]` | #9201, #9275 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9199 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9227, #9271 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9235 `Si <- (Al<=0.3, Ba<=2, ID<=4, K<=0.5, Mg<=0.2, Na<=0.7) [RHS<=1.3]` | #9251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9272 `Si <- (Al<=0.5, Ba<=0, K<=0, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9437, #9730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328, #9426, #9624, #9706 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9329 `Si <- (Al<=0.7, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9515 `Si <- (ID<=15, K<=1.5, Mg<=1.5, Na<=0) [RHS<=1.2]` | #9331 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9334 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.2]` | #9694, #9696 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9337 `Si <- (Ca<=2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9335, #9403, #9458, #9512, #9548 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9575 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9336, #9409, #9641 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9513 `Si <- (ID<=4, K<=0.5, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9338, #9410, #9516, #9590, #9614, #9636, #9763 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9635 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9340, #9468 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9518 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #9341, #9373, #9593 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9343 `Si <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9347, #9592 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621, #9628 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9540 `Si <- (Ca<=0, Mg<=0.9, Na<=0.3, Type<=1) [RHS<=1.2]` | #9346, #9596 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9350 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.2]` | #9587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9351 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9511 `Si <- (ID<=5, K<=0, Mg<=0, Na<=1.5) [RHS<=1.2]` | #9353, #9354, #9363, #9398, #9533, #9586 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9356 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #9495, #9677, #9679, #9692, #9712 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9757 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=0.8, Na<=0.5) [RHS<=1.2]` | #9359 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9366 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #9360, #9384, #9387, #9652, #9682, #9684, #9725 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9361, #9383 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9362 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #9643, #9770 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9480 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9364, #9645, #9646 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9650 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Na<=0.3) [RHS<=1.2]` | #9365, #9385, #9651, #9680, #9719 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9367, #9470 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9369 `Si <- (Al<=0, Na<=0.2, Type<=0) [RHS<=1.2]` | #9370, #9522 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9532 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #9374, #9375 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9649 `Si <- (Al<=0.1, Ca<=0, K<=1.5, Na<=0.3) [RHS<=1.2]` | #9378, #9379, #9388, #9681 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9415 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #9390, #9600, #9601 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9665 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #9400, #9510 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9660, #9761 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9753 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9755 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9405 `Si <- (Al<=0, ID<=5, Mg<=0.3, Na<=1.5) [RHS<=1.2]` | #9406, #9408, #9490, #9740, #9741 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9491, #9738, #9742, #9744 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9545 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9416, #9469, #9475, #9606 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9631 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9630 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9440 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9443, #9662, #9664 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9576 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0, Na<=0.5) [RHS<=1.2]` | #9441, #9613, #9737 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9704 `Si <- (Al<=0.2, Ba<=0, K<=0.4, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9659 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9748 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452, #9454 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9509 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #9456 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9461 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9695, #9698 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9465 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9466 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9502 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #9472 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9473 `Si <- (Al<=0, K<=0.4, Mg<=0.2, Na<=0.5) [RHS<=1.2]` | #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9574 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9476 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9477 `Si <- (Al<=0.1, K<=0.1, Mg<=0, Na<=0.5) [RHS<=1.2]` | #9657, #9707, #9750 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9481 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9625 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9504, #9555, #9638 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9487 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9556, #9639 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9560 `Si <- (Al<=0.1, Ca<=1, ID<=15, K<=0, Na<=0.6) [RHS<=1.2]` | #9494, #9678, #9693, #9718 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9608, #9700, #9702 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9514 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9503, #9550, #9553, #9747 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9508, #9612 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9526 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9528, #9579, #9583, #9584, #9685, #9686 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9527 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9530 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9543 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9531 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.5) [RHS<=1.2]` | #9711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9541 `Si <- (Ca<=1, Mg<=0.9, Na<=0.1, Type<=3) [RHS<=1.2]` | #9599 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9552 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0, Na<=0.4) [RHS<=1.2]` | #9561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9558 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #9564, #9756 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9746 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #9565, #9585 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9581 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9597 `Si <- (Ca<=0, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9605 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9618 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9627 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9705 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9661 `Si <- (Ba<=2, Ca<=1, ID<=14, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.2]` | #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9676 `Si <- (Al<=0.3, Ba<=2, ID<=4, K<=0.5, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10080 `Si <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1.1]` | #9777 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9784, #9792, #9870, #9896, #9911, #9915, #9960, #9966, #10008, #10029, #10081 | condizione ridondante × 11 |
| RHS=Si, soglia 1.1 | #9963 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785, #9884, #10037 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10034 `Si <- (Al<=0.2, K<=0.4, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9787, #9878 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877, #10031 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9794 `Si <- (Ca<=1, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.1]` | #9940, #10016 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9796 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9863, #9931, #9938, #10023 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9797 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #9866, #9932, #9976 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9867 `Si <- (Al<=1.2, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9801, #9806, #9936 | sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9919, #9937, #9979 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9808 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9809 `Si <- (Ca<=2, ID<=4, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9864, #9942, #9995, #10021, #10024, #10105 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9895 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.3) [RHS<=1.1]` | #9813, #9965, #10027, #10092 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #10043 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #9817 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9933 `Si <- (ID<=5, K<=0, Mg<=0, Na<=0.8) [RHS<=1.1]` | #9818, #9951, #9957, #9988, #9993, #9996, #10072 | condizione ridondante × 7 |
| RHS=Si, soglia 1.1 | #9821 `Si <- (Al<=0.1, Ca<=4, ID<=5, K<=0, Mg<=0) [RHS<=1.1]` | #9983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9822 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0.1, Mg<=0.1) [RHS<=1.1]` | #10087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #10093 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9834 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #9835, #10052 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #10046 `Si <- (Al<=0.3, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.1]` | #9838, #9856, #10088 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9839 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.1]` | #9842, #9851, #10062, #10063 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10047 `Si <- (Al<=0.1, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.1]` | #9840, #9845, #9846, #9849, #10064 | condizione ridondante × 5 |
| RHS=Si, soglia 1.1 | #9916 `Si <- (Al<=1.1, K<=0, Mg<=0, Na<=0.4) [RHS<=1.1]` | #9852, #9871, #10012, #10015, #10040 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #10090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9949 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9868 `Si <- (Al<=0, ID<=6, Mg<=0.5, Na<=0.8) [RHS<=1.1]` | #9945, #9946, #9952, #9990, #9991, #9994 | condizione ridondante × 6 |
| RHS=Si, soglia 1.1 | #10003 `Si <- (Ca<=0, K<=0.4, Mg<=0.1, Na<=0.4, Type<=1) [RHS<=1.1]` | #9872, #9873, #10006 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9874, #9893, #10082 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10035 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9891 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.7, Mg<=0, Na<=0.6) [RHS<=1.1]` | #9892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9901 `Si <- (Ca<=1, ID<=9, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #10018, #10103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9930 `Si <- (ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.1]` | #9902 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9928 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #9907, #9914 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9927 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #9910, #9955, #9982, #10010 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9917 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.7) [RHS<=1.1]` | #9973 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9987 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9923 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #9934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9924 `Si <- (Ca<=1, ID<=13, K<=0, Na<=0.2) [RHS<=1.1]` | #9929 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9954, #9964, #9967, #10002, #10028 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10044 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.1]` | #9948, #9980, #10071 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9958 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #9959, #10009 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10004 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10030 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10014 `Si <- (K<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #10036 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10057 `Si <- (Ba<=2, Ca<=1, ID<=15, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #10076, #10077 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #10084 `Si <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10248, #10389, #10436, #10437, #10439 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10110, #10116, #10134, #10179, #10198, #10257, #10496 | condizione ridondante × 7 |
| RHS=Si, soglia 1 | #10399 `Si <- (Al<=0.3, K<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10111, #10404, #10415 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10258 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #10112, #10187, #10195, #10243, #10337, #10341, #10416, #10449 | condizione ridondante × 8 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10117 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10173 `Si <- (ID<=15, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10125, #10292, #10510, #10531 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1 | #10126 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.1) [RHS<=1]` | #10276 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10129, #10165, #10354, #10516 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10174 `Si <- (ID<=2, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1]` | #10131, #10133, #10175, #10177 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10149 `Si <- (Ca<=2, ID<=15, Mg<=0, Na<=0.1) [RHS<=1]` | #10138, #10160, #10167, #10168, #10186, #10268, #10368, #10456 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10364 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #10140, #10267, #10455 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10144 `Si <- (Ca<=1, ID<=3, Mg<=0, Na<=0.6) [RHS<=1]` | #10142 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10363 `Si <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.5) [RHS<=1]` | #10143, #10270, #10454 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10440 `Si <- (ID<=14, K<=0.1, Na<=0) [RHS<=1]` | #10147, #10194, #10254, #10275, #10392, #10403, #10409, #10422, #10564 | condizione ridondante × 9 |
| RHS=Si, soglia 1 | #10151 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10169, #10390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10153 `Si <- (Ca<=3, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #10181, #10391 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10433 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10155, #10158, #10210, #10563 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10156 `Si <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.2) [RHS<=1]` | #10239, #10559 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10170 `Si <- (ID<=2, K<=1.5, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10204, #10361, #10532 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10372 `Si <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.7) [RHS<=1]` | #10199, #10201, #10324, #10327, #10328, #10332 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #10326 `Si <- (Al<=0.2, ID<=9, K<=0, Mg<=0, Na<=1.1) [RHS<=1]` | #10200, #10213, #10234, #10245, #10246, #10329, #10331 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10202 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10205 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10348, #10358 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10367 `Si <- (Al<=0, ID<=15, Mg<=0.2, Na<=0.8) [RHS<=1]` | #10206, #10330, #10381, #10543 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10207 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10484 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10380 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10209 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10545 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #10247, #10560 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10506 `Si <- (Al<=0.6, Ca<=0, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10255, #10316, #10470 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10259 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10349, #10398 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10260 `Si <- (Ca<=0, Mg<=0.1, Na<=0.3, Type<=1) [RHS<=1]` | #10299, #10338, #10418, #10423 | condizione ridondante × 4 |
| RHS=Si, soglia 1 | #10261 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10350, #10405, #10406 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10266 `Si <- (Al<=0, Na<=0, Type<=3) [RHS<=1]` | #10491, #10495 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10269 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10281 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0, Na<=0.7) [RHS<=1]` | #10322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10289 `Si <- (Al<=0.3, Ca<=1, ID<=15, K<=0, Na<=0.3) [RHS<=1]` | #10546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10395 `Si <- (Al<=0.7, K<=0, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #10290, #10396 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #10340 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1]` | #10298, #10342, #10447 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10334, #10462 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10351 `Si <- (K<=0, Mg<=0.1, Na<=0.1, Type<=1) [RHS<=1]` | #10369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10366 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1]` | #10382, #10541 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10375, #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10542 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10534 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10387 `Si <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #10457 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10493 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #10490 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10515 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10513, #10527 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10555 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10580 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #10605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10817 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #10581, #10602 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592, #10609, #10816 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10600 `Si <- (ID<=15, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10590, #10601 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #10591 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10694, #10766, #10778 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10813 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #10593, #10762, #10874 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10594 `Si <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10599, #10683, #10684, #10693, #10711, #10786 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10595 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #10606, #10723, #10767, #10771 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10596 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10607, #10611, #10620, #10659, #10689, #10728, #10740, #10779 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #10598 `Si <- (ID<=2, K<=0.5, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10604 `Si <- (ID<=2, K<=1.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #10769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10621 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #10732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10622 `Si <- (Al<=0, Ca<=4, ID<=11, K<=0, Mg<=0) [RHS<=0.9]` | #10623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10719 `Si <- (Al<=0.2, ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.9]` | #10652 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10657 `Si <- (Al<=0.8, Ca<=1, ID<=15, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #10806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10765 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #10660, #10722, #10729, #10772, #10776, #10852 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10713 `Si <- (Al<=0.2, ID<=9, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10661 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10714 `Si <- (Al<=0.3, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0.9]` | #10662 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10666 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10698, #10829, #10837, #10838 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10667 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #10754 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10671 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10710, #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10672 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #10715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10752 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #10741, #10755, #10792 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10747 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #10801 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10757 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #10782, #10794, #10796, #10812, #10867 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10764 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #10774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10777 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #10872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10787 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.9]` | #10832 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #10830 `Si <- (Al<=0.1, Mg<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #10791 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10887 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #10917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10889, #10910 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10903 `Si <- (ID<=5, K<=1.5, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #10990, #11206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #10904 `Si <- (Ca<=1, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10914, #10918 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11103 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #10905, #10912, #10915, #10921, #11080, #11202 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10916 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11181, #11186 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11094 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #10946, #10959, #11013, #11059, #11065, #11164, #11219 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #10947, #10948, #10949, #10951, #11099, #11125 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #10950 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #11031 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10954 `Si <- (Al<=0.2, Ba<=0, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.8]` | #10988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10955 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #11123, #11124, #11168 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #11180 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #10970, #11000, #11088, #11187 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #11067 `Si <- (Al<=0.5, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.8]` | #10972, #11105 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10989 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #11024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11072 `Si <- (Al<=0.1, ID<=11, Mg<=0, Na<=0.6) [RHS<=0.8]` | #10992, #11025, #11085 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11014 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #11016, #11057, #11063, #11165 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11069 `Si <- (Al<=0, ID<=8, Mg<=0.1, Na<=0.6) [RHS<=0.8]` | #11019, #11074, #11076, #11199 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11081 `Si <- (Al<=0.1, ID<=8, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #11022, #11030 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11070 `Si <- (Al<=0.1, ID<=7, Mg<=0, Na<=0.7) [RHS<=0.8]` | #11028, #11029 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #11058 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #11157 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11064 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #11116 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11211, #11212 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #11093 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #11216 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11117 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11131 `Si <- (Al<=0.2, Ba<=0, ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #11169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11225 `Si <- (Al<=0.1, ID<=15, Na<=0) [RHS<=0.7]` | #11248, #11250, #11275, #11289, #11304, #11305, #11309, #11311, #11317 | condizione ridondante × 9 |
| RHS=Si, soglia 0.7 | #11228 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.1) [RHS<=0.7]` | #11233, #11249, #11258, #11259, #11273, #11274, #11314, #11315, #11316 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.7 | #11266 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #11245, #11276, #11279, #11290 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #11263 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #11284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11264 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #11277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11267 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #11280, #11285, #11286 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #11297 `Si <- (Al<=0.2, ID<=13, Mg<=0, Na<=0.1) [RHS<=0.7]` | #11299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11384 `Si <- (ID<=1, K<=0, Na<=0.1) [RHS<=0.6]` | #11323, #11330 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #11325 `Si <- (Ca<=1, ID<=1, K<=0.1, Na<=0.1) [RHS<=0.6]` | #11331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11341 `Si <- (Al<=0.1, ID<=15, K<=1.3, Na<=0) [RHS<=0.6]` | #11333, #11335, #11340, #11343, #11345, #11346, #11347, #11350, #11354, #11355, #11356, #11363, #11365, #11367, #11376, #11387, #11388, #11390, #11392, #11393, #11396, #11398, #11402, #11407, #11409, #11410 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.6 | #11352 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #11337, #11360, #11364 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #11382 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #11373, #11374, #11403 | condizione ridondante × 3 |
| RHS=Si, soglia 0.5 | #11427 `Si <- (Al<=0.2, Ba<=0, ID<=13, Mg<=0.1, Na<=0) [RHS<=0.5]` | #11415, #11429, #11445, #11460, #11461, #11469, #11470, #11481, #11488, #11492, #11493, #11495 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 3 |
| RHS=Si, soglia 0.5 | #11436 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #11450, #11452, #11463, #11482, #11498 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11608, #11617, #11618, #11679 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11682 `K <- (Al<=1.5, Ca<=2, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11609, #11611, #11621, #11655, #11677 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11625, #11628, #11629, #11642, #11658, #11664 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11647 `K <- (Ca<=2, ID<=15, Na<=0.6, Type<=1) [RHS<=1.5]` | #11612, #11648 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11614 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616, #11656 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11620 `K <- (Ba<=1, Ca<=2, Na<=1.4, Type<=0) [RHS<=1.5]` | #11619 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11668 `K <- (Al<=0.6, Ca<=7, Na<=0) [RHS<=1.5]` | #11624, #11626, #11627, #11662, #11666, #11674 | sbilanciata × 4; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11630, #11636, #11637, #11653 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11644 `K <- (Al<=0.8, Ba<=1, ID<=4, Type<=0) [RHS<=1.5]` | #11631, #11635 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11632 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11673 `K <- (Al<=0.5, Ca<=4, ID<=4) [RHS<=1.5]` | #11634, #11646 | sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11640 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.4) [RHS<=1.5]` | #11639 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11688 `K <- (Ca<=2, ID<=10, Na<=0.5) [RHS<=1.5]` | #11650, #11652, #11686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11657, #11663 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11685 `K <- (Al<=0.3, Na<=0.1) [RHS<=1.5]` | #11665, #11667 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11678 | condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11689 `K <- (Fe<=0, ID<=2, Na<=0.2) [RHS<=1.4]` | #12186 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11808, #11837, #11959, #11998, #12032 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11696 `K <- (Al<=1.4, ID<=3, Na<=0.1) [RHS<=1.4]` | #11691, #11996, #12185 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11692 `K <- (Al<=1.4, ID<=15, Na<=0) [RHS<=1.4]` | #12179, #12182 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11693 `K <- (Al<=0.6, ID<=7, Na<=0.1) [RHS<=1.4]` | #11737, #11782, #12175 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11870, #11980, #11993 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11742 `K <- (Ca<=2, Mg<=1.5, Na<=0.9, Si<=1.2) [RHS<=1.4]` | #11697, #11698, #11739, #11745, #11772, #11773, #11774, #11815, #11816, #11887, #11954, #11970, #12010, #12023, #12028, #12044, #12046, #12054 | condizione ridondante × 11; sbilanciata × 7 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11714, #11754, #11761, #11829, #11853, #11969, #11971, #11973, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12065 `K <- (Al<=1.1, Mg<=0.7, Na<=0.6, Type<=3) [RHS<=1.4]` | #11700, #11701, #11760, #12068, #12090, #12117 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11702, #11732, #11826, #12029, #12048 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12103 `K <- (Al<=1, Ca<=4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #11703 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12094 `K <- (Al<=0.4, Ca<=3, Mg<=1.3, Na<=0.5) [RHS<=1.4]` | #11704, #11817, #12169 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12092 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Na<=1) [RHS<=1.4]` | #11705, #11975, #12062 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11706 `K <- (Al<=0.4, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11708, #11771, #11823, #11866, #11958, #12024, #12031, #12121, #12166 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11710 `K <- (Al<=0.6, Na<=0, Si<=1.5) [RHS<=1.4]` | #11918, #11926, #11950, #11957, #11964, #11968, #12013, #12014, #12056 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11712 `K <- (ID<=2, Si<=0.6) [RHS<=1.4]` | #11717, #11794, #11961, #11972, #12171, #12177, #12187 | condizione ridondante × 7 |
| RHS=K, soglia 1.4 | #12086 `K <- (Ca<=2, ID<=15, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11715, #11731, #11827, #11846, #11878, #11889, #11960, #12005, #12009, #12084, #12172 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11864, #11865 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11974 `K <- (Al<=0.5, Ca<=2, Mg<=1.4, Type<=1) [RHS<=1.4]` | #11722, #11751, #11753, #11814, #11885, #11976, #12167 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11967 `K <- (Ca<=4, Fe<=0, ID<=4, Na<=1.5, Si<=1.5) [RHS<=1.4]` | #11723, #11836, #11867, #11938 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11725, #11828, #11840, #11845, #11888, #12006, #12007, #12008, #12033 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11948 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11839 `K <- (Ca<=3, ID<=15, Na<=1, Si<=0.2) [RHS<=1.4]` | #11729, #12087 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11730, #11812, #11942 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11733, #12049, #12089 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11734 `K <- (Al<=0.8, Ba<=1, ID<=4, Na<=0.3) [RHS<=1.4]` | #11780, #11807, #11906 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.4 | #11736 `K <- (Al<=0.2, Ba<=1, ID<=4, Na<=1.2) [RHS<=1.4]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11738 `K <- (Al<=0.8, Si<=0.1, Type<=0) [RHS<=1.4]` | #11917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #12096, #12101, #12147, #12148 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11743 `K <- (Ca<=5, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=1.4]` | #11747, #12149, #12150 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #11744, #12153 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11770 `K <- (Al<=0.7, Mg<=0.1, Si<=0.6) [RHS<=1.4]` | #11746 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12066, #12098, #12122, #12155 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11749, #11752, #11824, #12027, #12045, #12072, #12141 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11755, #11820, #11943, #11985 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11758 `K <- (Al<=1.5, Ca<=2, Si<=0.1) [RHS<=1.4]` | #11756, #12088 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12136 `K <- (Ca<=2, Na<=1.2, Si<=0.5) [RHS<=1.4]` | #11757, #11895, #12071 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11763, #11855, #11940, #11944, #11951, #12081, #12158, #12160 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11764 `K <- (Al<=0.7, Mg<=0.3, Si<=0.4) [RHS<=1.4]` | #12082, #12152 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11766 `K <- (Al<=0.6, Mg<=0.7, Si<=0.4) [RHS<=1.4]` | #11892, #12050, #12157 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11767 `K <- (Al<=0.1, Mg<=0.4, Si<=1.5) [RHS<=1.4]` | #12159 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #11769, #12097, #12151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11907 `K <- (Al<=0.6, Ca<=2, ID<=15, Na<=0.6) [RHS<=1.4]` | #11775, #11997 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11776 `K <- (Ba<=1, Ca<=2, ID<=9, Si<=0.8) [RHS<=1.4]` | #11803, #11804, #12034 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11849 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.2) [RHS<=1.4]` | #11777, #11929, #11932 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11851 `K <- (Al<=1.1, Fe<=0, ID<=2, Na<=1.5) [RHS<=1.4]` | #11778, #11806, #11890, #11903, #11930, #11931 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11979 `K <- (Fe<=0, ID<=3, Na<=0.3, Si<=1.5) [RHS<=1.4]` | #11779, #11805, #11848, #11868 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11989 `K <- (ID<=4, Mg<=1.5, Si<=1.4) [RHS<=1.4]` | #11781, #11796, #11810, #11860, #11882, #11911, #12124, #12126, #12183 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11784 `K <- (Al<=1.1, ID<=7, Mg<=1, Na<=0.3) [RHS<=1.4]` | #11783, #11788, #11902, #11933, #11934, #11935, #11962 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11785, #11842 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11786, #11791, #11793, #11881, #12085, #12127 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787, #12181 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #11789, #11879, #11912, #11978, #11992, #12036, #12083, #12170 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11790 `K <- (Al<=1.1, ID<=9, Mg<=0.7, Na<=1.5) [RHS<=1.4]` | #11792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12000 `K <- (Al<=0.7, Ca<=4, ID<=3) [RHS<=1.4]` | #11795, #11800, #11869, #11871, #12123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797, #11914, #11937, #12073, #12129, #12130 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11798 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11799, #11880, #11987 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11872 `K <- (Al<=0.4, ID<=4, Mg<=1.4) [RHS<=1.4]` | #11801, #11873, #12001, #12002, #12132 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11811 `K <- (Al<=0.2, ID<=7, Si<=0.2, Type<=0) [RHS<=1.4]` | #11913, #11977 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11897 `K <- (Al<=0.6, Ca<=3, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #11813, #12025, #12118 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #12079 `K <- (Al<=0.4, Mg<=0.7, Si<=1.5, Type<=4) [RHS<=1.4]` | #11818, #12021, #12060 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11819 `K <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=1.3) [RHS<=1.4]` | #11822, #11886, #11941, #12091 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11896 `K <- (Al<=0.5, Ca<=2, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #11821, #11894 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12116 `K <- (Mg<=0.7, Na<=1.5, Si<=1.4, Type<=1) [RHS<=1.4]` | #11830, #11834, #12053, #12057, #12063, #12064, #12078, #12080, #12114, #12115 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11832, #11833, #12075, #12076, #12077 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12093 `K <- (Al<=0.4, Ca<=6, Mg<=0.7, Na<=0.5) [RHS<=1.4]` | #11835, #12163, #12164 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11884 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11999 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11852 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.4) [RHS<=1.4]` | #11847, #12030 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11859, #12043 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11861 `K <- (Ca<=5, ID<=2, Si<=1.4) [RHS<=1.4]` | #11983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #11909, #12125, #12133 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #11928, #12146, #12165 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11919 `K <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1.4]` | #12019, #12022, #12110, #12135 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12143 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11922 `K <- (Al<=0.4, Mg<=0.7, Na<=0.3) [RHS<=1.4]` | #12144 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11936 `K <- (Al<=0.6, Ba<=1, Ca<=2, ID<=10, Type<=0) [RHS<=1.4]` | #12035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11946, #11947, #11949, #11953 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12137 `K <- (Ca<=2, Na<=1.5, Si<=0.4) [RHS<=1.4]` | #12026 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12120 `K <- (Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=1.4]` | #12051 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12119 `K <- (Mg<=0.4, Na<=0.6, Si<=1.2, Type<=3) [RHS<=1.4]` | #12052, #12067 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12059 `K <- (Al<=1.1, Mg<=0.7, Na<=0.3, Type<=3) [RHS<=1.4]` | #12069, #12113 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12070 `K <- (Al<=1, Mg<=0.4, Na<=0, Type<=5) [RHS<=1.4]` | #12100, #12162 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12099 `K <- (Al<=1, Ca<=3, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #12105, #12106, #12154, #12161 | sbilanciata × 4 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12104, #12109 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12168 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12190 `K <- (Al<=0.8, Mg<=0.4, Si<=0) [RHS<=1.3]` | #12198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12191, #12196, #12204 | condizione ridondante × 3 |
| RHS=K, soglia 1.3 | #12195 `K <- (Ba<=1, Mg<=0.4, Na<=0, Si<=0.1) [RHS<=1.3]` | #12203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12207 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Si<=1.5) [RHS<=1.2]` | #12238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12277 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12209, #12235, #12245, #12278 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12246 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12211, #12215, #12224 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12212 `K <- (Al<=0.5, Na<=1.5, Si<=0) [RHS<=1.2]` | #12221, #12223, #12244 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12216 `K <- (Al<=0.5, Ca<=5, Si<=0) [RHS<=1.2]` | #12217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12234, #12265 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12220 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #12240 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12222 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #12261, #12266, #12267 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12228 `K <- (Al<=0.4, Ca<=1, Na<=1.5, Si<=1.3) [RHS<=1.2]` | #12230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12231 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12254, #12257, #12271, #12273 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12279 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=1.1]` | #12298, #12339, #12411 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #12381 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12365 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Si<=1) [RHS<=1.1]` | #12281, #12311, #12312, #12329, #12375, #12384, #12385, #12414, #12415, #12416 | condizione ridondante × 10 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12282, #12290, #12299, #12300, #12301, #12305, #12306, #12307, #12331, #12334, #12335, #12358, #12361, #12369, #12374, #12392, #12393, #12395, #12410 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12284 `K <- (Al<=0.2, Na<=1.5, Si<=0) [RHS<=1.1]` | #12310, #12324, #12446 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12319 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12287 `K <- (Al<=1.5, Ba<=0, Si<=0.1) [RHS<=1.1]` | #12435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12438 `K <- (Ca<=1, Na<=0.4, Si<=1.5) [RHS<=1.1]` | #12288, #12332, #12389, #12390, #12399, #12412, #12413, #12431 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #12378 `K <- (Ca<=1, Mg<=1.5, Na<=0.7) [RHS<=1.1]` | #12289, #12328, #12330, #12396, #12426, #12437, #12439 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12447 `K <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12291, #12317, #12421, #12452 | sbilanciata × 4 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12418 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12294 `K <- (Ba<=1, Mg<=0.4, Na<=0.4, Si<=0, Type<=5) [RHS<=1.1]` | #12295, #12296 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12336, #12338, #12391, #12394, #12397, #12398, #12417, #12433 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383, #12406 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12360, #12428 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12314, #12341, #12441, #12450 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12445 `K <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #12315, #12442, #12444 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12448 `K <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12318, #12443, #12451 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12364 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1.1]` | #12320, #12321, #12337, #12367, #12377 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12323 `K <- (Al<=0.6, Mg<=0.7, Na<=0.3, Si<=0, Type<=5) [RHS<=1.1]` | #12348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12327, #12436 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12434 `K <- (Ba<=2, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.1]` | #12333, #12432 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12342 `K <- (Al<=0.5, Ca<=3, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12343 `K <- (Al<=0.4, Ca<=3, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #12344, #12408, #12409 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12346, #12380 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12429 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #12355, #12362, #12423 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12455 `K <- (Al<=0, Na<=0.1) [RHS<=1.1]` | #12371 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12387 `K <- (Ba<=0, Na<=0.7, Si<=0.1) [RHS<=1.1]` | #12379, #12400 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12405 `K <- (Al<=0.8, Ba<=2, Ca<=1, Na<=0.1) [RHS<=1.1]` | #12424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12419 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.5) [RHS<=1.1]` | #12420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12463 `K <- (Ba<=0, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1]` | #12456, #12462, #12478, #12479, #12480, #12519, #12522, #12559, #12560, #12608, #12609, #12639, #12640, #12646, #12650, #12676, #12682, #12689, #12698, #12699 | condizione ridondante × 17; sbilanciata × 3 |
| RHS=K, soglia 1 | #12576 `K <- (Ca<=1, Mg<=1.5, Si<=1.2) [RHS<=1]` | #12457, #12469, #12470, #12474, #12484, #12485, #12513, #12516, #12537, #12538, #12539, #12553, #12555, #12614, #12615, #12671, #12675, #12696 | condizione ridondante × 18 |
| RHS=K, soglia 1 | #12458 `K <- (Al<=1.5, Ba<=0, Ca<=2, Na<=1.5, Si<=0.7, Type<=3) [RHS<=1]` | #12683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12459, #12460, #12507, #12540, #12623, #12687 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12619 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=1.2, Type<=3) [RHS<=1]` | #12461, #12688 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12464, #12467, #12506, #12514, #12534, #12596, #12622, #12666, #12667, #12715 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12523, #12561, #12641, #12643, #12701 | condizione ridondante × 7 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12657 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12471, #12476, #12551, #12552, #12554, #12563, #12616, #12637, #12673 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 1 | #12472 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #12509, #12548 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473, #12483, #12558 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12713 `K <- (Ba<=1, Ca<=1, Si<=1.4, Type<=0) [RHS<=1]` | #12475, #12505, #12664, #12665 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1 | #12575 `K <- (Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1]` | #12477, #12580, #12581, #12582, #12638, #12659, #12660, #12661, #12670, #12674, #12693, #12694, #12705 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12492, #12566, #12611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12500, #12501, #12587, #12588, #12598, #12600, #12625, #12632, #12635 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #12486 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.5) [RHS<=1]` | #12520, #12562, #12679 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12488 `K <- (Al<=1.5, Ca<=2, Si<=0) [RHS<=1]` | #12718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12719 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #12489, #12703, #12716 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12490 `K <- (Al<=0.3, Ca<=0, Si<=1.4) [RHS<=1]` | #12530 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12491 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12597 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=1.5, Type<=1) [RHS<=1]` | #12493, #12633, #12651 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #12569 `K <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #12494, #12589, #12599, #12605 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12511 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=0.2, Type<=3) [RHS<=1]` | #12496, #12515, #12617 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12497, #12618 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12502, #12504, #12544, #12631, #12634, #12658 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12508 `K <- (Al<=1.5, Ba<=0, Ca<=1, Mg<=0.7, Type<=1) [RHS<=1]` | #12535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12524 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=1) [RHS<=1]` | #12521, #12607, #12610, #12644, #12681 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #12692 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1.4) [RHS<=1]` | #12525, #12584, #12663, #12668, #12691 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12585 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #12526, #12624 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12704 `K <- (Ca<=1, Si<=0.5, Type<=1) [RHS<=1]` | #12528, #12529 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12531 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=12, Na<=0.5, Si<=1.4) [RHS<=1]` | #12532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12543 `K <- (Al<=1.1, Ba<=0, Mg<=1.3, Na<=0.6, Type<=3) [RHS<=1]` | #12656 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12546 `K <- (Al<=0.9, Ba<=0, Mg<=1.3, Na<=1.1, Type<=1) [RHS<=1]` | #12545, #12547, #12620, #12652, #12653, #12654, #12655, #12684 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 1 | #12697 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #12556, #12565 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12564 `K <- (Al<=0.4, Ca<=1, ID<=15, Na<=1.4) [RHS<=1]` | #12572, #12710, #12712 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12628 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12586, #12590, #12591, #12601, #12602, #12613 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #12709 `K <- (Al<=1.4, Ba<=0, Ca<=1, ID<=12) [RHS<=1]` | #12577, #12578, #12642, #12647, #12648, #12649, #12677, #12680, #12706, #12711 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 1 | #12583 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.5) [RHS<=1]` | #12594, #12621 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12603 `K <- (Ba<=0, Ca<=5, Mg<=0.3, Na<=0.8, Si<=1.3) [RHS<=1]` | #12592, #12593, #12606 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12685 `K <- (Al<=1.3, Ba<=0, Mg<=1.3, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #12629, #12630, #12686 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12700, #12707 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12723 `K <- (Ca<=0, ID<=13, Na<=1.5) [RHS<=1]` | #12708, #12724 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12754, #12791, #12927, #12928, #12930, #12964, #12965, #12970 | condizione ridondante × 10 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12727, #12728, #12743, #12748, #12749, #12750, #12751, #12752, #12755, #12759, #12772, #12801, #12802, #12804, #12809, #12813, #12834, #12835, #12837, #12843, #12844, #12845, #12903, #12904, #12905, #12908, #12945, #12946, #12948, #12950, #12952, #12988, #12990, #12991, #12993, #13001, #13002, #13014, #13015, #13016 | condizione ridondante × 39; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12817 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1, Type<=1) [RHS<=0.9]` | #12729, #12933, #12975 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12999 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=1.2) [RHS<=0.9]` | #12731, #12797, #12799, #12816, #12818, #12821, #12827, #12829, #12830, #12831, #12832, #12931, #12974, #13017 | condizione ridondante × 14 |
| RHS=K, soglia 0.9 | #12744 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #12732, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12918 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.9, Type<=3) [RHS<=0.9]` | #12733, #12760, #12762, #12778, #12917 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12806 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #12734, #12814, #12876, #12896, #12914 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12923 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=15, Na<=1) [RHS<=0.9]` | #12737, #12741, #12889, #12925, #12926, #12971 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12957 `K <- (Al<=0.4, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.9]` | #12738, #12769, #12884, #12910, #12941 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739, #12776, #12794, #12826, #12887, #12888, #12963, #12968, #12998 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #13006, #13010 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12885, #12912, #13008 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #12863 `K <- (Ca<=0, Mg<=0.7, Si<=1.5) [RHS<=0.9]` | #12756, #12758, #12833, #12864, #12883, #12902, #12907, #12920, #12938, #12985, #12986, #13000, #13018 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.9 | #12947 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #12757, #12803, #12807, #12808, #12810, #12836, #12838, #12839, #12849, #12961, #12977, #12982, #12992, #12995, #12996 | sbilanciata × 8; condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #13012 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=0.9]` | #12761, #12779, #12987, #12989, #13013 | sbilanciata × 5 |
| RHS=K, soglia 0.9 | #12764 `K <- (Ba<=0, Mg<=0.2, Na<=1.5, Si<=1, Type<=2) [RHS<=0.9]` | #12869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12765, #12766, #12773, #12774, #12942, #13009 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12767, #12867, #12872, #12873, #12874, #12919 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #13004 `K <- (Ca<=0, Si<=1.5, Type<=0) [RHS<=0.9]` | #12770, #12771, #12911 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12775 `K <- (Ba<=0, Ca<=2, Na<=1, Si<=1.5, Type<=0) [RHS<=0.9]` | #12886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12780, #12800, #12819, #12871, #12881, #12897, #12916 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12783 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12811, #12958 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #13019 `K <- (Ca<=0, Na<=0.6, Si<=1.4) [RHS<=0.9]` | #12785, #12953, #12954 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12786, #12787, #12789, #12790, #12853 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12846 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.8, Type<=1) [RHS<=0.9]` | #12792, #12847, #12850, #12851, #12890, #12921, #12924, #12969 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12795, #12796, #12855, #12858, #12859, #12984 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #12979 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=1) [RHS<=0.9]` | #12805, #12820, #12848, #12865, #12866, #12878, #12898, #12901, #12956, #12981 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12812, #12842, #12994 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12822 `K <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=0.6, Type<=3) [RHS<=0.9]` | #12935, #12976 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12823 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #12936, #12937 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12951 `K <- (Ca<=1, Na<=1.5, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12962 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12955 `K <- (Al<=1.2, Ca<=1, Si<=0.5, Type<=1) [RHS<=0.9]` | #12841, #12943, #12944 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12854 `K <- (Al<=0.5, Ca<=1, ID<=15, Na<=0.9) [RHS<=0.9]` | #12922 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12892 `K <- (Ba<=0, Ca<=6, Mg<=0.4, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12868, #12893 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12870 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1, Si<=1) [RHS<=0.9]` | #12895, #12899, #12932 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12959 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #12980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12983 `K <- (Al<=1.2, Ba<=2, Ca<=1, Si<=0.4) [RHS<=0.9]` | #12997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13007 `K <- (Ba<=1, Ca<=3, Si<=0, Type<=3) [RHS<=0.9]` | #13011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13023 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #13581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13087, #13147, #13452, #13453, #13484, #13485, #13495 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13048, #13049, #13230, #13252, #13253, #13258, #13259, #13338, #13426 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13026 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13027, #13050, #13051, #13052, #13086, #13144, #13260 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13029, #13053, #13056, #13066, #13085, #13152, #13232, #13254, #13255, #13256, #13339, #13342, #13423, #13424, #13493, #13494, #13524, #13525, #13559 | condizione ridondante × 17; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13455 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #13030, #13106, #13146, #13151, #13157, #13160, #13243, #13247, #13257, #13290, #13337, #13425, #13436, #13437, #13483, #13545 | condizione ridondante × 16 |
| RHS=K, soglia 0.8 | #13033 `K <- (Al<=0.4, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13191 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13034 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #13316 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13276 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #13037, #13039, #13042, #13091, #13128, #13215, #13299, #13300, #13313, #13315, #13363, #13383, #13497, #13499, #13500 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13572 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13038, #13070, #13073, #13210 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13404 `K <- (Al<=0.8, Ba<=0, Na<=1, Si<=0.2, Type<=3) [RHS<=0.8]` | #13040, #13498 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13041, #13518 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13539 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #13043, #13288, #13469, #13477 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13044, #13077, #13080, #13081, #13082, #13097, #13139, #13202, #13387, #13458, #13471, #13517 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #13481 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #13045, #13075, #13186, #13188, #13192, #13212, #13371, #13400, #13409 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13150 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.8]` | #13046, #13064, #13149, #13289, #13336, #13434, #13451 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13335 `K <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #13047, #13065, #13229 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13556 `K <- (Ba<=0, Mg<=0.1, Si<=1.4, Type<=0) [RHS<=0.8]` | #13055, #13068, #13193, #13414, #13416 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13528 `K <- (Ca<=1, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13060, #13061, #13346, #13527 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13579 `K <- (Ca<=1, ID<=15, Na<=0.5) [RHS<=0.8]` | #13062, #13227, #13345, #13526 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13063, #13143, #13182, #13226, #13532 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13505 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.3) [RHS<=0.8]` | #13071, #13078, #13234, #13293, #13294, #13376, #13475 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13301 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #13072, #13214, #13324, #13373 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13074 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #13465 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13211 `K <- (Al<=1.1, Ba<=0, Mg<=0.5, Na<=0.3, Type<=5) [RHS<=0.8]` | #13076, #13134, #13222 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13171, #13295 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13393 `K <- (Ca<=0, Mg<=0.5, Na<=1.3) [RHS<=0.8]` | #13088, #13388, #13422, #13473, #13509, #13510, #13537 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13089 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #13203, #13216, #13274, #13275, #13302, #13312, #13367, #13370, #13419, #13463, #13464, #13504 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13207, #13297, #13309, #13311, #13350, #13368, #13369, #13374, #13377, #13386, #13420, #13457, #13503 | condizione ridondante × 13 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13574 `K <- (Ba<=0, ID<=4, Na<=1.4, Si<=1.4) [RHS<=0.8]` | #13093, #13340, #13413 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13096 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13568 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13098 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #13265, #13443, #13454, #13540, #13547, #13580 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13332 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13099, #13102, #13165, #13417, #13512 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13100, #13514 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13101, #13204, #13209, #13217, #13303, #13304, #13382, #13533, #13567 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13399 `K <- (Ca<=1, Mg<=0.2, Si<=1.4, Type<=0) [RHS<=0.8]` | #13103, #13104, #13390 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13105, #13341, #13343 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169, #13506 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13306 `K <- (Al<=1.2, Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.9) [RHS<=0.8]` | #13114, #13116, #13305, #13353, #13496 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13115, #13298, #13355 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13466 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #13117, #13140, #13141, #13351 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13118, #13125, #13127 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13560 `K <- (Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.8]` | #13119, #13555 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13219 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=0.8]` | #13120, #13131, #13132, #13221, #13308, #13323, #13352, #13459, #13462, #13501 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13347 `K <- (Ba<=0, Ca<=2, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13121, #13126, #13208, #13220, #13310, #13384, #13421, #13460, #13461 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13133, #13206, #13319, #13320, #13358, #13359, #13364 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13129 `K <- (Ba<=0, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13557 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #13135, #13136, #13137, #13194, #13195, #13348 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13142, #13196, #13239, #13402, #13411, #13516 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13145 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #13148, #13488, #13489 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154, #13448 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13159 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #13450 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13161, #13548 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13200 `K <- (Ca<=1, ID<=7, Si<=1.4) [RHS<=0.8]` | #13163, #13285, #13582, #13583 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13164 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #13438 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13327 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=1.3) [RHS<=0.8]` | #13166, #13330, #13468 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13224, #13241, #13242 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13168 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13174, #13236, #13408 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13172 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #13536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175, #13429 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13263, #13486 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13440 `K <- (Al<=1.4, Ba<=0, Ca<=2, ID<=11, Na<=0.8) [RHS<=0.8]` | #13177, #13178, #13244, #13246, #13250, #13428, #13490, #13492 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13251 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.5, Si<=1.4) [RHS<=0.8]` | #13179, #13180, #13245, #13334, #13344, #13427, #13435, #13439, #13487, #13491 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13187, #13190, #13307, #13317, #13401, #13406, #13482 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13199 `K <- (Ca<=1, ID<=15, Si<=0.3) [RHS<=0.8]` | #13201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13213 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #13314, #13372, #13379 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13218, #13375, #13378 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13223 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13240, #13472 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13553 `K <- (Al<=0.5, Ca<=1, ID<=13, Mg<=0.2) [RHS<=0.8]` | #13228 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13476 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #13233, #13235, #13292, #13507 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13282 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=1.1) [RHS<=0.8]` | #13267, #13431, #13449 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13268 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.4) [RHS<=0.8]` | #13281, #13432 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13269 `K <- (Al<=0.4, Ca<=1, ID<=13, Na<=1) [RHS<=0.8]` | #13270, #13286, #13433, #13550, #13552 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13356 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13283, #13543 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13287 `K <- (Ca<=0, Si<=0.3) [RHS<=0.8]` | #13392, #13467, #13570 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13357 `K <- (Ba<=0, Ca<=6, Mg<=0.4, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13296, #13361 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13561 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13318 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13354 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.8, Si<=1.3) [RHS<=0.8]` | #13321, #13385 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13366 `K <- (Al<=1.1, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #13322, #13325, #13360, #13381 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13326 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #13362 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13328 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13398 `K <- (Ca<=1, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13349 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13391, #13511, #13515, #13534, #13563, #13564, #13565 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13405 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13418 `K <- (Ba<=0, Na<=1.1, Si<=0) [RHS<=0.8]` | #13478 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13542 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #13430 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13523 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13445 `K <- (Al<=0, Ca<=1, ID<=13) [RHS<=0.8]` | #13541 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13474 `K <- (Al<=0.5, Ca<=4, Si<=0, Type<=4) [RHS<=0.8]` | #13479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13535 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #13513, #13566, #13569 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13519 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13522 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14003 `K <- (Ba<=0, Fe<=0, ID<=5, Mg<=1.3, Si<=0.9) [RHS<=0.7]` | #13585, #13685, #14198 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13586, #13592, #14004, #14218 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14119 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=4, Na<=1.5) [RHS<=0.7]` | #13587, #13588, #13681, #13682, #13684, #13740, #13968, #14005, #14086, #14089, #14279, #14281 | sbilanciata × 9; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13744 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #13589, #13748, #14075, #14090 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14197 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13593 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=15, Si<=0.3) [RHS<=0.7]` | #13779 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13637 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.4) [RHS<=0.7]` | #13594, #13742, #14076, #14221 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13739 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13595, #14199 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990, #14200, #14201 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13600 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.5) [RHS<=0.7]` | #13598, #14202 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13607, #13804, #13891, #14127, #14132 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14133 `K <- (Al<=0.8, ID<=8, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #13608, #13702 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13745 `K <- (Ca<=1, ID<=15, Si<=0.1) [RHS<=0.7]` | #13609, #13610, #13700, #13703, #13721, #13803, #13849, #13892, #14128, #14131 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #13875 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #13611, #13725, #13731, #14059, #14269, #14283 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13947 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #13612, #13667, #13737, #13768, #13879, #13989, #14041, #14243, #14270, #14277, #14295 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13613, #13615, #13616, #13618, #13727, #13728, #13729, #13749, #13752, #13753, #13770, #13772, #13939, #14112, #14157, #14168, #14208, #14209, #14210, #14240 | condizione ridondante × 20 |
| RHS=K, soglia 0.7 | #13963 `K <- (Al<=0.1, Ba<=0, Mg<=1.3, Na<=1.5) [RHS<=0.7]` | #13614, #13617, #13726, #13730, #13771 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14276 `K <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=0.7]` | #13619, #13910, #13933, #14022 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14025 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #13620, #13676, #13782, #13980, #14098, #14153, #14298 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13629, #13789, #13790, #13889, #13901, #13950 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13622 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13631, #13672, #13900, #13949, #13976, #14007, #14077 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13781 `K <- (Ba<=0, Ca<=1, ID<=4, Type<=0) [RHS<=0.7]` | #13623, #13634, #13650, #13651, #13654, #13656, #13678, #13755, #13785, #13854, #13902, #13903, #13945, #13951, #13975, #14026, #14050, #14110, #14124, #14126, #14151, #14186, #14230, #14249, #14255, #14299 | condizione ridondante × 21; sbilanciata × 5 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624, #14232 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13632 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13625, #13627, #13977, #13982, #13983 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13633 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=0.7]` | #13626, #14260 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13679, #13895, #13978, #13995, #14080, #14148, #14192, #14193 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13894 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13630, #13798, #13799 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13923 `K <- (Ca<=1, ID<=4, Si<=1.4, Type<=0) [RHS<=0.7]` | #13641, #13763, #13851, #13897, #14258, #14303 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14239 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Si<=0.8, Type<=0) [RHS<=0.7]` | #13647, #14044, #14242 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14231 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #13648, #13652, #13653 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14049 `K <- (Ba<=0, Ca<=2, ID<=2, Na<=1.1) [RHS<=0.7]` | #13649, #13680, #13788, #13816, #13953, #13979, #14027, #14123, #14187, #14317 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13655 `K <- (Al<=1.4, Ba<=0, ID<=15, Na<=0) [RHS<=0.7]` | #14190, #14320 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13657, #13956, #13957, #14174, #14203 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14117 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13658, #13958, #13959, #14017 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13659, #14045, #14247 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13660, #13954, #13955, #13961, #14102, #14292, #14293 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13914 `K <- (Al<=0.6, Ba<=0, Na<=1, Si<=0) [RHS<=0.7]` | #13661, #13662, #13775, #13936, #14066, #14096 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13754 `K <- (Al<=1.4, Ba<=0, ID<=1) [RHS<=0.7]` | #13663, #13670, #13746, #13831, #13872, #14234, #14257, #14326 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14011 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #13665, #13928, #13931, #13987, #14144, #14265, #14266 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #14039 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #13666, #14038, #14241 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13668, #13882, #14040, #14237, #14268 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14037 `K <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0.2, Type<=0) [RHS<=0.7]` | #13669, #14238 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13974, #14184 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13675 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13674, #13820, #14259, #14297 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13683 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #14120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13871 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #13686, #13688, #13741, #13810, #13811, #13812, #13873, #13946, #13991, #14324, #14327 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687, #13747, #13783, #14217 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13689 `K <- (Ba<=0, Si<=0, Type<=0) [RHS<=0.7]` | #13818, #13964, #14013, #14316 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13720 `K <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13691, #13719 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13921 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #13692, #13718, #13898, #14302 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13693 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14081, #14252 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14304 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.5) [RHS<=0.7]` | #13694, #13696, #14145 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13695 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14095 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13711, #13948, #13952, #14094, #14109 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13777 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13710, #13911 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13712 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13762, #13766, #13896 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13732 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14069 `K <- (Al<=0.4, Ca<=1, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13733, #13769, #13905, #14158 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14063 `K <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.5) [RHS<=0.7]` | #13735 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736, #13919 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13764 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13765, #13767, #13848, #14052 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14108 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #13773, #13774, #13912 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13792 `K <- (Ba<=0, ID<=7, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13786, #13787, #13887, #14229 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13793 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13794 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13888, #14078 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13800 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13797, #13801, #13893, #13981, #13984, #13985, #13986, #14006 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802, #13825 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14318 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13806, #13817 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14134 `K <- (Al<=0.8, ID<=6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13807, #13809 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13813 `K <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #14233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #14121, #14122, #14125, #14319 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13822 `K <- (Al<=0, Ca<=1, ID<=13, Si<=1.5) [RHS<=0.7]` | #14262 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13826 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.5) [RHS<=0.7]` | #13823, #14261 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13832 `K <- (Ca<=0, Si<=0.1) [RHS<=0.7]` | #14014, #14021, #14058, #14274 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13926 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=1) [RHS<=0.7]` | #13833, #14010, #14263, #14264, #14328 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13834 `K <- (Ca<=0, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #14116 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13943, #14286 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13836 `K <- (Ca<=2, Mg<=1.5, Si<=0) [RHS<=0.7]` | #13842, #13866, #13884, #13913, #13934, #13935, #14138 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13837 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #13909, #14036, #14136, #14140, #14159, #14163, #14164, #14167, #14176, #14183, #14205 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14285 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #13838, #13858, #13862, #13916 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13839, #13886, #14139, #14143 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14114 `K <- (Al<=0.3, Ca<=1, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #13841, #13877, #14113, #14169, #14236, #14284 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14185 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=1.3, Na<=1.1) [RHS<=0.7]` | #13855, #13973, #14079, #14149, #14188, #14189, #14256 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13859 `K <- (Al<=0.6, Ba<=0, Na<=1, Si<=0.2, Type<=2) [RHS<=0.7]` | #13857, #13906, #13908 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860, #13918 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14097 `K <- (Al<=0.1, Na<=0.4, Si<=0.2, Type<=1) [RHS<=0.7]` | #13863, #14072 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13867 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #13941, #13942, #14056, #14068 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14028 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #13869, #13874, #14064, #14104, #14282, #14287, #14296 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13876, #13997, #14046, #14226, #14272 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13878 `K <- (Al<=0.4, Ca<=1, Si<=0.2, Type<=4) [RHS<=0.7]` | #14115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13993 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #13881, #14271, #14273 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14170 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #13904, #14161, #14171, #14179, #14211, #14213 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #14165 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.3) [RHS<=0.7]` | #13907, #14155, #14177 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13924 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.3) [RHS<=0.7]` | #13927, #14008 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14009 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #13925, #13930 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14019 `K <- (Ca<=1, Mg<=1.5, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13932, #14015, #14023, #14275 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13938 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #14278, #14291 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13944 `K <- (Ca<=0, Si<=0.3, Type<=0) [RHS<=0.7]` | #14031, #14032, #14043, #14047, #14225 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14118 `K <- (Al<=1.1, Ca<=1, Mg<=0.5, Si<=0.3) [RHS<=0.7]` | #13960 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13967 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Na<=0.4, Si<=1.5) [RHS<=0.7]` | #14280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13972 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #14245 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14216 `K <- (Ca<=0, Fe<=0, Si<=0.3) [RHS<=0.7]` | #13992, #14018, #14057, #14062, #14311, #14313 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14054, #14055, #14288 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14030 `K <- (Al<=0.2, Ca<=0, Si<=1.3) [RHS<=0.7]` | #14065 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14053 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.7]` | #14035, #14162, #14173, #14180, #14212, #14214, #14244, #14248 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14294 `K <- (Ca<=2, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #14042, #14099, #14101 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14060 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14178 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #14070 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14074 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #14085, #14087, #14088 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14254 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=15, Na<=0.6) [RHS<=0.7]` | #14082, #14084 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14093 `K <- (Al<=0.6, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #14091, #14092 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14322 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #14130 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14172, #14181, #14204, #14207, #14215 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14141 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #14137, #14160, #14206 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14314 `K <- (Ca<=2, Na<=0.4, Si<=0) [RHS<=0.7]` | #14142 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14156 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #14182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14698 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14329 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15332 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #15193 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #15383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14332 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #14574, #14872, #14883, #15374 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14333 `K <- (Al<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14578, #14862, #14865, #14886 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #15369 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14627, #14782, #15337, #15344 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14337 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14344, #14800, #14803, #14924, #15201, #15355 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15331 `K <- (Ca<=1, Na<=0, Si<=1.5) [RHS<=0.6]` | #14338, #14375, #14459, #14462, #14623, #14625, #14691, #14726, #14931, #15035, #15041, #15164, #15199, #15200 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14339 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14633, #14701, #15076, #15339 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #15357, #15359 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14341 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #14921, #14987 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15256 `K <- (Al<=0, Ca<=1, Mg<=1.5, Na<=0.5) [RHS<=0.6]` | #14345, #14374, #14450, #14451, #14620, #14692, #15034, #15208 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14346 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14509 `K <- (Al<=1.1, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #14347, #14515, #15210 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14710 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #14349, #14351, #14368, #14656, #14685, #14844, #14854, #14867, #15174 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #14353 `K <- (Al<=0.5, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14350, #14369 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14646 `K <- (Al<=0.2, Ca<=2, ID<=12, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14352, #14357, #14480, #14648 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14655, #15124 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14356, #14645, #14996, #15001 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14687 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14358, #14363, #14481, #14482, #14599, #14647, #14653 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14836 `K <- (Ba<=1, ID<=13, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14359, #15003 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15250 `K <- (Ca<=1, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #14362, #14831, #15000 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14364, #14483, #14654, #14770 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14365, #14366, #14370, #14414, #14644, #14838, #14840, #15173 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14417 `K <- (Al<=0, Ba<=0, Mg<=1.3, Type<=3) [RHS<=0.6]` | #14371, #14560, #15053, #15145, #15146, #15257 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14372 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #14418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15255 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #14373, #14454, #14458, #14624, #14695, #14777, #15033 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945, #15261 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14377, #14465, #14898 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14378 `K <- (Al<=0.2, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14702, #15065, #15163 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14379 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14389, #15030, #15108 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14380 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14401, #14402, #14814, #14827 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14487 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #14381, #14387, #14530, #14537, #14612, #14725, #14853, #14855, #14887, #15077, #15080, #15096, #15234, #15238, #15266, #15286, #15336, #15351 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14412, #14826, #15175, #15180, #15287 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14523 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #14384, #14403, #14448, #14464, #14478, #14581, #14594, #15107, #15177 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #14521 `K <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.3) [RHS<=0.6]` | #14385, #14392, #14463, #14858, #15224 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14889 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #14386, #14842, #15366 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14534 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #14388, #14686, #14712, #15098, #15252, #15376 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14817 `K <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=0.6]` | #14390, #14396, #14411, #14413, #14819, #15047 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14841 `K <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #14391, #14839 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14393 `K <- (Al<=0.5, Ba<=0, ID<=13, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14407, #14408, #14409, #14410 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14586 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14394, #14397, #15225 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14395 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14416, #14579, #14818 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14589 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #14398, #14399, #15016, #15018, #15228 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14585 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #14400, #14582, #14822, #14823, #15011, #15019, #15178 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15021 `K <- (Al<=1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=0.6]` | #14404, #14405, #14406, #15044, #15045, #15046 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14415 `K <- (Al<=1.3, Ba<=0, ID<=4, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.6]` | #14771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14716, #14717, #14719, #15086, #15133, #15137 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14722, #14723, #14942, #15036, #15057, #15091, #15260 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14422 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #14460, #15386 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #14425, #15244, #15272 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14429 `K <- (Ca<=1, ID<=4, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14426, #14675 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15245 `K <- (Ca<=1, ID<=4, Mg<=0.3, Si<=1.4) [RHS<=0.6]` | #14427, #14766, #15232 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14430 `K <- (Ca<=1, ID<=3, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14671, #15280 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14593 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.1) [RHS<=0.6]` | #14433, #14473, #14676, #14680, #14885, #15025, #15368, #15377 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14434 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #15027 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14436 `K <- (Ca<=2, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14587 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.3) [RHS<=0.6]` | #14437, #14851, #14918, #15023, #15267 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14485 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #14438, #14981, #15079, #15165, #15207 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14439 `K <- (Al<=0.6, Ba<=0, Si<=0, Type<=3) [RHS<=0.6]` | #14518, #14520, #14621, #15141, #15149 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14913 `K <- (Ca<=1, Mg<=1.2, Si<=0) [RHS<=0.6]` | #14440, #14491, #14492, #14504, #14567, #15151 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14541 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14514, #15084, #15221 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14591 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #14446, #14468, #14469, #15008, #15105, #15126, #15167, #15365 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15081 `K <- (Al<=0.4, Ba<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #14447 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14452 `K <- (Al<=0, Ba<=1, Ca<=1, Na<=1.4, Type<=0) [RHS<=0.6]` | #14455, #14741, #14742, #15078, #15093, #15188 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14453, #14457, #14660, #14697 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14461 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #14536, #14565, #14790, #14796, #14922, #15156 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14466 `K <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0) [RHS<=0.6]` | #14501, #14894 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14467 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #14590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14470 `K <- (Al<=1.4, Ba<=0, ID<=13, Na<=0) [RHS<=0.6]` | #14471, #14592, #14672, #14678, #14815, #14884, #15026, #15118, #15168, #15360, #15361, #15373 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14472, #14812, #15024 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14476 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #14577, #14608, #14864, #14879 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14846 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14613 `K <- (Ba<=1, ID<=2, Na<=0.1) [RHS<=0.6]` | #14479, #14595 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14488 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #14631 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14489 `K <- (Ca<=0, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=0.6]` | #14519, #15058 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14912 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14490 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15099 `K <- (Ba<=0, Na<=0.3, Si<=0) [RHS<=0.6]` | #14493, #14494, #14547 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14495 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14496 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14498, #14505, #14517, #14808, #15212, #15213, #15307, #15308, #15310 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14497, #14936, #14938, #14953, #15037 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14915 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #14499 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14500, #14626, #14729, #14787, #15155, #15202 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #15220 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14503 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14906, #14970, #15338, #15340 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14506 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15222 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15296 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Na<=1.3, Si<=0.4) [RHS<=0.6]` | #14508, #14928, #15094 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14510 `K <- (Al<=1.1, Ca<=1, Mg<=0.2, Si<=0.7, Type<=0) [RHS<=0.6]` | #14513, #15209, #15211 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #15301 `K <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14511, #14743, #14755, #15325, #15326 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #14512, #14516, #15305, #15306 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14522 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #14820, #14821, #14835, #15106, #15109, #15229 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #15082 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14785, #15061, #15062, #15071, #15074 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14538 `K <- (Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=0) [RHS<=0.6]` | #14540, #15083, #15181, #15183, #15191 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14539 `K <- (Ba<=0, Mg<=0.1, Na<=1.1, Si<=0.8, Type<=0) [RHS<=0.6]` | #14558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542, #14658, #15060 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14914 `K <- (Ca<=2, Mg<=1, Si<=0) [RHS<=0.6]` | #14543, #14544, #14555, #14568, #14793, #14795, #14892, #14926, #15051, #15059, #15066, #15068, #15069, #15070, #15092, #15140, #15142, #15144, #15150, #15153, #15154, #15239, #15265, #15283, #15284, #15285, #15289 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14890 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14545, #14754, #15198, #15216 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14984 `K <- (Ba<=0, Ca<=5, Mg<=0, Na<=0.8, Si<=0.8) [RHS<=0.6]` | #14550, #14943, #14946, #14947, #14948, #14950, #14986, #15189 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14663, #15217 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14728 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14794 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14792 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14733, #15073 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15333 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #14554, #14798 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15215 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14556, #14746, #14749 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15054 `K <- (Al<=0.3, Ca<=0, Mg<=0.4, Type<=3) [RHS<=0.6]` | #14557, #14559, #15055 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14562 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #15067 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14563 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #14902, #15345, #15350 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954, #14960 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14575 `K <- (Al<=0.8, ID<=3, Mg<=1.5, Na<=0.2) [RHS<=0.6]` | #15372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14576 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #14833 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14583 `K <- (Al<=0, Ba<=0, ID<=15, Mg<=1.3) [RHS<=0.6]` | #14849, #14917, #15095, #15113, #15226, #15269 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14584 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #15022, #15029, #15278 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15295 `K <- (Al<=1, Ca<=1, ID<=8, Mg<=0.2, Na<=1.5) [RHS<=0.6]` | #14596, #14847 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14597 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.5) [RHS<=0.6]` | #14848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15275 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #14598, #15227 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14767 `K <- (Al<=1, Ca<=1, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14600, #14758, #14769, #14993 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14602 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #14707, #15160, #15161, #15378, #15385 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15090 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=0.6]` | #14604, #14606, #14929, #14935, #15302, #15303 | sbilanciata × 6 |
| RHS=K, soglia 0.6 | #14971 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=0.6]` | #14605, #14735, #14737, #14738, #14934, #14939, #14972, #15040, #15088, #15184, #15185, #15187 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=K, soglia 0.6 | #14893 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #14607, #14951, #14983, #14985, #15038, #15039, #15101 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14609 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #14703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14617 `K <- (Al<=0, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=0.6]` | #14932, #15299 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #15204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14635 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14980, #15323, #15342 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15246 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14638, #14666, #14764, #14995, #15291 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14639, #14642, #14824, #14997, #15020, #15120, #15170, #15292 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14670 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14640 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14643 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #15123, #15125 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14650 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14651, #14869, #15364 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14652 `K <- (Al<=0.8, Ca<=3, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15341 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14659, #15311 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15206 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #14667, #15248 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14673 `K <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14843, #15172 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15375 `K <- (Ba<=1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14683, #14880 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15363 `K <- (Ba<=1, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14684, #14881 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14874, #15176 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15121 `K <- (Al<=0.7, Ba<=0, Ca<=2, ID<=6, Na<=0.3) [RHS<=0.6]` | #14689, #15014, #15171 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14958 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14699, #14957 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14700 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14780, #14959, #15192 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14704 `K <- (Ba<=1, Fe<=0, ID<=3, Na<=0.2, Si<=1.5) [RHS<=0.6]` | #14705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14715 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #14714, #15087, #15134, #15135, #15136, #15182, #15190 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14941 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.6]` | #14720, #14949, #15089 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14732 `K <- (Al<=0.5, Na<=1.5, Si<=0, Type<=3) [RHS<=0.6]` | #15143, #15233, #15236, #15241 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15186 `K <- (Al<=1, Ba<=0, Mg<=0, Na<=1.2, Si<=1.5, Type<=1) [RHS<=0.6]` | #14736 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14850 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14744 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14745, #14747, #14778, #14783, #15194, #15214, #15218 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14963 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #14748, #15195, #15315 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15075 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #14750, #15072 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14752, #14753, #14967, #15196, #15197, #15319 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15249 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #14757, #14761, #14765, #14991, #15293 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #14992 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #14759, #14760, #14994 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15294 `K <- (Al<=0.7, Ca<=1, ID<=6, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #14762, #14763 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14768 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #15007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #14916, #15102 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14779 `K <- (Al<=0.8, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #14781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15158 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14786, #14788, #15219 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14791 `K <- (Ba<=0, Na<=1.3, Si<=0, Type<=0) [RHS<=0.6]` | #14797, #15237, #15281, #15346, #15362 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14927, #15297 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14923, #14930, #15298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14809 `K <- (Al<=1.1, Ca<=1, Mg<=0, Si<=0.3) [RHS<=0.6]` | #15309 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #15259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15009 `K <- (Al<=1, Ba<=0, ID<=8, Mg<=0.2, Na<=0.8) [RHS<=0.6]` | #14816, #14825, #15010, #15012, #15017 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #14828 `K <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14829 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #15005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14830 `K <- (Ba<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14832, #14834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14990 `K <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=0.6]` | #14856, #15380 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14876 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14878 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14877, #15371 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14888 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #15367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14900 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14955, #14956, #14961 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14964, #14975, #15312 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15052 `K <- (Ba<=1, Mg<=0.1, Si<=0) [RHS<=0.6]` | #14905, #14907, #15264, #15329, #15330 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14909 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #15352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14911 `K <- (Ca<=0, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #15103, #15254 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15300 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #14933, #14937, #15304 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14962 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14966 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #15318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14968 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #15322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15343 `K <- (Al<=0.7, Mg<=0.4, Na<=0, Si<=0.5) [RHS<=0.6]` | #14976 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15013 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=0.6]` | #15015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15116 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=5, Na<=0.6) [RHS<=0.6]` | #15028, #15117, #15119, #15169 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15223 `K <- (Ba<=2, Ca<=1, Na<=0.6, Si<=0) [RHS<=0.6]` | #15063, #15064, #15235, #15240 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15130 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #15268, #15274 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15353 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15324 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15663 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #15387, #15391, #15442, #15453, #15499 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15388 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #15414, #15415, #15441, #15443, #15488, #15489, #15497, #15520, #15537, #15538, #15621, #15647, #15648 | condizione ridondante × 13 |
| RHS=K, soglia 0.5 | #15389 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #15455, #15491, #15510, #15638, #15657 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #15595 `K <- (Al<=0.1, Ca<=1, ID<=8, Mg<=1.5, Na<=0.2) [RHS<=0.5]` | #15392, #15435, #15503, #15526, #15530 | sbilanciata × 5 |
| RHS=K, soglia 0.5 | #15656 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15394, #15528, #15600, #15618, #15629, #15654 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #15419 `K <- (Ca<=1, ID<=8, Mg<=1.5, Na<=0) [RHS<=0.5]` | #15395, #15432, #15456, #15494, #15498, #15500, #15501, #15502, #15521, #15544, #15548, #15620, #15626, #15655 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 6 |
| RHS=K, soglia 0.5 | #15637 `K <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.1) [RHS<=0.5]` | #15396, #15428, #15591 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15649 `K <- (Al<=0.5, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15532, #15539, #15622 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15402 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #15478, #15558, #15580, #15604, #15608, #15634 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15602 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #15403, #15467, #15578 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #15469 `K <- (Al<=0, Ba<=0, ID<=15, Si<=0.2) [RHS<=0.5]` | #15408, #15409, #15440, #15473, #15511, #15512, #15525, #15527, #15593, #15596, #15667, #15669 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15486 `K <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0) [RHS<=0.5]` | #15422 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15462 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15424, #15463, #15465, #15570, #15606, #15632 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15425 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #15471, #15553, #15554 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15545 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #15429, #15457, #15522, #15599, #15615, #15624 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #15433 `K <- (Al<=1.1, Ba<=0, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15495, #15611 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15434 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #15612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15464 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #15605, #15633 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15490 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4) [RHS<=0.5]` | #15581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15492 `K <- (Al<=0, ID<=8, Mg<=1.3, Na<=0.5) [RHS<=0.5]` | #15524, #15643, #15645, #15652 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15506 `K <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=0.5]` | #15569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15547 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15531, #15625, #15653 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15603 `K <- (Al<=0.8, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15619 `K <- (Al<=0.7, ID<=15, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #15630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15628 `K <- (Ba<=1, ID<=15, Na<=0, Si<=0.3) [RHS<=0.5]` | #15659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15664 `K <- (Ca<=0, ID<=6, Na<=0.2) [RHS<=0.5]` | #15639 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15670 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #15875 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15672 `K <- (Al<=0, ID<=8, Na<=0.1) [RHS<=0.4]` | #15877 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #15675 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #15789, #15791, #15824, #15826 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #15678 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15805, #15806, #15809, #15810, #15811 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #15761 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #15681, #15685, #15722, #15723, #15724, #15768, #15770 | condizione ridondante × 7 |
| RHS=K, soglia 0.4 | #15682 `K <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #15735, #15873 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.4 | #15688 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #15778, #15814, #15856 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #15721 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #15797, #15803, #15872 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15772 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #15876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15808 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=1.5, Si<=0.1, Type<=0) [RHS<=0.4]` | #15828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15819 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15847 `K <- (Al<=0.4, Mg<=0.2, Na<=0, Si<=0.1) [RHS<=0.4]` | #15851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15888 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #15908, #15921, #15947 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #15893 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15927, #15929, #16025 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15899 `K <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15928 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15983 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15900, #15917, #15918, #16007, #16009, #16016, #16032 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #16033 `K <- (Al<=0, ID<=15, Na<=0.4, Si<=0.2) [RHS<=0.3]` | #15901, #15926, #15930, #15953, #15956, #15971, #16022, #16027, #16035 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15912 `K <- (Al<=0, Ba<=0, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #15933, #15984 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15938 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #15942, #15974 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15958 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #16020, #16031 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15985 `K <- (Al<=0, Ca<=1, ID<=15, Si<=0.2, Type<=0) [RHS<=0.3]` | #16015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #16144 `K <- (Al<=0, ID<=8, Mg<=1.5, Na<=0.1) [RHS<=0.2]` | #16062, #16065, #16066, #16178, #16181, #16264, #16268, #16270 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #16225 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #16169, #16171 | condizione ridondante × 2 |
| RHS=Ca, soglia 11 | #16482 `Ca <- (Fe<=15) [RHS<=11]` | #16479, #16481, #16483, #16484 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #16490 `Ca <- (Type<=4) [RHS<=10]` | #16487, #16488 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16493, #16502, #16505 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16494, #16503, #16507 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #16497 `Ca <- (Mg<=1.5, Si<=1.5) [RHS<=9]` | #16496, #16499 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #16498 `Ca <- (Ba<=0, Na<=1.5) [RHS<=9]` | #16501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16504 `Ca <- (Al<=1, Si<=1.5) [RHS<=9]` | #16506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16532 `Ca <- (Al<=1, Na<=1.3) [RHS<=8]` | #16510, #16520, #16525 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16534 `Ca <- (K<=1.5, Si<=0.7) [RHS<=8]` | #16511 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16536 `Ca <- (K<=1.2, Si<=1.5) [RHS<=8]` | #16512, #16513, #16515, #16519, #16524, #16528, #16535 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16514 `Ca <- (Al<=1.5, Ba<=0, Si<=1.5) [RHS<=8]` | #16516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16537 `Ca <- (Al<=0.6, Mg<=1.5) [RHS<=8]` | #16521, #16527, #16538 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16530 `Ca <- (Na<=1.5, Type<=2) [RHS<=8]` | #16526, #16533 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16539 `Ca <- (Al<=0.4, ID<=15, Na<=0.7) [RHS<=7]` | #16540, #16558, #16559 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16585, #16610, #16627 | condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #16628 `Ca <- (Na<=1.5, Si<=1.5, Type<=2) [RHS<=7]` | #16542, #16601 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16544, #16548, #16584, #16586, #16608, #16614 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16577 `Ca <- (K<=1, Si<=1.1, Type<=4) [RHS<=7]` | #16549, #16561, #16573, #16574, #16602, #16611 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16551 `Ca <- (Ba<=0, K<=1, Si<=1.1) [RHS<=7]` | #16554, #16557, #16600 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16552 `Ca <- (Ba<=0, K<=1.5, Si<=0.7) [RHS<=7]` | #16556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16619 `Ca <- (Al<=0.2, ID<=15, K<=0.4) [RHS<=7]` | #16560 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16566 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16572 `Ca <- (Al<=1.5, Si<=0.7, Type<=4) [RHS<=7]` | #16578, #16603 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16575 `Ca <- (ID<=13, K<=0.3) [RHS<=7]` | #16576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16579 `Ca <- (K<=1.5, Na<=0) [RHS<=7]` | #16589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16609 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #16587, #16617, #16625 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16612 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16594, #16597 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16596 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #16598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16618 `Ca <- (Al<=0.5, ID<=15, K<=0.2) [RHS<=7]` | #16620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16683, #16756 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16633 `Ca <- (Al<=0.8, Na<=1.4, Si<=0.5) [RHS<=6]` | #16632, #16674, #16754, #16808 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16771 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16686 `Ca <- (K<=0, Si<=1.1, Type<=4) [RHS<=6]` | #16636, #16765 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16639 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #16671, #16699, #16733, #16766, #16793 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16640 `Ca <- (Al<=0.7, K<=0.1, Si<=1.1) [RHS<=6]` | #16757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16641 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #16642, #16647 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16645, #16646 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16678 `Ca <- (Ba<=1, Mg<=1.5, Si<=0.2) [RHS<=6]` | #16648, #16716, #16720, #16812 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16649, #16803 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16650 `Ca <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=6]` | #16709, #16711, #16712, #16786 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16651, #16654, #16695, #16721, #16722, #16726, #16732, #16734, #16744, #16762, #16764, #16782, #16788 | condizione ridondante × 13 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16653 `Ca <- (Al<=1.5, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=6]` | #16780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16656 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16657 `Ca <- (Al<=0.7, K<=1.3, Na<=1.2, Si<=1.5) [RHS<=6]` | #16659, #16661, #16663, #16723 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16773 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #16658, #16664, #16777 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16774 `Ca <- (K<=0.5, Na<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16665, #16666, #16719, #16763 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16770 `Ca <- (K<=1.3, Na<=0.5, Si<=1) [RHS<=6]` | #16662 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16778 `Ca <- (K<=0.3, Na<=1.5, Si<=0.9) [RHS<=6]` | #16667, #16767, #16775, #16800 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16784 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=1.5) [RHS<=6]` | #16672 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16748 `Ca <- (Al<=0.7, Na<=1.5, Si<=1.5, Type<=0) [RHS<=6]` | #16673, #16749 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16675 `Ca <- (Ba<=0, K<=1.5, Na<=1, Si<=0.8) [RHS<=6]` | #16735, #16740, #16781 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16731 `Ca <- (ID<=15, K<=1, Na<=1, Si<=1.5) [RHS<=6]` | #16677, #16693, #16729, #16730 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16680 `Ca <- (Al<=0.5, Na<=0, Type<=4) [RHS<=6]` | #16758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16682, #16725, #16783 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16689 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #16790 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16694 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.6) [RHS<=6]` | #16761, #16776 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16701 `Ca <- (Al<=0.1, ID<=15, Si<=1.5) [RHS<=6]` | #16791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16704 `Ca <- (Al<=0.6, ID<=15, Si<=0.4) [RHS<=6]` | #16707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16802 `Ca <- (Al<=1, ID<=11, Na<=1.5, Si<=1.5) [RHS<=6]` | #16708, #16710 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16714, #16746 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16715 `Ca <- (Ba<=0, Na<=0.3, Si<=1.2) [RHS<=6]` | #16810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16728 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16736 `Ca <- (Al<=1, Ba<=0, Na<=1.4, Si<=0.6) [RHS<=6]` | #16742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16737 `Ca <- (Al<=0.8, Ba<=0, Na<=0.5, Si<=1.5) [RHS<=6]` | #16747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16738 `Ca <- (Al<=0.7, Ba<=0, Na<=1.2, Si<=1.5) [RHS<=6]` | #16739, #16741 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16750 `Ca <- (Al<=0.6, Na<=1.5, Si<=1.5, Type<=1) [RHS<=6]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16751 `Ca <- (Al<=1, Na<=1.4, Si<=0.6, Type<=1) [RHS<=6]` | #16752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16753 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16798 `Ca <- (Al<=0.3, K<=0.5, Si<=1.1, Type<=4) [RHS<=6]` | #16768, #16769, #16799 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16794 `Ca <- (Al<=0.7, K<=0.3, Si<=1.5, Type<=0) [RHS<=6]` | #16796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16854 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #16814, #17113 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16815 `Ca <- (Al<=0.5, ID<=13, Na<=0) [RHS<=5]` | #16816, #17114, #17194 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16817, #16960 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16818 `Ca <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=5]` | #17116, #17192 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16832 `Ca <- (Al<=0.4, Na<=1.3, Si<=0.1) [RHS<=5]` | #16822, #17041 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17057 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #16824 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #16825, #16863, #17147, #17184 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #17081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16827 `Ca <- (Al<=0.7, Na<=1.4, Si<=0) [RHS<=5]` | #17007, #17020 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17110 `Ca <- (Al<=0, Mg<=1.5) [RHS<=5]` | #16828, #17061, #17148 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #17076 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16992 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #16830, #16853, #16917, #16932, #17019 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16831 `Ca <- (Al<=0.5, Na<=1.2, Si<=0.1) [RHS<=5]` | #16943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16836, #16838, #16871, #16883, #16884, #16907, #16908, #16910, #16911, #16926, #16955, #16999, #17000, #17002, #17013, #17014, #17017, #17056, #17094, #17098, #17107, #17175, #17197, #17198, #17199 | condizione ridondante × 25 |
| RHS=Ca, soglia 5 | #16904 `Ca <- (Al<=0.5, Mg<=1.5, Type<=1) [RHS<=5]` | #16837, #17096, #17097, #17196 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16842 `Ca <- (Mg<=1.5, Si<=1.4, Type<=1) [RHS<=5]` | #16901, #16905, #17092, #17143, #17160, #17165, #17168 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16886 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #16843, #16870, #16906, #16909, #16924, #17106, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16844 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #17154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16997 `Ca <- (Al<=1, Mg<=1.5, Na<=0.3) [RHS<=5]` | #16845, #16897 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16846 `Ca <- (Ba<=0, K<=0.3, Si<=0) [RHS<=5]` | #16847, #16866, #16893, #16918, #16922, #17003, #17046 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16848 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Na<=0.9, Si<=1.5) [RHS<=5]` | #16973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17178 `Ca <- (Ba<=0, ID<=12, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16851, #16852 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16975 `Ca <- (Al<=0.8, ID<=15, Na<=0.4, Si<=0.6, Type<=1) [RHS<=5]` | #16850, #16875 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16856, #16874, #16974, #17131 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #17127, #17179 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16859, #16860, #16862 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #16861, #17047 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16864 `Ca <- (Al<=0, Na<=1.5, Type<=0) [RHS<=5]` | #16867, #16964, #16996 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16925 `Ca <- (Al<=0.9, K<=1, Mg<=1.5, Si<=0.6) [RHS<=5]` | #16869, #17109 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17016 `Ca <- (Al<=1, Ba<=0, Mg<=1.5, Si<=1.5) [RHS<=5]` | #16872, #17001, #17015, #17075 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16962 `Ca <- (Al<=0.5, ID<=15, K<=0.1) [RHS<=5]` | #16873, #16978, #17055 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17010 `Ca <- (ID<=15, K<=0.5, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17089, #17187 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16981 `Ca <- (Al<=0.8, ID<=11, Na<=0.4, Si<=1.5) [RHS<=5]` | #16877, #16976, #16977, #17128, #17132 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #16878, #17172 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17049 `Ca <- (K<=0.3, Na<=1.5, Si<=0.5, Type<=0) [RHS<=5]` | #16890, #16892, #17052 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17124, #17126, #17170, #17181, #17182 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17071, #17171, #17173 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16898 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #17159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16899 `Ca <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=5]` | #16930, #16994, #17156 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #16902, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16903 `Ca <- (Al<=0.1, Mg<=1.5, Type<=4) [RHS<=5]` | #16947, #16998 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17133 `Ca <- (Al<=0.4, Ba<=0, Na<=0.5, Si<=0.9) [RHS<=5]` | #16912, #17024 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17134 `Ca <- (Al<=0.5, Ba<=0, Na<=0.4, Si<=0.7) [RHS<=5]` | #16913, #17021 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17135 `Ca <- (Al<=0.4, Ba<=0, Na<=0.9, Si<=0.7) [RHS<=5]` | #16914, #17026 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16916 `Ca <- (Al<=0.3, Na<=1.5, Si<=1.5, Type<=0) [RHS<=5]` | #16972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16920 `Ca <- (Al<=0.5, Na<=0.9, Si<=0.3, Type<=1) [RHS<=5]` | #17140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16993 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #16921, #16923 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16927, #16958, #17101, #17103 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16929 `Ca <- (K<=1.2, Na<=0.6, Si<=0.2) [RHS<=5]` | #17031, #17033 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #17037, #17038 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17023, #17032 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #17022, #17029 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16937 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #17030 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16940 `Ca <- (K<=0.3, Na<=0.8, Si<=1) [RHS<=5]` | #16938, #16941, #17035, #17036, #17039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16939 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #17034 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16944 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5) [RHS<=5]` | #16945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16946 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16957, #16991, #17095, #17145 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #17093 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=5]` | #16954, #17105, #17144, #17146, #17163, #17169, #17176 | sbilanciata × 7 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16959 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16990, #17054 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16967 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #16969, #16970, #16971 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16979 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16985, #17193 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17011 `Ca <- (ID<=15, K<=0.4, Si<=0.3) [RHS<=5]` | #16988 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16995 `Ca <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=5]` | #17080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17004 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #17065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17112 `Ca <- (Al<=0.3, K<=0, Mg<=1.5) [RHS<=5]` | #17008, #17040, #17043 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17018 `Ca <- (Al<=0.3, K<=1.2, Na<=1.5, Si<=0.5) [RHS<=5]` | #17136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17027 `Ca <- (Al<=0.4, K<=0.4, Na<=0.9, Si<=1.4) [RHS<=5]` | #17042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17125 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.3) [RHS<=5]` | #17028, #17139 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17050 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #17051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #17100 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17067 `Ca <- (K<=1.5, Mg<=0, Na<=0.5) [RHS<=5]` | #17158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17070 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.4) [RHS<=5]` | #17157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #17141, #17142 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17079 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #17137 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17082 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #17088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130, #17185 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17202 `Ca <- (Al<=0, ID<=9, Na<=1.5) [RHS<=4]` | #17251, #17409, #17539, #17540, #17595 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17205, #17439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17442 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0) [RHS<=4]` | #17206, #17220, #17499 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17208 `Ca <- (Al<=0.8, Na<=0.7, Si<=0) [RHS<=4]` | #17370, #17533 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17476, #17592, #17596 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17535 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #17210, #17365, #17431, #17577 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17211 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #17594 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17432 `Ca <- (Na<=0.1, Si<=0.2, Type<=4) [RHS<=4]` | #17212, #17366, #17536 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17216 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #17284, #17332, #17356, #17557, #17560, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17217, #17254, #17417, #17422, #17471, #17548 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17575, #17606, #17645 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17477 `Ca <- (Al<=0.1, K<=0.2, Na<=1.3, Si<=0.2) [RHS<=4]` | #17221, #17287, #17349, #17516 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17514 `Ca <- (Al<=0, Ba<=0, Na<=1, Si<=0.5, Type<=3) [RHS<=4]` | #17225 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17404 `Ca <- (Al<=0.2, ID<=15, Na<=1.2, Si<=0.5) [RHS<=4]` | #17227, #17228 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17229 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Na<=1.5, Si<=0.3) [RHS<=4]` | #17271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17317 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #17230, #17259, #17394, #17520, #17626 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17231, #17260, #17396 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17658 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17237 `Ca <- (Al<=0.6, Ba<=0, ID<=15, Na<=0.9, Si<=0.3) [RHS<=4]` | #17402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17369 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #17238, #17368, #17371, #17475, #17478, #17480, #17486 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17397, #17398, #17399, #17400 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17403 `Ca <- (Al<=0.1, ID<=11, Na<=0.3, Si<=1.4) [RHS<=4]` | #17241, #17316, #17408, #17502, #17504 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17243, #17498, #17500 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17245 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #17393, #17435, #17519 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17638 `Ca <- (Ba<=0, Mg<=1.5, Si<=1.4, Type<=2) [RHS<=4]` | #17246, #17278, #17342, #17445, #17459, #17461, #17464, #17467, #17468, #17529, #17531 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17247, #17249, #17250, #17456, #17466, #17532 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17637 `Ca <- (Ba<=2, Mg<=1.2, Si<=1.4, Type<=2) [RHS<=4]` | #17248, #17276, #17280, #17283, #17321, #17326, #17333, #17335, #17337, #17338, #17339, #17358, #17360, #17362, #17443, #17444, #17447, #17450, #17451, #17469, #17501, #17510, #17530, #17543, #17544, #17555, #17556, #17561, #17564, #17666, #17668, #17669, #17671, #17672 | condizione ridondante × 21; sbilanciata × 13 |
| RHS=Ca, soglia 4 | #17601 `Ca <- (Al<=1.2, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=4]` | #17252, #17274, #17277, #17322, #17324, #17563, #17654 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17255 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.6, Si<=1.2, Type<=5) [RHS<=4]` | #17258 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17256, #17472 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17424 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=4]` | #17257, #17621 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17583 `Ca <- (ID<=15, K<=1.5, Na<=1, Si<=0.2) [RHS<=4]` | #17262, #17263, #17265, #17266, #17267, #17268 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #17269 `Ca <- (Al<=0.6, ID<=12, K<=1.5, Na<=1.5, Si<=0.3) [RHS<=4]` | #17401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17582 `Ca <- (ID<=15, K<=0.3, Na<=1.5, Si<=0.3) [RHS<=4]` | #17270, #17272 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17336 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.5, Type<=4) [RHS<=4]` | #17273, #17275, #17357, #17457, #17527, #17558, #17667 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17279 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=4]` | #17473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17551 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #17281, #17511, #17550 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17465 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #17282 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17285 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #17334, #17363, #17610 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17485 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #17286, #17299, #17352, #17484 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17301, #17302, #17492 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17345, #17354, #17355 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17303, #17304, #17306, #17487 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17350 `Ca <- (Al<=0.3, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17291, #17305, #17347 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17392 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=4]` | #17293 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17488 `Ca <- (K<=0.3, Na<=1.1, Si<=0.9, Type<=0) [RHS<=4]` | #17294 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297, #17495 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17308 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17313 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #17315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17374 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #17314, #17597 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17427, #17602, #17620 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17617 `Ca <- (Mg<=1.2, Na<=1, Si<=0.5, Type<=2) [RHS<=4]` | #17323, #17327, #17328, #17559, #17565, #17619, #17649, #17652 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17330 `Ca <- (K<=1.3, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=4]` | #17325, #17446, #17545, #17598, #17611, #17615, #17636 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17567 `Ca <- (ID<=14, K<=0.1, Na<=1.1) [RHS<=4]` | #17329, #17580, #17656 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17391, #17604, #17640 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17341, #17344, #17462, #17643, #17646, #17647 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17384 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]` | #17361, #17380, #17382, #17553, #17605, #17641, #17642, #17655, #17670 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17483 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17546 `Ca <- (K<=0.2, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=4]` | #17375, #17379 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17376 `Ca <- (Ba<=1, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17385 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17387, #17388, #17562, #17603, #17644, #17653 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17395, #17629 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17538 `Ca <- (Al<=0.7, ID<=15, Si<=0) [RHS<=4]` | #17410, #17412, #17413, #17541, #17542, #17665 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17414 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=4]` | #17415, #17622, #17623 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17428 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=4]` | #17425, #17474 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17429 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17458 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #17448, #17449, #17460, #17528 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588, #17634 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17479 `Ca <- (Al<=0.3, K<=0, Na<=1.3, Si<=0.4) [RHS<=4]` | #17481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17503 `Ca <- (Al<=0.1, ID<=15, K<=0.2, Na<=1.5) [RHS<=4]` | #17632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17505, #17586 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17506, #17574, #17587 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17569 `Ca <- (ID<=4, K<=0.2, Na<=1.3) [RHS<=4]` | #17508 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17534 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #17591 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17579 `Ca <- (ID<=15, K<=0.3, Na<=1.1, Si<=1.4) [RHS<=4]` | #17581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17584 `Ca <- (ID<=14, K<=0.4, Na<=1.1, Si<=0.3) [RHS<=4]` | #17585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17590 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17630 `Ca <- (Al<=0.2, ID<=11, K<=0.3, Si<=0.9) [RHS<=4]` | #17633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17677 `Ca <- (Al<=0, ID<=9, Na<=1.3) [RHS<=3]` | #17678, #17679, #17790, #17996, #17999, #18000, #18397, #18398, #18723, #19011 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18724 `Ca <- (Al<=0, ID<=15, Si<=1) [RHS<=3]` | #17680, #18401, #18634, #18639, #19014 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18632 `Ca <- (Al<=0.1, ID<=12, K<=0.2, Na<=1.3) [RHS<=3]` | #17681, #19005, #19016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18630 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1.3) [RHS<=3]` | #17682, #19009 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17705, #17965, #18581, #18755, #18930 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18473 `Ca <- (ID<=15, Mg<=0.7, Na<=1.5, Si<=1.4) [RHS<=3]` | #17684, #17685, #17959, #18286, #18292, #18293, #18298, #18299, #18301, #18302, #18304, #19104 | condizione ridondante × 12 |
| RHS=Ca, soglia 3 | #18303 `Ca <- (ID<=15, K<=1.5, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=3]` | #17686, #18300 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17963 `Ca <- (Al<=1.4, ID<=1, Mg<=1.5, Na<=1.5) [RHS<=3]` | #17687, #18490 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #17688, #17691, #18334, #18338, #18339, #18773 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17696 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.8, Na<=0.2) [RHS<=3]` | #17689, #17701 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17690, #17692, #17693, #17781, #17782, #18012, #18029, #18213, #18241, #18242, #18316, #18329, #18336, #18942, #18948, #19042 | condizione ridondante × 16 |
| RHS=Ca, soglia 3 | #18866 `Ca <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=3]` | #17694 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18452 `Ca <- (Al<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17695, #18453 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17697 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #18276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18421 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #17698 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18405 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17699, #18555 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18231 `Ca <- (Al<=0.5, Na<=0, Si<=0.5, Type<=1) [RHS<=3]` | #17700, #17881, #18270, #18738, #18776, #19052 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18816 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=3]` | #17702, #17957, #18349, #18406, #18417, #18567 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17703 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #18307, #18308, #18309, #18585 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17707 `Ca <- (Ba<=0, ID<=13, Mg<=1.5, Si<=1.1) [RHS<=3]` | #18588, #18591, #18592, #18650, #18764 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #17711, #18290, #18295, #18296, #18491, #18502, #18702, #18704, #18858 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18503 `Ca <- (ID<=13, K<=1.5, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17712, #17713, #17986, #17990, #17992, #18492, #18493, #18495, #18496, #18504, #18512, #18705, #18706, #18707, #18715, #18716, #18760, #18762, #18763, #18861, #18863 | condizione ridondante × 12; sbilanciata × 9 |
| RHS=Ca, soglia 3 | #18494 `Ca <- (ID<=2, K<=1, Mg<=1, Na<=1.3) [RHS<=3]` | #17714, #18761 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #18997 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #18166, #18180, #18595, #18993 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17717, #17793, #17794, #18173, #18676, #18692, #18974, #18980, #18983, #18989, #18990, #18991, #19114 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17720 `Ca <- (Al<=0, Ba<=2, Si<=0.2, Type<=2) [RHS<=3]` | #18228, #18356, #18573 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #19137 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.5, Type<=2) [RHS<=3]` | #17722 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19135 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #17723 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18666 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #17726, #18002 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19095 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #17727, #17728 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19097 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #17729, #17732 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17730 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Na<=1.5, Si<=0.5) [RHS<=3]` | #17741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18663 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #17731, #17733, #18669 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19098 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746, #18670 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18721 `Ca <- (Al<=0.5, ID<=15, Si<=0) [RHS<=3]` | #17735, #17736, #17747, #17748, #17998, #18003, #18008, #18664, #18667, #18672, #19099 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #19100 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #17737, #17742, #17743, #18668 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #17738, #18007, #18374, #18400, #18671 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18001 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #17740, #17846, #18377, #18378, #18665, #19019 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #18155, #18284, #18371, #18372, #18385, #18386, #18387, #18389 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18162, #18164, #18364 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18853 `Ca <- (ID<=13, K<=0.2, Na<=0) [RHS<=3]` | #17752, #17991, #18399, #18474, #18633, #18877, #19109 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17753 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #18004, #18373, #18383, #18384, #18880 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17755 `Ca <- (ID<=15, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #18369 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17756 `Ca <- (ID<=3, Na<=0.7, Si<=0.3, Type<=0) [RHS<=3]` | #18889, #19102 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17757, #17974, #19033, #19113 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17907 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17899, #17901, #18243 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17761, #17877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17768 `Ca <- (Al<=0.5, K<=0, Na<=1.1, Type<=0) [RHS<=3]` | #17763, #17880, #17908, #17909 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17765 `Ca <- (Al<=0.1, K<=0, Na<=1.5, Type<=0) [RHS<=3]` | #17894, #18358 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17767 `Ca <- (Al<=0.1, K<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #17900 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17769, #17770, #17771, #17776, #17777, #17995, #19032, #19111, #19112 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17772, #17983, #18291, #18501, #18703, #18709 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17773, #17774, #17775, #17994, #18957 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17780 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #18234, #18238, #18239 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18244 `Ca <- (Al<=0.1, K<=0.5, Mg<=1.5, Si<=0.9) [RHS<=3]` | #17783, #17787, #17788, #18028, #18514, #18515, #18521, #18687, #19122 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #19035 `Ca <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17785, #18404, #18519 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17789, #19124 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17791 `Ca <- (Ba<=0, ID<=4, Si<=0.2) [RHS<=3]` | #18262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18263 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #17792, #18488 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17795, #17958, #18433, #18460 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17798 `Ca <- (Ba<=1, Mg<=0.7, Na<=1.4, Si<=0.9, Type<=2) [RHS<=3]` | #17796, #17797, #17806, #17834, #17939, #18032, #18040, #18044, #18064, #18089, #18183, #18187, #18430, #18431, #18621, #18623, #18683, #18893, #18895 | condizione ridondante × 10; sbilanciata × 9 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17799, #17800, #17929, #18031, #18113, #18114, #18819 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #18062 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17803 `Ca <- (Ba<=2, Mg<=0.1, Na<=1.5, Si<=1.4, Type<=1) [RHS<=3]` | #18192, #18194, #18900, #18961 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18840 `Ca <- (K<=0.9, Mg<=1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17804, #17937, #18021, #18030, #18053, #18054, #18055, #18063, #18094, #18109, #18126, #18153, #18436, #18810, #18812, #18828, #18928 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17805, #17926, #18148, #18149, #18247, #18447, #18461, #19040 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18170 `Ca <- (K<=1.3, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #17807, #17833, #18147, #18151, #18171, #18172, #18441, #18458, #18624, #18682, #19034, #19121 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18831 `Ca <- (K<=1.1, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17808, #17818, #18210, #18793 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17810 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.6, Si<=1, Type<=3) [RHS<=3]` | #17821, #17940 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19039 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #17811, #17930, #18527, #18551, #18552, #18554, #18622, #18626, #18678, #18686, #18693, #18694, #18919, #19038 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18402 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=3]` | #17812 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18179 `Ca <- (K<=1.3, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=3]` | #17813, #17815, #17816, #18137, #18139, #18146, #18178, #18250, #18253, #18833, #18834, #18836 | condizione ridondante × 6; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17814, #17950, #18167, #18174, #18248, #18440, #18463, #18464, #18830 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #17817, #18266, #18648 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #17819, #17820, #18061, #18110, #18144, #18411, #18426, #18427, #18428, #18438, #18556, #18820, #18924 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18826 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=3]` | #17822, #18057, #18124, #18125, #18920 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18412 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=3]` | #17823 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17952 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=1.4, Si<=1.5) [RHS<=3]` | #17824, #18549, #18557, #18566 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18104 `Ca <- (K<=0.6, Mg<=1.2, Na<=1.5, Si<=1.2, Type<=1) [RHS<=3]` | #17825, #17829, #17831, #17832, #18103, #18127, #18135, #18136, #18142, #18181, #18185, #18907 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #17826, #17827, #18335, #18779, #19041 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18802 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.4, Si<=1.3) [RHS<=3]` | #17828, #18039, #18043, #18073, #18102, #18827 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18346 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17830, #18115, #18209, #18424, #18425, #18432, #18790 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #19020 `Ca <- (Al<=0.2, ID<=11, K<=1.5, Si<=0.5) [RHS<=3]` | #17835, #19021 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17836, #17837, #17848 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18875 `Ca <- (ID<=12, K<=0.4, Na<=1.5, Si<=0.3) [RHS<=3]` | #17838, #17840, #19024 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18890 `Ca <- (ID<=12, K<=1.5, Na<=0.5, Si<=0.3) [RHS<=3]` | #17839 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17843 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Na<=0.8, Si<=1.5) [RHS<=3]` | #17842, #17844, #17860 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18884 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #17845, #18160, #18280, #18281, #18282, #18635, #19067, #19068 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18396 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #17847, #18381, #19015 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #17849, #17850, #17851, #17853, #18879 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #17852, #17854, #17855, #17856, #18006, #18388, #18871, #18881 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18619 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #17861, #17903, #18219, #18236 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17862 `Ca <- (Al<=0.2, K<=1.5, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #17889, #18654 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #17864, #19073 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17866 `Ca <- (Al<=0.1, K<=0.2, Na<=1.3, Si<=0.9, Type<=0) [RHS<=3]` | #17865, #17898 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18233 `Ca <- (Al<=0.2, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17868 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18607 `Ca <- (K<=0.2, Na<=1.4, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #17873, #17876 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18608 `Ca <- (K<=0.1, Na<=1.5, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18359, #18361, #18363 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18603 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #17872 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18611 `Ca <- (K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #17874, #17879, #17888, #18605 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18618 `Ca <- (K<=0.1, Na<=1.4, Si<=0.4, Type<=0) [RHS<=3]` | #17875 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18343 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #17882, #18747 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18574 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #17883 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17884 `Ca <- (Al<=0.4, K<=0, Na<=0.9, Si<=1.3, Type<=2) [RHS<=3]` | #17922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17885, #17934, #18655 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17886 `Ca <- (Al<=0.6, K<=0.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #18522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17887 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18615 `Ca <- (K<=0.4, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #17910, #18223, #18610 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17913 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #17892, #17917, #18218, #18222, #18225, #18255, #18264, #18265, #18418, #18808, #19074, #19089, #19090 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18598 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #17893 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17895 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17896, #18235 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17897 `Ca <- (Al<=0.6, K<=0.2, Na<=0.8, Si<=1.5, Type<=0) [RHS<=3]` | #18107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17905, #17906, #18616 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #17911, #18617 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18015, #18056, #18986, #19075, #19084, #19133 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17914 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #18971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17916 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0) [RHS<=3]` | #18593, #18973, #19091 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17918 `Ca <- (Al<=0, Mg<=1.5, Si<=0.8) [RHS<=3]` | #18257, #18688, #18981, #19080, #19081 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18804 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.2, Si<=0.9) [RHS<=3]` | #17919, #17923, #17938, #17956, #18048, #18084, #18085, #18098, #18429, #18437, #18803, #18805 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18809 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=3]` | #17920, #17921, #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18105, #18106, #18131, #18133, #18152, #18169, #18322, #18328, #18751, #18769, #18788, #18841, #18842, #19119, #19127 | condizione ridondante × 18; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #17945 `Ca <- (Ba<=0, K<=0.9, Mg<=1.5, Na<=1.2, Si<=1.2) [RHS<=3]` | #17924, #17946, #17947, #18086, #18093, #18541, #18543 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17925 `Ca <- (Ba<=2, K<=1, Mg<=0.4, Na<=1.5, Si<=0.5) [RHS<=3]` | #17951, #18112, #18116, #18444, #18921, #18922, #18926 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #17927, #18046, #18435, #18689, #18815, #18917, #19118, #19128, #19130, #19131, #19132 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17928 `Ca <- (Ba<=1, K<=1.5, Mg<=0, Na<=1.4, Si<=0.9) [RHS<=3]` | #18526, #18530, #18536, #18542 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #18100, #18442 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18742 `Ca <- (K<=0.8, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #17932, #18216, #18344, #18410, #18546, #18559, #18780 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18134 `Ca <- (K<=0.9, Mg<=0.4, Na<=1.5, Si<=1.5, Type<=1) [RHS<=3]` | #17935, #18143 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17936 `Ca <- (Ba<=0, K<=0.9, Mg<=0.4, Na<=1.4, Si<=1.5) [RHS<=3]` | #18217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18553 `Ca <- (Al<=1.5, Ba<=0, Mg<=1.2, Na<=1.5, Si<=0.6) [RHS<=3]` | #17941, #18690 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17942, #17943, #18547, #18560 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #17944, #18047, #18128 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18060 `Ca <- (Al<=1.3, K<=1.1, Mg<=1.5, Na<=1, Si<=0.4) [RHS<=3]` | #17948, #18059 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17949, #18141, #18445, #18446, #18923, #18927 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18843 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #17953 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18454 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0) [RHS<=3]` | #17955, #18271, #18272, #18337, #18550, #18674, #18739, #18740, #18750, #18775, #18777, #18778, #18944, #18945, #18950, #18994, #19053, #19054, #19082 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18419, #18597 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18854 `Ca <- (ID<=14, K<=0.1, Na<=0.1) [RHS<=3]` | #17961, #17962, #18499, #18852, #18885 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17964 `Ca <- (Al<=1.2, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18467, #18498 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17985 `Ca <- (Al<=0.1, ID<=15, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17966, #19002, #19069, #19070 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17967 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1.5) [RHS<=3]` | #19004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977, #18583, #18697, #18698, #18714, #18869 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18471 `Ca <- (ID<=7, Mg<=1.5, Na<=0.3, Si<=1.3) [RHS<=3]` | #17969, #17971, #18305, #18468, #18470, #18584 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17970 `Ca <- (Al<=1.4, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17982 `Ca <- (Al<=1.4, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=3]` | #17972, #18161, #18288, #18289, #18710 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17975 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=1.3) [RHS<=3]` | #18508, #18696, #18700, #18708, #18711, #18712, #18718, #18859 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17976 `Ca <- (Al<=0.5, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=3]` | #18500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18506 `Ca <- (ID<=15, K<=1.5, Mg<=0.3, Na<=1.1) [RHS<=3]` | #17980, #17981, #17984, #18507, #18511, #18713, #18860, #18864, #18865 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17989 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.7) [RHS<=3]` | #17988, #18509, #18510, #18717, #18862 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17993 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=3]` | #18659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17997 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #18368, #18390, #19006, #19026 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #18005, #19023, #19028 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18009 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #18456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18936 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=3]` | #18011, #18203, #18535, #18537, #18908, #18964, #18966, #19047, #19050 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18013, #18014, #18024, #18199, #18331, #18354, #18771, #18774, #18799, #18906, #18963, #18967, #18968, #19045, #19051, #19062 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18071 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=1) [RHS<=3]` | #18018, #18019, #18896, #18897, #18898 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18022 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=1, Si<=1.1) [RHS<=3]` | #18027, #18035, #18041, #18902, #18913 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18023, #18195, #18196, #18767, #18768, #18901, #18905, #19046 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #18026, #18045, #18049, #18090, #18097, #18101, #18108, #18457, #18625, #18627, #18684, #18910, #19037 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19094 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=3]` | #18033, #18075, #18088, #18318, #18620, #18685, #18947, #18949 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18680 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #18034, #18042, #18545, #19129 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18036, #18037, #18066, #18072, #18123, #18132, #18789, #18821 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18733 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Type<=2) [RHS<=3]` | #18038, #18129, #18175, #18323, #18822, #19126 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18052 `Ca <- (Al<=1.1, K<=0.9, Mg<=0.4, Na<=0.7, Si<=1.5) [RHS<=3]` | #18130, #18798 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #18058, #18140, #18846 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18563 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #18067, #18925 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18069 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #18564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18070 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.3, Si<=0.8) [RHS<=3]` | #18099, #18439, #18565, #18915 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18829 `Ca <- (K<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=3]` | #18074, #18118, #18182 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18731 `Ca <- (K<=1.3, Mg<=0, Na<=1.3, Type<=1) [RHS<=3]` | #18076, #18531 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18077 `Ca <- (Al<=0.8, Mg<=1, Na<=1.5, Si<=1.5, Type<=0) [RHS<=3]` | #18184 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18939 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.3, Type<=1) [RHS<=3]` | #18078, #18938, #18977, #19116, #19123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18079, #18120, #18121, #18122, #18348, #18558, #18673, #18845, #18935, #18992, #19087, #19088 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19000 `Ca <- (Mg<=1.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=3]` | #18080 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #18081, #18952 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18911 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.7, Na<=1.3, Si<=1.5, Type<=3) [RHS<=3]` | #18083, #18087, #18091, #18092, #18095, #18894, #18899, #18912 | sbilanciata × 8 |
| RHS=Ca, soglia 3 | #18197 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=1.3, Type<=2) [RHS<=3]` | #18096, #18200, #18903, #18962 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18817 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #18111, #18524, #18528, #18548, #18918 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #18434 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18252 `Ca <- (Al<=0.9, K<=1.1, Mg<=1.5, Si<=0) [RHS<=3]` | #18138, #18150, #18835, #18978, #18982, #18998 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18382 `Ca <- (Al<=0.6, ID<=15, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18154, #18727 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18876 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=3]` | #18156, #18158 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19003 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=3]` | #18157, #18159, #18283, #18285 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18878 `Ca <- (ID<=12, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=3]` | #18163, #18395, #18638, #18874 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #18165 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18743 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #18176, #18326, #19055, #19056, #19125 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18956 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.3, Type<=0) [RHS<=3]` | #18188, #18208, #18787, #18932 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18766 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18206 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.5, Na<=1.3, Type<=3) [RHS<=3]` | #18190, #18204, #18207, #18958, #19048, #19064 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18772 `Ca <- (Al<=0.3, K<=0.6, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=3]` | #18191, #18765, #18800, #18965 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18784 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18201 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=1.3, Type<=1) [RHS<=3]` | #18198, #18770, #18791, #18792, #18904, #19120, #19134 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18319 `Ca <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.9) [RHS<=3]` | #18202, #18534, #19049 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18409 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.6, Si<=1) [RHS<=3]` | #18205, #19063 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18212 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.3, Na<=1.3, Type<=1) [RHS<=3]` | #18211, #18794, #18795, #18796 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18315 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #18214, #18317, #18333, #18347, #19043 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18215, #18735, #18797, #19044 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18220 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18267, #18594 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18230 `Ca <- (Al<=0.6, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #18609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18240 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18518 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #18246, #18513, #18520 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18249 `Ca <- (Al<=1, K<=0.4, Mg<=1.5, Si<=0) [RHS<=3]` | #18985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18256 `Ca <- (Al<=0.9, K<=1.3, Mg<=0.2, Si<=0.1) [RHS<=3]` | #18807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19078 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #18258, #18516, #19093 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18259 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #18568 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #18578 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18268, #18653 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #18269, #18353, #18415, #18730, #18943, #18996, #19086 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18350, #19058 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18744 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.3, Type<=4) [RHS<=3]` | #18275, #18351, #18352 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18277 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=3]` | #18278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18287 `Ca <- (ID<=15, K<=1.5, Mg<=1.5, Na<=0.1, Si<=1.4) [RHS<=3]` | #18699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18475 `Ca <- (ID<=13, Mg<=0.7, Na<=0.3, Si<=1.5) [RHS<=3]` | #18294, #18505, #19103 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18306 `Ca <- (Ba<=1, ID<=4, Mg<=1.5, Na<=1.5, Si<=1.4) [RHS<=3]` | #18297, #18929 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18311 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.1, Type<=1) [RHS<=3]` | #18728 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19096 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=3]` | #18312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19101 `Ca <- (Ba<=0, ID<=12, Na<=0.8, Si<=0.2) [RHS<=3]` | #18313 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18320 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.6) [RHS<=3]` | #18946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18332 `Ca <- (Al<=1.1, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18342 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18340, #18341 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18748 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.6, Type<=3) [RHS<=3]` | #18345, #18745, #18746, #18781, #18782, #18783, #19059, #19060, #19061 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18529, #18532, #18533, #18801, #19066 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18357 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #18569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18391, #18729 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19017 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Si<=0.6) [RHS<=3]` | #18380 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #18394 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18413, #18561, #18562 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18422 `Ca <- (Na<=0, Si<=0.3, Type<=2) [RHS<=3]` | #18868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18681 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Si<=0.8, Type<=3) [RHS<=3]` | #18459, #18914 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18652 `Ca <- (Ba<=0, K<=0.9, Mg<=0.2, Na<=1.3, Type<=2) [RHS<=3]` | #18462, #18691, #18960 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #18476, #18582, #18636, #18695, #18887, #19012 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18478 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #18477, #18643, #18645, #18888 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18480 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #18753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18481 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #18726, #18891 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #19027 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18647 `Ca <- (Al<=0.9, ID<=14, K<=0, Na<=1.1) [RHS<=3]` | #18497, #18628, #18641, #18870, #18883 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18517 `Ca <- (Al<=0.7, Ba<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #18523, #18677 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18525 `Ca <- (Al<=0.8, Ba<=1, Mg<=0, Na<=1.4, Si<=1.4) [RHS<=3]` | #18539, #18540 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18538 `Ca <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=1.5, Si<=0.7) [RHS<=3]` | #18916 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18572 `Ca <- (Al<=0.1, K<=0, Na<=1.2, Si<=0.5) [RHS<=3]` | #18576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18575 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #18580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18969 `Ca <- (Al<=0, K<=0, Na<=0.9) [RHS<=3]` | #18579 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18587 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.5, Na<=1.1) [RHS<=3]` | #18586, #18649 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18589 `Ca <- (Al<=1, Ba<=0, ID<=15, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #19008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18631 `Ca <- (Al<=0.1, ID<=15, K<=0, Na<=1.5) [RHS<=3]` | #19010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18640 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.4) [RHS<=3]` | #18882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18651 `Ca <- (Ba<=1, K<=0.9, Mg<=0.2, Na<=1.2, Type<=2) [RHS<=3]` | #18959 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18656 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #18657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18679 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #18909, #19117 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #18785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18752 `Ca <- (K<=1.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #18951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #19071 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18931 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18954 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.3, Type<=0) [RHS<=3]` | #18955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18976 `Ca <- (Al<=0.5, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #18984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18979 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #19115 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19013 `Ca <- (Al<=0.2, ID<=3, K<=0.3, Si<=0.9) [RHS<=3]` | #19025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19057 `Ca <- (Al<=1.3, Ba<=0, K<=0.2, Mg<=0.2, Na<=1) [RHS<=3]` | #19065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19072 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=3]` | #19083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #19914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19139 `Ca <- (Al<=0, ID<=4, Na<=1.5) [RHS<=2]` | #19718, #20882, #21047, #21395, #21403 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19140 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #19149, #19152, #19153, #19420, #19737, #20439, #20440, #20442, #20877, #20883, #20887, #20896, #21387, #21399, #21459, #21460, #21464, #21466, #21468, #21469, #21472, #21473 | condizione ridondante × 22 |
| RHS=Ca, soglia 2 | #19143 `Ca <- (Al<=0.1, ID<=2, Na<=1.5) [RHS<=2]` | #21057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21398 `Ca <- (Al<=0.8, ID<=4, K<=0.2, Si<=0.2) [RHS<=2]` | #19144, #20168, #20931, #21268 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21401 `Ca <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=2]` | #19145, #19213, #19415, #20947 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19146 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=1.1, Type<=1) [RHS<=2]` | #19150, #19419, #19430, #21461 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19147 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #19154, #19709, #19710, #20606 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19148 `Ca <- (Al<=0.2, ID<=15, K<=0, Si<=0.9, Type<=1) [RHS<=2]` | #19399, #19400, #20179 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21407 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #19151 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #19155, #21039, #21385 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20885 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #19156, #19416, #19437 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19619 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #19157, #19659, #19660, #20989 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158, #19675, #20987, #20990 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19218 `Ca <- (ID<=15, K<=0.5, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #19159, #19219, #19227, #19305, #21024, #21043, #21044, #21045, #21089, #21090, #21302 | sbilanciata × 9; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181, #21283 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19161, #19200, #19653, #19705, #21522 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20792 `Ca <- (Al<=0.2, Ba<=1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #19162, #19235 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19163, #21419 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21374 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=1) [RHS<=2]` | #19164, #19166, #19626, #19717, #19727, #19730, #19732, #19735, #21021, #21521 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19165 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.2) [RHS<=2]` | #19167, #19168, #19664, #19668, #19678, #19681, #19691, #21288 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #19314, #19680, #19690, #21003, #21013, #21020, #21162 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19170 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19171, #19685 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19172 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #19174, #20815 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19644, #19663, #20816, #21040 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19177 `Ca <- (Al<=0.8, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #20471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19295, #21016, #21164 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19182 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #19183, #20523, #20528, #20570, #21430 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19184 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #20671 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20524 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3) [RHS<=2]` | #19185, #20560 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20564 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.3) [RHS<=2]` | #19186, #20343, #20520, #20762, #20925, #21100, #21131, #21332, #21336 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21321 `Ca <- (Al<=0, Mg<=0.4, Na<=1.3, Type<=4) [RHS<=2]` | #19187, #20345, #20504, #20507, #21134, #21325 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20617 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0) [RHS<=2]` | #19188, #20342, #20415, #20561, #20928 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19189 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #20330, #21348, #21444 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19190 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19193, #20340, #20413, #20571, #21448 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19191, #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20620 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0) [RHS<=2]` | #19192, #19993, #20751, #20764, #21499 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21051 `Ca <- (Al<=0.4, ID<=15, Si<=0) [RHS<=2]` | #19194, #19199, #19267, #19270, #19745, #19749, #19750, #19751, #20113, #20181, #20183, #20353, #20354, #20540, #20541, #20545, #20546, #20901, #20902, #20903, #21053, #21175, #21176, #21177, #21383, #21510 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #21376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19197 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=1.1) [RHS<=2]` | #21083 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21423 `Ca <- (Ba<=0, ID<=2, Mg<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #19201, #19706, #21563 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19202 `Ca <- (Al<=0.8, Ba<=0, ID<=7, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19233, #21394 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19205, #19711, #21379 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21380 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.1) [RHS<=2]` | #19206 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21085 `Ca <- (Ba<=1, ID<=12, K<=1.5, Mg<=1.5, Na<=0.2) [RHS<=2]` | #19207, #19215, #19216, #19317, #19665, #20780, #20913, #20985, #20997, #20999, #21017, #21087, #21165, #21179 | sbilanciata × 9; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21155 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #19208, #20642, #20838, #20888 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #19209, #20986, #20988 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19214 `Ca <- (ID<=15, K<=0.6, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #19210, #20992, #21009, #21010, #21075, #21084 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #19623 `Ca <- (Al<=0.8, ID<=1, Mg<=1.5, Na<=1.5) [RHS<=2]` | #19211, #19614, #20448, #20547, #20633, #20634, #20814, #20912, #20993, #21073 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20639 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #19212, #20640, #20650, #20652, #21006, #21078 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #19217, #19290, #19628, #20455, #20784, #20994, #20998, #21007, #21074, #21081 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19634 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19220, #21015, #21023, #21163, #21170 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20646 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #19221, #20632 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #19222, #20643, #21029, #21168 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21094 `Ca <- (Ba<=1, ID<=10, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19223, #20941, #21303, #21308 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19410 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #19224, #19409, #19411, #19412 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20651 `Ca <- (ID<=9, K<=1.1, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19226, #20432, #21041 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #19228, #21012, #21014, #21025, #21026, #21033, #21093 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19232, #19255, #19258, #19259, #19260, #19603, #19604, #19605, #19613, #20454, #21306 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20468 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Na<=1.4, Si<=0.2) [RHS<=2]` | #19234 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20444 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19236, #19602 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19241 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.9, Na<=1.5, Si<=1.2) [RHS<=2]` | #19237, #19244, #19311, #19313, #19315 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20449 `Ca <- (Ba<=1, ID<=15, Mg<=0, Na<=1.5, Si<=1.4) [RHS<=2]` | #19238, #20783, #21072, #21284 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19242 `Ca <- (Al<=0.5, Ba<=0, ID<=13, Mg<=0.8, Na<=1.5, Si<=1.5) [RHS<=2]` | #19239, #19243, #19245, #19246, #19247 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20798 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19240, #19256 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19248 `Ca <- (Al<=0.8, Ba<=0, ID<=13, Mg<=1.3, Na<=1.5, Si<=0.8) [RHS<=2]` | #19608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20810 `Ca <- (Al<=0.3, Ba<=0, ID<=10, Mg<=0.8, Na<=1) [RHS<=2]` | #19249 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19250, #19252, #19253, #19254, #20453, #20456, #20457 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20459 `Ca <- (Ba<=0, ID<=14, Mg<=0.7, Na<=0.4, Si<=1.4) [RHS<=2]` | #19251, #20796, #20799, #20800 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20465 `Ca <- (Ba<=0, ID<=12, Mg<=0.8, Na<=1.4, Si<=1.4) [RHS<=2]` | #19257, #19606, #19607, #19610, #19612, #20390, #20458, #20460, #20463, #21295 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20794 `Ca <- (Al<=1.4, Ba<=1, ID<=1, Mg<=0, Na<=1.5) [RHS<=2]` | #19261 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19263, #19328, #19473, #20335, #20569, #20929, #21071, #21323 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20355 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #19264, #19265, #19358, #19550, #19572, #19775, #19807, #19878, #19916, #19917, #19918, #19931, #19994, #20358, #20361, #20362, #20364, #20375, #20403, #20405, #20554, #20567, #20622, #20627, #20732, #20746, #20747, #20748, #20774, #20970, #20972, #21158, #21367, #21392, #21426, #21458, #21491, #21492 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 15 |
| RHS=Ca, soglia 2 | #20538 `Ca <- (Al<=0.1, ID<=15, Na<=0.4, Si<=0.1, Type<=1) [RHS<=2]` | #19266, #19268 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20394 `Ca <- (Fe<=0, ID<=9, K<=1.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19269, #20111, #20443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19564 `Ca <- (Al<=1.3, K<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=2]` | #19271, #19272, #19566 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19568 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #19273, #19274, #19761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20835 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #19275, #19589, #19657, #19658, #20823 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21509 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #19276, #19277, #20544 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20482 `Ca <- (Al<=0.7, ID<=12, Na<=0, Si<=0.3) [RHS<=2]` | #19278, #19398, #19434, #19436, #20492, #20948, #21275, #21511 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19279 `Ca <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0) [RHS<=2]` | #19425, #19648, #20473, #20787, #20839, #20889, #20954, #20958, #21042, #21086 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21154 `Ca <- (ID<=1, K<=1.3, Na<=0.2) [RHS<=2]` | #19281 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19282 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #20821, #20905 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21391 `Ca <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1.1) [RHS<=2]` | #19284, #19655, #19740, #19741, #19742, #20422, #21422, #21558, #21560, #21562 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #21377 `Ca <- (Al<=0.5, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #19285, #21559 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21002 `Ca <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.3, Na<=1) [RHS<=2]` | #19286, #20781 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21294 `Ca <- (Ba<=1, ID<=15, K<=0.5, Mg<=0.9, Na<=1.4, Si<=1.3) [RHS<=2]` | #19287, #19676, #19677, #19679, #19682, #19689, #19701, #19702, #19703, #21292, #21293, #21296, #21299, #21300 | sbilanciata × 14 |
| RHS=Ca, soglia 2 | #19293 `Ca <- (ID<=15, K<=0.5, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19288, #19289, #19291, #19292, #19307, #19308, #19309, #19700, #21285 | sbilanciata × 9 |
| RHS=Ca, soglia 2 | #19687 `Ca <- (Al<=0.8, ID<=13, K<=0.5, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19294, #19297, #19299, #19683, #19684, #19699, #21297 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19296 `Ca <- (ID<=12, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.9, Type<=0) [RHS<=2]` | #19298, #19302, #19686 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20427 `Ca <- (ID<=9, K<=0.4, Mg<=1.3, Na<=1.4, Si<=1.5) [RHS<=2]` | #19300, #19688, #21027, #21032, #21034, #21298 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19319 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19301, #19303, #19316, #19318, #19320 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20431 `Ca <- (ID<=9, K<=0.6, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19304, #20418, #20420, #20421, #20426, #20429, #20430, #20433 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19306 `Ca <- (ID<=15, K<=1.1, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #19694, #19695, #20628, #20629 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19697 `Ca <- (Al<=1.2, ID<=15, K<=1.1, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19310, #19693, #19696, #19698 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19312 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=1.5, Si<=0.9, Type<=0) [RHS<=2]` | #19670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19321 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #19323, #19586, #20619 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19324 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #19577, #19578, #19594, #21111, #21324, #21365 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19327 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Type<=2) [RHS<=2]` | #19597, #20832 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19330 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #19504, #19571, #19576, #19787, #19817, #19933, #20557, #20841, #20968, #21149, #21159, #21488, #21489 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #19331 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #19762, #19765 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19335 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=1.1) [RHS<=2]` | #21415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19336 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #19726, #19728, #20417, #21173, #21329 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19337 `Ca <- (ID<=10, K<=1.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19729 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20387 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19338, #19342, #20836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20008, #20854, #20856, #20867 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19340 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19823, #20009, #20089, #20857 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19341 `Ca <- (Al<=1, Ba<=1, K<=0.3, Mg<=1.5, Si<=0) [RHS<=2]` | #19343, #19768, #19930, #19940, #20861, #20865, #20875, #20969, #20973, #20984, #21258 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19377, #19772, #19788, #20225, #20232, #20233, #20234, #20235, #20373, #20730, #20733, #20734, #20745, #20860, #20966, #21192, #21529 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20386 `Ca <- (Al<=0, K<=0.4, Mg<=1.4, Si<=0.9) [RHS<=2]` | #19345, #19354, #19355, #19356, #19357, #19796, #19858, #19870, #19936, #20320, #20380, #20381, #20766, #20978, #21537 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20389 `Ca <- (Al<=0, K<=0.3, Mg<=1.3, Si<=1.5) [RHS<=2]` | #19346, #19349, #19350, #19834, #19835, #19836, #19862, #19906, #19924, #19991, #19992, #20715, #20716, #21555 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #20100, #20866, #20873, #21243, #21244, #21257 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19348, #19351, #19352, #20708, #20723, #20724 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20379 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #19353, #20773, #20980 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19359 `Ca <- (Al<=1, Ba<=1, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #21557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20553 `Ca <- (Ba<=0, Mg<=0, Na<=1.5, Si<=0.2) [RHS<=2]` | #19360, #20623 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20052 `Ca <- (Al<=0.5, Ba<=1, K<=0.4, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #19364 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21194 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=0.8, Si<=0.9, Type<=4) [RHS<=2]` | #19365, #19367, #20068, #21182, #21195, #21197, #21198, #21249 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19524 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=2]` | #19366, #19521, #20104, #20709 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20099 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #19368, #19369, #19370, #19372 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20067 `Ca <- (Al<=0.6, Ba<=1, K<=0.9, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #19373, #19394, #20026 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19374, #19375, #19379, #20059 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19561 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.3, Si<=1.4) [RHS<=2]` | #19378, #19519, #19537, #19538, #19556, #19559, #20051, #20062, #20084, #20088, #20096, #20101, #20102, #20109, #20587, #20588, #20592 | condizione ridondante × 12; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20223 `Ca <- (Al<=1.3, K<=1.1, Mg<=1.5, Na<=0.7, Si<=0.2, Type<=4) [RHS<=2]` | #19380, #19382, #20224, #20286 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20071 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #19381 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19822 `Ca <- (Al<=1.1, K<=1, Mg<=1.4, Na<=1.2, Si<=0.1) [RHS<=2]` | #19383, #19387, #20079, #21187 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19821 `Ca <- (Al<=0.6, K<=0.8, Mg<=1.4, Na<=1.2, Si<=0.2) [RHS<=2]` | #19384, #19769, #19819, #19820, #19863, #20077, #20200, #20204, #20222, #20226, #21189 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21215 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=1.5, Si<=0.2, Type<=4) [RHS<=2]` | #19385, #20219, #20221 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20377 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #19386, #19771, #19780, #19782, #20012, #20025, #20212, #20372, #20729, #21191, #21221, #21528 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20687 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19388, #19389, #20021, #20034, #20091, #20092, #20105, #20750 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20159 `Ca <- (K<=0.8, Mg<=0.6, Na<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #19390, #19950, #19952, #20125, #20138, #20140, #20147, #20148, #20151, #20162, #20189, #20191, #20243, #20244, #20248, #20254, #20263, #20264, #20278, #20309, #20310, #20311, #20314, #20318, #20574, #20589, #20594, #21225, #21226, #21242 | condizione ridondante × 21; sbilanciata × 9 |
| RHS=Ca, soglia 2 | #20075 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.7, Si<=1.4) [RHS<=2]` | #19391 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392, #20030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21184 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.7, Na<=1.5, Si<=0.7, Type<=3) [RHS<=2]` | #19393, #21183 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19847 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #19839, #19840, #19841, #19843, #19848, #19849, #19850, #20015, #20206, #20295, #20296, #20297, #20298, #20312, #21246 | condizione ridondante × 9; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19472 `Ca <- (Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.4, Type<=0) [RHS<=2]` | #19396, #20313, #20597, #21255, #21256 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19397, #19407, #19408, #20166, #20529, #20530, #20532, #20543, #20960 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #21408 `Ca <- (Al<=0.8, ID<=15, K<=0, Si<=0.3) [RHS<=2]` | #19401, #19448 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19402 `Ca <- (Al<=0.4, ID<=14, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #19424, #20180, #20438, #20608 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19403 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19404 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #19739 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19405 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=1.2, Si<=0.2) [RHS<=2]` | #19708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21267 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #19406 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #19413, #19440, #19692, #21004, #21035, #21036 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #19414 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20890 `Ca <- (Al<=0.4, ID<=14, K<=0.1, Na<=0.1) [RHS<=2]` | #19417, #19616, #20369, #20886 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19622 `Ca <- (Al<=0, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=2]` | #19418, #19442, #19443, #19731, #20884, #21005 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21462 `Ca <- (Al<=0.9, ID<=14, K<=0.1, Na<=0.2, Type<=1) [RHS<=2]` | #19421, #20951 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19422 `Ca <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19446, #20170, #20437, #20607, #21470 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #19423 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19426 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #20952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19427 `Ca <- (Al<=1.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=2]` | #20174, #20542, #20949 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21406 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #19428, #19715 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21410 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #19429, #19720, #19723, #21411 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21274 `Ca <- (ID<=13, K<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #19431, #21261, #21400, #21409 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19432 `Ca <- (Al<=0.1, ID<=9, K<=1.5, Na<=0.5, Si<=0.5) [RHS<=2]` | #20441 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19433, #20436, #21011, #21161 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #19435, #20173, #20609, #20940 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19438, #19447, #20175, #20897 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21416 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=1.5) [RHS<=2]` | #19441, #19650, #21390 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20645 `Ca <- (ID<=2, K<=0.1, Mg<=1.5, Na<=1.3) [RHS<=2]` | #19444, #20177, #20894, #20898, #21265 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21264 `Ca <- (ID<=6, K<=0, Na<=1.4, Si<=1) [RHS<=2]` | #19445, #20178 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21058 `Ca <- (K<=1.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=2]` | #19449, #19941, #20120 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21355 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19470, #19942, #19943, #19944, #20325, #21357, #21427, #21546 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19452 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #19921, #20118, #20130 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19453 `Ca <- (Ba<=1, Mg<=0, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #20121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19454 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19948, #20124, #20190, #20252, #20315, #21227, #21253 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #19455, #20184, #20581 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19456 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #19496, #19806 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19457, #19462, #19889, #20334, #20350, #20575, #20701, #20727, #20920, #21201, #21222, #21339, #21437 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #19499 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.3, Si<=1.1) [RHS<=2]` | #19458, #19459, #19469, #19500, #19522, #20019, #20022, #20023, #20045, #20103, #20583, #21203, #21204 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19484 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #19460, #19976 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21068 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #19461, #19476, #20338, #21122, #21138, #21251, #21252, #21254 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19463, #19757, #20695 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19464 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #20697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21328 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #19465, #20351 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19467 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.1, Type<=3) [RHS<=2]` | #19495, #19837, #19881, #19900, #20579, #21237, #21238 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20840 `Ca <- (K<=1.3, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #19468, #19590, #19939, #20128, #20876, #20907, #20962, #20971, #21147, #21361, #21525, #21552, #21553, #21554 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21425 `Ca <- (Ba<=1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #20322, #21354 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19474 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #20153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20146 `Ca <- (K<=0.5, Mg<=0.6, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #19475, #19478, #19956, #19960, #19961, #19980, #20150 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19479 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #19477, #19977, #20152, #20154 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19480, #19554, #19562, #19890, #20259, #20919, #21114, #21236, #21450 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #20922 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #19481, #20337, #20593, #21342 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19487, #19542, #19547, #20739 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21326 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #19483 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20556 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.4, Si<=0) [RHS<=2]` | #19485, #19774, #19929, #20158, #20227, #20669, #21145, #21151, #21152, #21474, #21498 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #19486 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.1, Si<=1.4, Type<=0) [RHS<=2]` | #19979, #20160 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19513 `Ca <- (Ba<=0, K<=1.5, Mg<=0.4, Na<=1, Si<=0.9) [RHS<=2]` | #19488, #19491, #19557, #20591, #20743, #20756, #21233 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19563 `Ca <- (Ba<=0, K<=1, Mg<=0.6, Na<=0.3, Si<=1.1) [RHS<=2]` | #19490, #19527, #19528, #19529, #19530, #19553, #20056, #20057, #20058, #20720, #20721, #20722, #20749 | sbilanciata × 10; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19492, #19515, #19996, #20341, #20352, #20407, #20513, #20582, #20927, #21098, #21133, #21144, #21327, #21457 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #20616 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #19493, #19514, #19544, #19545, #19790, #19846, #19879, #19910, #20294, #20508, #20590, #21322, #21490, #21493 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19497, #19855, #19885, #20209 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19498 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.3) [RHS<=2]` | #19531, #20020, #20584 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19501 `Ca <- (Ba<=1, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=2]` | #19792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21500 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887, #19983, #21477 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19503 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #20267, #21230 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #19505, #20408, #21434 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19532 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #19507, #19525, #19526, #19548, #20044, #20060, #20078, #20085, #20087, #20664, #20706, #20707, #20711, #20713, #20725, #20741, #20742, #20744, #21180, #21223, #21231, #21235 | sbilanciata × 13; condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19508 `Ca <- (Ba<=0, K<=0.5, Mg<=1.5, Na<=1, Si<=0.4) [RHS<=2]` | #20737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19875 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19511, #19793, #19797, #20299, #20580, #20691 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19516, #19533, #19551, #20055, #20080, #20755 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19517 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Si<=1.4) [RHS<=2]` | #20921, #21337, #21341, #21436, #21451 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #19546, #20035, #20041, #20043, #20049, #20050, #20072, #20081, #20082, #20083, #20106, #20107, #20585, #20596 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20558 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #19520, #20559, #20703 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21429 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #19523, #20668, #20753 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19534, #19558, #20700, #20765 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20926 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=2]` | #19535, #21125 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19536 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Na<=0.5, Si<=1.4) [RHS<=2]` | #21449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #20736, #20740 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19543 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.7, Si<=0.7) [RHS<=2]` | #20086, #20738, #20757, #21234 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20383 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Si<=0.1) [RHS<=2]` | #19549, #20385 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19981 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=1.5, Type<=4) [RHS<=2]` | #19552, #19880, #19905, #19978, #19982, #20576 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19555 `Ca <- (Ba<=1, K<=1.3, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #19791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20562 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #19560 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20834 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #19565, #19588, #19593, #20906 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20824 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #19569 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19570 `Ca <- (Al<=1.3, K<=0.2, Na<=0, Si<=0.2, Type<=2) [RHS<=2]` | #20909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20827 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=2]` | #19574, #19575, #19591, #20910 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19580 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #19583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20830 `Ca <- (Al<=0.5, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #19581, #20911 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19582 `Ca <- (Al<=0.1, K<=0.1, Na<=0.3, Si<=0.6, Type<=0) [RHS<=2]` | #19587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20479 `Ca <- (Al<=0, K<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19595 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20848 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #19599, #19600, #19601, #20849 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #19609, #19611, #20461, #21301 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19617, #20879, #20933, #21056, #21413, #21418 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20631 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #19618, #20419, #20782 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #20995 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20452, #20790 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21037, #21171 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19638 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #21028, #21167 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19640 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #21030 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #21018, #21031, #21169 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19645 `Ca <- (Al<=0.8, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20445 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #21022, #21038, #21172 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19649 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19661, #20474, #20991 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #19651, #20820 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19747 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #19654, #21424 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21000 `Ca <- (Al<=0.8, ID<=14, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19666, #21286 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21001 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=2]` | #19667, #21287, #21465, #21471 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20451 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Na<=1.4, Si<=0.2) [RHS<=2]` | #19669, #19672, #19674, #21289 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19671, #20428, #20435 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20637 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #19673 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19704, #20425 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19712, #20472, #21370 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21389 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #19713 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21402 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #19716 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21404 `Ca <- (Al<=0.1, ID<=6, K<=0.1, Si<=0.8) [RHS<=2]` | #19719 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19721 `Ca <- (Al<=0.1, ID<=7, K<=1.5, Mg<=1.4, Si<=1.1) [RHS<=2]` | #19722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20477 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #19724 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21405 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.7) [RHS<=2]` | #19725 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21388 `Ca <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=1.3) [RHS<=2]` | #19734, #21386 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19736 `Ca <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Si<=1.1) [RHS<=2]` | #21330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19738 `Ca <- (Al<=0.4, Ba<=0, ID<=15, K<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #21174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19743 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #20494, #20939, #21397 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21352 `Ca <- (Al<=0, K<=0.1, Na<=0) [RHS<=2]` | #19744 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21097 `Ca <- (Al<=0.8, K<=1.3, Mg<=0, Na<=0.4, Type<=2) [RHS<=2]` | #19752, #19999, #20659, #20666, #20676 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #19753, #19755, #20333, #20660, #20662 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #19758, #20001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21478 `Ca <- (Al<=0, Mg<=1.3, Na<=0.6, Si<=1.2) [RHS<=2]` | #19756, #21497 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19759 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #20260 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19760 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.3, Si<=1.1) [RHS<=2]` | #20003 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19767 `Ca <- (Al<=1.5, K<=0.8, Mg<=1.5, Na<=1.2, Si<=0) [RHS<=2]` | #19877, #19883, #19884, #19928, #20288, #20289 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19803 `Ca <- (Al<=1.3, K<=1.1, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #19770, #20236, #21190 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19773, #19856, #19859, #19882 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19783 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19873, #19874, #20010, #20201, #20202, #20283, #20291 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19778 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.3, Na<=1.3, Si<=0.3) [RHS<=2]` | #20011, #20301, #20859, #20868, #21526 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19779, #19784, #19860, #19864, #20024, #20203, #20211, #21206, #21533, #21535, #21549 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19781 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19824, #19867 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21532 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Si<=0.3, Type<=2) [RHS<=2]` | #19785, #20213, #21550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20384 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20370, #21207, #21359 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #19794, #19971 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19809 `Ca <- (Al<=1.3, K<=1.1, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #19798, #20218, #20692 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19800 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #20694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20680 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #19801, #20682, #20699 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20657 `Ca <- (Al<=0.8, Ba<=2, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #19802, #20698 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #19805, #20230, #21220 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20658 `Ca <- (Al<=1.5, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #19808, #20656 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19888 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.6, Si<=1.5) [RHS<=2]` | #19810, #19838, #19854, #19891, #20216, #20303, #21208 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20522 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19811, #20261, #20262, #20512, #20685, #20754, #21104, #21105, #21119 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19812 `Ca <- (Al<=1.3, K<=1, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=2]` | #20217, #20578, #21245 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19830 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #19813, #19832, #20271, #20272, #20274, #20275 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19814 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=2]` | #19923, #20198, #20258 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19815 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #20197, #20199, #20273 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #19818, #20016, #20017, #20305 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21527 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #19827, #20863, #20975 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19828 `Ca <- (Al<=0.8, K<=0, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #19865, #19866, #20302, #21530, #21540 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19964 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3, Si<=1.5, Type<=3) [RHS<=2]` | #19833, #20053, #20255, #20714 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #19842, #20037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20718, #20719 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19851 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.6, Si<=1.4) [RHS<=2]` | #19852, #19853, #19904, #19966, #20306, #21186 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19892 `Ca <- (Al<=1.1, K<=1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #19857, #20220, #20228, #20229, #21188, #21216 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19861 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.9, Na<=1.1, Si<=0.3) [RHS<=2]` | #20066, #20976, #20977, #21193, #21205 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19868 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #20268 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20269 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19872 `Ca <- (Al<=0.9, K<=1, Mg<=1.5, Na<=0.4, Si<=0.4) [RHS<=2]` | #19897, #20046, #20276 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19893 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #20696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19898 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=2]` | #19896, #19901, #20093, #20270, #20304 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20847 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #19899, #19919, #20127, #21148, #21153 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19903 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.5, Si<=1.5) [RHS<=2]` | #19927, #20760 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20382 `Ca <- (Al<=0, K<=0, Mg<=1.5, Si<=1.5) [RHS<=2]` | #19907, #20826, #20833 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19908 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #21135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20613 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19909, #21485 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19912 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=1.5, Si<=0.1) [RHS<=2]` | #19968, #19969, #19970, #20321 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19937 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #19913, #19995 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21310 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #19920 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20144 `Ca <- (K<=0.5, Mg<=1.3, Na<=1, Si<=0.6, Type<=0) [RHS<=2]` | #19922, #19926, #20135, #20142 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20549 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.6) [RHS<=2]` | #19932 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20767 `Ca <- (Al<=0, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19934, #20731, #20825, #20967 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19935 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=1.2, Type<=4) [RHS<=2]` | #19955, #20054 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20155 `Ca <- (K<=0.4, Mg<=0.9, Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #19946, #20122, #20143, #20145, #20149, #20187, #20245, #20249, #20265, #20266, #20277, #20279, #20316, #20317 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19951, #19953, #19959, #20246, #20247, #20251, #21185 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19949 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.4, Si<=1.4, Type<=0) [RHS<=2]` | #19984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21062 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19957, #20250, #21108 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21317 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #19958, #20237, #20256, #20257, #20308, #21107 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19962 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #19972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19963 `Ca <- (Al<=0.2, Mg<=0.8, Na<=0.4, Si<=1.5, Type<=0) [RHS<=2]` | #20307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21059 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #19967, #20123, #20188, #20916, #21311 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19973 `Ca <- (Al<=0.7, Mg<=1.3, Na<=0.4, Si<=0.3, Type<=0) [RHS<=2]` | #20573 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19974 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19975, #20157 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21150 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20667 `Ca <- (Al<=1.5, Ba<=1, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #19997, #20186 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21475 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #19998, #20688 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20000 `Ca <- (Al<=0.5, Ba<=1, K<=1.3, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=2]` | #20002, #21214 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20005 `Ca <- (Al<=1.5, Ba<=1, K<=1.1, Mg<=0, Na<=1.5, Si<=0.3) [RHS<=2]` | #21224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20007 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.7) [RHS<=2]` | #20855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20858 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=2]` | #20013, #20869 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20014 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #20061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20677 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1) [RHS<=2]` | #20028, #20033, #20036, #20094, #20595, #20673, #20704, #21209, #21241 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21211 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=4) [RHS<=2]` | #20029, #20076, #21250 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #20038, #20042, #21229 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20979 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.4, Type<=2) [RHS<=2]` | #20064, #20862, #20864, #20870, #20874, #20974, #20983 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20681 `Ca <- (Al<=0.5, Ba<=1, Mg<=0, Na<=1.5, Si<=0.7) [RHS<=2]` | #20069 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20070 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=2]` | #21196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20073 `Ca <- (Al<=0.4, Ba<=1, K<=1.3, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=2]` | #20098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20090 `Ca <- (Al<=0.9, Ba<=0, K<=0.9, Mg<=0.2, Na<=1.3, Si<=1.4) [RHS<=2]` | #21239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20097 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.7, Si<=0.6) [RHS<=2]` | #21232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20110 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #20116, #20395, #20396, #20602, #21505 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #20400 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #20112, #20393 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #20114, #20779 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21428 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20323, #20621, #20625, #20626, #20851, #21356, #21366, #21523, #21539, #21545, #21547, #21551 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20133 `Ca <- (K<=0.1, Mg<=1.5, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #20131, #20282 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20324 `Ca <- (K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #20132, #20137 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20134 `Ca <- (K<=0.5, Mg<=1.5, Na<=1, Si<=0.4, Type<=0) [RHS<=2]` | #20192, #20193 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20141 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #20319, #21116 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21124 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #20156, #21109, #21127 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21110 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.5, Na<=1, Type<=0) [RHS<=2]` | #20161, #20240, #20241, #21130 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21067 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #20163, #21066, #21126, #21139 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20167 `Ca <- (ID<=15, K<=0.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=2]` | #20164, #20165, #20169, #20534, #20537, #20539 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #20172 `Ca <- (ID<=14, K<=0.2, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20176 `Ca <- (ID<=15, K<=0, Na<=1.4, Si<=0.8, Type<=0) [RHS<=2]` | #20943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20661 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #20194, #20678 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21534 `Ca <- (Al<=0.8, K<=1.3, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #20205, #20284, #20285, #20287, #20292, #20293, #20300, #20964 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20208 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.5, Na<=0.6, Si<=0.9, Type<=4) [RHS<=2]` | #20207, #20210 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21212 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #20215, #21248 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21433 `Ca <- (Al<=1.1, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=2]` | #20238, #20728, #21115 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21524 `Ca <- (Al<=1.3, K<=0.4, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #20239, #20852, #20981 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20242 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #20281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20253 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #21228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #20280, #21128 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21536 `Ca <- (Al<=0.8, K<=1.3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=2]` | #20290, #20982 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20326 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #21199, #21200 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #20327, #20917, #21136, #21313 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #20328, #21099, #21120, #21121, #21140 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #21213, #21350, #21443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20331 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.3, Na<=1, Type<=4) [RHS<=2]` | #20586, #21346, #21347, #21438 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20332 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #20675, #21181 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20336 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=0.7, Type<=1) [RHS<=2]` | #21118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #20339, #21123, #21137 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20344, #20506, #20702, #21132 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20346 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #21455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20670 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Si<=1.5) [RHS<=2]` | #20347, #21456 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20348, #20918 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20356 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #20844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20371 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #20776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #20378, #20965 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #21338, #21440, #21441 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20563 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.2, Si<=1.4) [RHS<=2]` | #20410, #20726, #20923, #21112 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #21445, #21447 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20423 `Ca <- (ID<=10, K<=1.2, Mg<=1.5, Na<=1.4, Si<=0.3) [RHS<=2]` | #20424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20446 `Ca <- (Ba<=0, ID<=5, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #20807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21381 `Ca <- (Al<=0.8, ID<=5, Mg<=1.5, Si<=0.2) [RHS<=2]` | #20447 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21420 `Ca <- (Ba<=1, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=2]` | #20450, #21561 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21096 `Ca <- (Ba<=0, ID<=13, K<=1.5, Mg<=0.6, Na<=0.3) [RHS<=2]` | #20462, #20475, #20817, #21088 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21095 `Ca <- (Ba<=0, ID<=15, K<=1.5, Mg<=0.4, Na<=0.3) [RHS<=2]` | #20469, #20812, #20818 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20483 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #21507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20484 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #21508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20486 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #20498, #21514, #21515 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #20496, #21282, #21512 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20497 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #21281, #21513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21055 `Ca <- (Al<=0.1, ID<=3, Si<=1.4) [RHS<=2]` | #20500, #20891, #21412 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20503 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #20517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21486 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Si<=1.5) [RHS<=2]` | #20505, #21319 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20510 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20924, #21101, #21102, #21106 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #21103 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21318 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.1, Type<=4) [RHS<=2]` | #20514, #20518, #20519 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20531 `Ca <- (Al<=0.8, ID<=12, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #20535, #21519 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20768 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #20551, #20674, #20689, #20705, #20752, #21217, #21218, #21219 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20555 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #21146, #21476 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #20761, #21495 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20635 `Ca <- (ID<=9, K<=0, Mg<=0, Na<=1.5) [RHS<=2]` | #20996 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20638 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #20647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20648 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20686 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.5) [RHS<=2]` | #20710, #21210, #21240 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20693 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #20759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21439 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #20763, #21202, #21340, #21343, #21345 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20771 `Ca <- (Al<=0, Ba<=1, Mg<=0.2, Si<=0.8) [RHS<=2]` | #21481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20777 `Ca <- (Al<=0.9, Ba<=0, Mg<=0, Si<=0.2) [RHS<=2]` | #21393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20778 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #21504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20788 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20795, #21076 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20819 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.3, Na<=1.3) [RHS<=2]` | #20789, #21291 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21166 `Ca <- (Al<=0.2, ID<=15, Mg<=1.3, Na<=0.3, Type<=0) [RHS<=2]` | #20791, #20803, #21019, #21160 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20802 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #20811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20808 `Ca <- (Al<=0.5, Ba<=0, ID<=10, Mg<=0.8, Na<=0.7) [RHS<=2]` | #20804, #20809 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20806 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #21091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20813 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5) [RHS<=2]` | #21092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #20850 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20963 `Ca <- (Al<=0.1, Ba<=1, Mg<=1.3, Si<=1, Type<=1) [RHS<=2]` | #20871, #20872 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20892 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.3) [RHS<=2]` | #21463 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20893 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #21262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20900 `Ca <- (Al<=0.4, ID<=2, K<=0, Na<=1.5) [RHS<=2]` | #21417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20945 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #20946, #20950 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20955 `Ca <- (Ba<=0, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #20956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #20957 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21008 `Ca <- (Al<=1.3, ID<=15, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #21080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21079 `Ca <- (Ba<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=2]` | #21082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21312 `Ca <- (Al<=0, Mg<=1.3, Na<=0.3, Type<=0) [RHS<=2]` | #21117 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21309 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=1.3, Si<=1.5) [RHS<=2]` | #21178, #21290 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21266 `Ca <- (ID<=2, K<=0.3, Na<=1.4, Si<=0.2) [RHS<=2]` | #21396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21307 `Ca <- (Ba<=0, ID<=15, K<=0.9, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #21304, #21305 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21316 `Ca <- (Al<=0, Mg<=0.4, Na<=1.5, Type<=1) [RHS<=2]` | #21538 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21431 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #21334 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21432 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=2]` | #21335 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21453 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.1, Na<=0.9) [RHS<=2]` | #21344 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21454 `Ca <- (Al<=0.3, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #21349, #21452 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21358 `Ca <- (Al<=0, Mg<=1.3, Si<=1, Type<=1) [RHS<=2]` | #21556 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542, #21543 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21363 `Ca <- (Al<=0.1, Mg<=1, Si<=1.3, Type<=0) [RHS<=2]` | #21362, #21364, #21544, #21548 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21369 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=2]` | #21479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21421 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21517 `Ca <- (Al<=0.8, ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21565 `Ca <- (Al<=0, ID<=15, Na<=0) [RHS<=1]` | #21572, #21606, #21641, #21659, #21687, #21793, #21837, #21838, #21933, #21936, #21942, #21949, #22059, #22275, #22339, #22573, #22776, #22777, #22924, #23039, #23058, #23103, #23117, #23118, #23128, #23130, #23138, #23150, #23387, #23580, #23620, #23717, #23725, #23780, #23801 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21567 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #22545 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23207, #23633, #23760 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23104 `Ca <- (Al<=0.1, K<=1, Mg<=1.4, Na<=0) [RHS<=1]` | #21569, #23468, #23476 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #23758 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21571 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #21603, #21605, #21671, #21674, #21865, #22102, #22305, #22338, #23205 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21573 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #21839 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #21840, #22130 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21582, #21708, #21841, #21843, #21853, #22131, #22255 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21576 `Ca <- (Al<=0.2, ID<=3, Mg<=1.5, Na<=0.4, Si<=0.9) [RHS<=1]` | #21716 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23126 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.9) [RHS<=1]` | #21577, #21596 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23122 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #21579, #22065, #23048, #23093 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21581 `Ca <- (Al<=0.4, ID<=13, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #21580, #21842, #22132 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21583 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #21618, #21844, #22093 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21584 `Ca <- (Al<=0.5, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21585 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21820, #21848, #22223 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21587 `Ca <- (Al<=0.2, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #21627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21664 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=1]` | #21590, #21660, #21675, #21685, #21715, #21766, #22254, #22276 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22991 `Ca <- (ID<=15, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #21591, #21616, #23059 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22097 `Ca <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=1]` | #21594, #21597, #21714, #22141, #22149, #22156, #22159, #22297, #22356, #23270, #23369, #23417 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #21595 `Ca <- (Al<=0.5, ID<=9, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=1]` | #22075, #22980, #23063 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22101 `Ca <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.5) [RHS<=1]` | #21598, #21599, #21917, #23127, #23272, #23381, #23427, #23705 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23484 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #21600, #21710, #21757, #21758, #22076, #22085, #23062, #23069, #23070, #23087, #23137, #23188, #23275, #23276, #23515, #23583, #23804 | condizione ridondante × 17 |
| RHS=Ca, soglia 1 | #23172 `Ca <- (ID<=9, K<=0.3, Mg<=1.4, Na<=0) [RHS<=1]` | #21601, #21817, #22179, #22192, #22202, #22203, #22204, #22973, #22998, #23010 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #21614 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21602, #23049 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22996 `Ca <- (ID<=8, K<=0.4, Mg<=1.3, Na<=0.1, Si<=0.8) [RHS<=1]` | #21604, #22184 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21857 `Ca <- (ID<=8, K<=1.3, Mg<=0, Si<=0.1) [RHS<=1]` | #21608, #21620, #21751, #21858, #22260, #22314 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21610 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #21700, #22993 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21611 `Ca <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.1, Si<=1.5) [RHS<=1]` | #22987, #23065 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21612 `Ca <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4, Si<=1) [RHS<=1]` | #22988, #22989, #23045, #23488 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #21613 `Ca <- (Al<=0.5, ID<=15, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21615, #21752, #22190, #23599 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21617 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #21851, #22194, #23050, #23060, #23061 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21624 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #21619, #21625, #23091 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21621 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #23052, #23055 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21622 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #22990, #23092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21623 `Ca <- (Al<=0.2, ID<=5, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=1]` | #21852, #23031 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22986 `Ca <- (ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #21626, #21628, #22974, #23030 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21630 `Ca <- (Al<=0.3, ID<=15, K<=0, Si<=0.2, Type<=1) [RHS<=1]` | #22261, #22290 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23706 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #21631, #21916 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21632, #21704, #21919, #21940, #21964, #22344, #23424, #23511, #23640 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21634, #21809, #21962, #22345, #23500, #23660, #23671 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21635 `Ca <- (Al<=0.3, ID<=11, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21637, #21905, #21906 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21639 `Ca <- (Al<=0.2, ID<=3, K<=1.3, Si<=0.2, Type<=0) [RHS<=1]` | #23038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21642 `Ca <- (Al<=0.1, ID<=8, K<=0, Si<=1.5, Type<=1) [RHS<=1]` | #21931, #21955 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21645 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=1]` | #21650, #22569, #23638, #23681, #23682, #23683, #23732, #23792, #23807, #23808 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21647 `Ca <- (Ba<=0, ID<=7, Mg<=0, Si<=0.2) [RHS<=1]` | #23056 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21649 `Ca <- (Ba<=0, ID<=1, Mg<=0, Si<=1.1) [RHS<=1]` | #23095, #23668 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21651 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21774 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21652 `Ca <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1]` | #21683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21653 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21657 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #21655, #21656, #21665, #22300, #22304, #22336 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21658 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21764, #21768, #23374 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21662 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0.3, Si<=1.5) [RHS<=1]` | #21661, #23367 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21663 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #23054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21667 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=1]` | #23366, #23368, #23370 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23084 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=1.4, Si<=0.3) [RHS<=1]` | #21668, #21680, #21748, #21765 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21669 `Ca <- (Al<=0, Ba<=0, ID<=15, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21688, #22282, #22283, #22340 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23697 `Ca <- (Al<=0.1, ID<=3, K<=1.3, Si<=0.9) [RHS<=1]` | #21670, #21945, #22267, #23379 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21672 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21673 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=0.9, Si<=1.5) [RHS<=1]` | #22299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22324 `Ca <- (Al<=0.5, ID<=2, K<=1.3, Mg<=0.2, Si<=0.4) [RHS<=1]` | #21678, #22325, #22369 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21679 `Ca <- (Al<=0.8, Ba<=0, ID<=1, Mg<=1.5, Si<=0.9) [RHS<=1]` | #21689, #23089, #23688, #23693, #23694 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21681 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21761, #21763, #21770 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22326 `Ca <- (Al<=0.3, ID<=7, K<=1.3, Mg<=1, Si<=0.3) [RHS<=1]` | #21684, #22125 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21686 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1]` | #21712, #22364, #23375, #23495, #23678 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21690 `Ca <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #21705, #23513 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #22110, #23428, #23443, #23465 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21693 `Ca <- (ID<=4, K<=1.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #21694, #21713, #22090, #23097, #23689 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21695 `Ca <- (ID<=15, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #21822, #21830, #22162, #22180, #22225, #22237, #22239, #23421 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23183 `Ca <- (ID<=4, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #21696, #23174, #23437 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23714 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #21697, #21908, #21930, #21932, #21961, #21963, #22117, #22321, #22818, #23510 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #21698 `Ca <- (ID<=2, K<=0.5, Mg<=0.4, Na<=1.1, Type<=0) [RHS<=1]` | #21699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21701 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #23024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21702 `Ca <- (ID<=3, K<=1.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #23489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21703 `Ca <- (ID<=3, K<=1.1, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1]` | #23359 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21706 `Ca <- (ID<=1, K<=0.2, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #23447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22965 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #21707, #22724, #22932, #22963, #23149, #23267, #23799 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23067 `Ca <- (Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #21709, #22186 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21717 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #21719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21721 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.7) [RHS<=1]` | #23598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21722 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.6, Na<=1.5, Si<=1.5) [RHS<=1]` | #23646, #23647, #23677 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21723 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.5) [RHS<=1]` | #21779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21724, #21725, #21726, #21781 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21729 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.9, Na<=1.5, Si<=1) [RHS<=1]` | #21728, #21730, #23157 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23516 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21731, #23615, #23672 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23044 `Ca <- (Ba<=0, ID<=6, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #21733, #22960, #23074, #23098, #23274, #23658 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23279 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.3, Na<=1.5) [RHS<=1]` | #21736, #23278 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23082 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=1]` | #21737, #21738, #21759 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21815 `Ca <- (ID<=15, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #21739, #22063, #22163, #22957, #23162, #23163 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21740 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=1, Na<=1.5, Si<=0.4) [RHS<=1]` | #22069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21760 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #21741, #21746, #21747 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21771 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #21742, #21769, #22086 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23081 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #21743, #21756 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23075 `Ca <- (Ba<=0, ID<=6, Mg<=1.3, Na<=0.1, Si<=0.7) [RHS<=1]` | #21744, #22072, #23042 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21745 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #23360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23077 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21749, #22187, #22985 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23066 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #21750, #22188 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23005 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #21753, #22195, #23078 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21754, #23027 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23080 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #21755, #21778 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21762 `Ca <- (Al<=0.5, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7, Si<=0.3) [RHS<=1]` | #22210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21773 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #22229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21775 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #21776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21777 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.9, Na<=1.5, Si<=1.5) [RHS<=1]` | #22235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23415 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21780, #22226, #22233 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21863 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=1.1) [RHS<=1]` | #21782, #23073, #23287, #23600 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23169 `Ca <- (ID<=1, K<=1.3, Mg<=0, Na<=1.5) [RHS<=1]` | #21783, #22332, #23072, #23461, #23623 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22040 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #21785, #21969, #22385, #22596, #22600 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22024 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=1]` | #21786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23288 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #21787, #21789, #22052, #22257, #22633 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23151 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #21788, #21868, #21896, #22035, #22933, #23303 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #23123 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #21790, #21904 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21791 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Na<=0.7, Si<=0.2) [RHS<=1]` | #21944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21794 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #21965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21795 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #22100, #23577 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21796 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #23173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21798 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21799 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #22104, #23178, #23281, #23462 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21915 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.4, Si<=0.9) [RHS<=1]` | #21800, #21920, #21959, #22143, #22970, #23036 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23719 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #21802, #21938, #22114, #22293, #22972, #23728 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22994 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.1, Si<=0.6) [RHS<=1]` | #21803, #22073, #22077, #22151 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21825 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #21805, #21829, #22958, #23164 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #21806, #23686 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21808 `Ca <- (ID<=6, K<=0.7, Mg<=0.6, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21807, #23152 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23873 `Ca <- (Ba<=2, ID<=11, K<=0.5, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #21810, #22360 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21813 `Ca <- (ID<=15, K<=0.4, Mg<=1, Na<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #21811, #21812, #21818 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21814 `Ca <- (ID<=15, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21831 `Ca <- (ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #21819, #21834, #22215, #22222, #22238, #23161 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22165 `Ca <- (Al<=0.5, ID<=8, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #21821, #22199, #22219, #22224 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #21824 `Ca <- (ID<=7, K<=0.4, Mg<=1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #22228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21827 `Ca <- (ID<=3, K<=0.8, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21828 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21832 `Ca <- (ID<=15, K<=1.2, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22062, #22161, #22164, #22173, #22193, #22956, #23156 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21835 `Ca <- (ID<=15, K<=1.3, Mg<=1, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #22174, #22242 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22068 `Ca <- (Ba<=1, ID<=15, Mg<=1, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #21845, #22955 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23131 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #21846, #21847, #22981, #23111, #23114 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21849 `Ca <- (Al<=0.8, ID<=8, Mg<=1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #21850, #22066 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21854 `Ca <- (Al<=0.1, K<=1.3, Na<=0, Type<=0) [RHS<=1]` | #22762, #22862, #22867, #22869 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21861 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1]` | #21923, #21958, #22315, #23572 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21862 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #21864, #22319, #22323, #23621, #23624 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22945 `Ca <- (Al<=0, K<=0.4, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21866, #21881, #21894, #21900, #22443, #22458, #22824, #22833, #23256, #23343, #23396 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22934 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #21869, #22485 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22935 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #21870, #21893, #22947, #22950, #23266, #23316, #23317, #23348, #23810, #23814, #23838 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21873 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #22602, #22638, #22722 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #22654, #23325 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21875 `Ca <- (Al<=1, Ba<=1, K<=0.3, Mg<=0.7, Si<=0) [RHS<=1]` | #22430, #22465, #22513 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23261 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #21877, #21878, #21902, #23321, #23322 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22943 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1]` | #21879, #22401, #22431, #22783, #22905, #23107, #23338, #23341, #23393 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21880 `Ca <- (Al<=0, Ba<=1, K<=0.5, Mg<=0.4, Si<=1.5) [RHS<=1]` | #21895, #23209, #23631, #23743, #23754 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21882 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=1.4) [RHS<=1]` | #23344 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22942 `Ca <- (Al<=0, K<=0.1, Mg<=1.3, Si<=0.5) [RHS<=1]` | #21883, #22441, #22442, #22444, #22459, #22714, #22780, #22822, #22823, #22944 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22609, #22610 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21885 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.5) [RHS<=1]` | #23737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21886 `Ca <- (Al<=0, Ba<=1, K<=0.3, Mg<=1.2, Si<=0.9) [RHS<=1]` | #21897, #22605, #22635, #22708, #23199, #23212, #23339, #23536 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22951 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0) [RHS<=1]` | #21887, #21898, #22017, #22399, #22440, #22502, #22519, #22525, #22529, #22560, #22561, #22570, #23202, #23247, #23264, #23342, #23402, #23403, #23413, #23480, #23568, #23635, #23636, #23777, #23784, #23785, #23859 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #23299 `Ca <- (Al<=0, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=1]` | #21888, #22451 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21889 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21890 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22005 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21891 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22617 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21892 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.8, Si<=0.2) [RHS<=1]` | #22003, #22618 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #21899, #22009, #22456, #22474, #22481, #22512, #22706, #22840, #22850, #22851, #22889, #22890, #22891, #23232, #23548, #23862 | condizione ridondante × 16 |
| RHS=Ca, soglia 1 | #21909 `Ca <- (Al<=0.3, ID<=15, K<=0, Na<=0.2, Si<=1.5) [RHS<=1]` | #21910, #22053, #23037, #23590 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21911 `Ca <- (Al<=0.3, ID<=15, K<=0, Na<=0.3, Si<=0.3) [RHS<=1]` | #22346, #22968, #23460, #23591, #23592 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21912 `Ca <- (Al<=0.8, ID<=2, K<=0, Na<=0.1, Si<=1.5) [RHS<=1]` | #21913, #23033 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21918 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=1]` | #21921, #21960 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21922 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=1.5, Si<=0.5) [RHS<=1]` | #22128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21927 `Ca <- (Al<=0.3, ID<=13, K<=0, Na<=0.4, Si<=0.3) [RHS<=1]` | #22816 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21935 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #21937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23136 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #21939, #23113 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23576 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=0.5) [RHS<=1]` | #21941 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23711 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #21946 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23140 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #21953 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23120 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #21957 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23723 `Ca <- (Al<=0.7, ID<=1, K<=0.4, Si<=0.9) [RHS<=1]` | #21966, #21968, #22112, #23273, #23286, #23356, #23382, #23463, #23730 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #21967, #23053, #23385, #23679, #23684, #23690, #23731 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23314 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.5, Si<=0.6, Type<=1) [RHS<=1]` | #21970, #21972, #22004 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22041 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.2, Type<=1) [RHS<=1]` | #21971, #23315 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23223 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.4, Si<=0.6) [RHS<=1]` | #21973, #23213, #23539 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23248 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.4, Si<=0.7) [RHS<=1]` | #21975, #22645, #22701 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22697 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #22628, #22642, #22678, #22713 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22643 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21978, #22002, #22691 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22650 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21979, #22625, #22661, #22676 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22651 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #21980, #23328 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21996 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.5, Na<=0.7, Si<=1, Type<=1) [RHS<=1]` | #21984, #21995 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22668 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #21985, #21986, #22657, #22664, #22689 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #21988, #22704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22660 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.6) [RHS<=1]` | #21989, #21990, #22682 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21997 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.7, Na<=1.5, Si<=1.1, Type<=1) [RHS<=1]` | #22001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23752 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #21998, #23523 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22623 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Na<=1.5, Si<=1.4) [RHS<=1]` | #21999, #22000, #22630, #22631, #22688, #23330, #23331, #23332, #23337 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22006, #22428, #22540, #22779, #22886, #22904, #23198, #23541, #23819 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #23200 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22007, #22008, #22718, #22720, #23206, #23327, #23549 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22010 `Ca <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #22470, #22580 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23146 `Ca <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #22011, #22021, #22028, #22033, #22683, #23236, #23239, #23309 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22550 `Ca <- (Al<=0.8, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22012, #22581 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22015, #23408, #23534, #23554, #23555 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23454 `Ca <- (K<=0.1, Mg<=1.4, Na<=0, Type<=0) [RHS<=1]` | #22018, #22556, #22582, #22756, #22757, #22855, #22860 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22928 `Ca <- (Al<=0.3, Na<=0, Si<=0.2, Type<=2) [RHS<=1]` | #22019, #22027, #22036, #22039, #22379, #22557, #22769, #22931, #23308 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22020 `Ca <- (Ba<=1, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22579, #22765 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22022 `Ca <- (Ba<=1, K<=0, Mg<=1.5, Na<=0, Si<=0.5) [RHS<=1]` | #22032, #23046, #23386, #23588 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23290 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #22023, #22853, #23147 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23250 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.4, Na<=0, Si<=0.9) [RHS<=1]` | #22026, #22662, #23204, #23745 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22029 `Ca <- (Ba<=0, K<=0.2, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=1]` | #22590, #22759, #23241, #23558 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22030 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #22677, #22705 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22929 `Ca <- (Al<=0.4, Na<=0, Si<=0.1, Type<=2) [RHS<=1]` | #22031, #22494 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22042 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #22436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23302 `Ca <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #22043 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22044 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #22136 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22047 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.3, Type<=2) [RHS<=1]` | #22055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22048 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.1, Type<=2) [RHS<=1]` | #22382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22920 `Ca <- (Al<=0.1, Na<=0, Si<=0.6, Type<=1) [RHS<=1]` | #22058, #22413, #23099, #23763 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22925 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #22060 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23297 `Ca <- (Al<=0.1, K<=0.1, Na<=0, Si<=0.4) [RHS<=1]` | #22061 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23051 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #22067 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23068 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=0.1, Si<=0.8) [RHS<=1]` | #22074 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22078 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22080, #22081, #22084, #22088, #23685, #23687 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23692 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #22082, #22083, #23372, #23373 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23071 `Ca <- (Ba<=0, ID<=15, Mg<=0, Na<=0.2, Si<=0.3) [RHS<=1]` | #22092, #23604 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22094 `Ca <- (Ba<=0, ID<=5, Mg<=0, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #23605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22098 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22108, #23282, #23284, #23445, #23446, #23487 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22103 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #22105, #22971, #23186, #23442, #23444, #23456, #23457 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23581 `Ca <- (ID<=1, K<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #22106, #23134, #23285, #23803 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22107 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23696 `Ca <- (Ba<=0, ID<=2, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #22113, #22370, #23882 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22115 `Ca <- (ID<=5, K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #22294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23716 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #22116, #22295, #22320 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22121 `Ca <- (ID<=10, K<=1.3, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22118, #22124 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22119 `Ca <- (ID<=15, K<=0.5, Mg<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #22122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22359, #22361, #22362, #22363, #23874, #23877, #23878 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22126 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22213 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22127 `Ca <- (ID<=4, K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22177 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22133, #22206 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22266 `Ca <- (Al<=0.7, ID<=10, K<=0, Mg<=1.5, Si<=0.4) [RHS<=1]` | #22134, #22140 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22135 `Ca <- (Al<=1.3, ID<=14, K<=0, Mg<=1.5, Na<=0.5, Si<=0.5) [RHS<=1]` | #22139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23426 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1]` | #22138, #22249, #23439 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22278 `Ca <- (Al<=0.4, ID<=15, K<=1.3, Mg<=0.4, Si<=0.1) [RHS<=1]` | #22142, #22279, #22280, #22303, #22322 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22145 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Mg<=1.1, Na<=0.4, Si<=0.5) [RHS<=1]` | #22146, #22176, #22227 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22251 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.8, Na<=0.4, Si<=1.5) [RHS<=1]` | #22147, #22250, #22252, #22253 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22148, #22150 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22329 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.4, Si<=0.2) [RHS<=1]` | #22152, #22248, #22365, #23649 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #22154, #22155, #22157, #22158 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22160 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #22175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22170 `Ca <- (Al<=0.6, ID<=10, K<=0.1, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #22166, #22168, #22169, #23155 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22984 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #22171, #22236, #23587 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22992 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #22178, #22191, #22196, #23004 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22181 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #22234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23008 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #22183, #22200 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23043 `Ca <- (Ba<=1, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #22189, #23158, #23503 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23029 `Ca <- (ID<=6, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #22197, #22198 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #22205, #23011, #23435, #23441 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22316 `Ca <- (Al<=0.5, ID<=10, K<=1.3, Mg<=0.1, Si<=0.3) [RHS<=1]` | #22207, #22211 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22317 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=0.7, Si<=0.3) [RHS<=1]` | #22208, #22230 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22209 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=1]` | #22220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22212 `Ca <- (Al<=0.3, ID<=10, K<=1.3, Mg<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #22214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #22216 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22982 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #22218 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22977 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #22221 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22231 `Ca <- (Al<=0.3, ID<=6, K<=1.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23703 `Ca <- (Al<=0.3, ID<=15, K<=0, Si<=0.1) [RHS<=1]` | #22240, #23017 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23041 `Ca <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=1]` | #22241, #23436 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23012 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22243 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22244 `Ca <- (Al<=1.5, ID<=9, K<=0, Mg<=1.5, Na<=0.6, Si<=1.5) [RHS<=1]` | #22371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22311 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #22245, #23159, #23160 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22309 `Ca <- (Al<=0.3, ID<=15, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22246, #22274, #22310 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22328 `Ca <- (Al<=0.5, ID<=8, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22247 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22259 `Ca <- (Al<=1.5, ID<=10, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #22264, #22307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22265 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #22287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22272 `Ca <- (Al<=0.1, ID<=10, K<=0.5, Mg<=0.9, Si<=1.3) [RHS<=1]` | #22269, #22270, #22271, #22281, #22333, #22337, #22349, #22354, #23496 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22292 `Ca <- (Al<=0.2, ID<=15, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22273, #22348 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #22277, #23002, #23016 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22284 `Ca <- (Al<=0.8, ID<=1, K<=1.3, Mg<=0.9, Si<=1.1) [RHS<=1]` | #22341, #22366, #22367, #22368, #23026, #23876, #23879, #23880, #23881 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22286 `Ca <- (Al<=0.2, ID<=10, K<=0, Mg<=1.2, Si<=1.1) [RHS<=1]` | #22291, #22352, #23490 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22298 `Ca <- (Al<=0.1, ID<=10, K<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1]` | #22351, #23502 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22301 `Ca <- (Al<=0.2, ID<=8, K<=1.3, Mg<=1.3, Si<=0.4) [RHS<=1]` | #22331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23722 `Ca <- (Al<=0.2, ID<=2, K<=1.3, Si<=0.2) [RHS<=1]` | #22308, #23384 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23014 `Ca <- (ID<=4, K<=1.2, Mg<=0.2, Na<=1.4, Si<=0.3) [RHS<=1]` | #22312, #22330 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22334 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0, Si<=0.4) [RHS<=1]` | #22959 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22335 `Ca <- (Al<=0.2, ID<=10, K<=0, Mg<=0, Si<=1.1) [RHS<=1]` | #23734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23700 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #22343, #23491, #23586, #23641 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23464 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #22347 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22358 `Ca <- (Al<=0.1, ID<=15, K<=0.5, Mg<=0.9, Si<=1.3, Type<=0) [RHS<=1]` | #22350, #22353, #22355, #22357, #23497, #23498, #23499, #23501, #23508 | sbilanciata × 9 |
| RHS=Ca, soglia 1 | #23781 `Ca <- (Al<=0.4, Mg<=1.4, Na<=0, Si<=0.5) [RHS<=1]` | #22372, #22388, #22412, #22495, #22496, #22497, #22848, #22849, #23101 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22375 `Ca <- (Al<=0.2, K<=1.3, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #23816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22378 `Ca <- (Al<=1.3, K<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22380 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #22389, #22425 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22384 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #22593 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #22391, #22450, #22487, #22489, #22536, #22894, #23825, #23858, #23871 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22398 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #23812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22914 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #22400, #22568, #22572, #22585, #22588, #22745, #22747, #22748, #22749, #22750, #22781, #22782, #23637, #23849, #23864 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22915 `Ca <- (K<=0.4, Mg<=1, Si<=0, Type<=0) [RHS<=1]` | #22402, #22539, #22562, #22921, #23414, #23778, #23787, #23833, #23850 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22403, #22559 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832, #23522 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22409, #22438, #22439, #23211, #23217, #23246, #23412, #23861 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #22567 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.4, Type<=3) [RHS<=1]` | #22411, #22589, #22611 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #22414 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22416 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.5) [RHS<=1]` | #22415, #22575 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22417 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22612 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22419 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #22418, #22480, #22790 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22420 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #22615 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22427 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #22421, #22462, #22789 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22423 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #22791 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23869 `Ca <- (Al<=0.4, K<=0.1, Mg<=1, Si<=0.1, Type<=3) [RHS<=1]` | #22424, #22486, #22509, #22510, #22535, #22619, #22699, #23870 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22429 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #22627 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22447 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #22434, #22702, #22827 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22446 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22435, #22448, #22449, #22826, #22828, #22829 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23216 `Ca <- (Al<=0.4, Ba<=0, Mg<=1, Na<=0.6, Si<=0.1) [RHS<=1]` | #22437, #23218, #23564, #23565 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22445 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #22825, #23215 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22452 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.4, Na<=0.2, Si<=0.2) [RHS<=1]` | #22637 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22517, #22880, #23233, #23547 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22574 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23766 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22457, #22528, #22707 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22461 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #22493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22463 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #22515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22464 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22479, #22665, #23234 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22466 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.7, Na<=1.3, Si<=0.1) [RHS<=1]` | #22514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22467 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #22473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22613 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22469 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22475, #23235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23774 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #22471, #22476, #22482, #22511, #22755, #22758, #22859, #22868, #23196 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23231, #23546 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22484 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22478, #23238 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22491, #23544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22492 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #23533 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22498 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22501 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #22887, #23243, #23562 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22503 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.1, Na<=1.5, Si<=0.1) [RHS<=1]` | #22532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22516 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #23251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22526 `Ca <- (Al<=0.1, K<=0.8, Mg<=0.7, Na<=1.5, Si<=0.2) [RHS<=1]` | #22723, #22907 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22530 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #23229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22531 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #23254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22948 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #22533, #22534 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22537 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #23563 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22538 `Ca <- (Al<=0.1, K<=1, Mg<=0.7, Na<=1.5, Si<=0.1) [RHS<=1]` | #22906 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22543 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #22565, #23227, #23543 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22546 `Ca <- (Al<=0.1, Mg<=1.4, Na<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #23851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23389 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #22547, #23809 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23618 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #22551, #22552, #22810, #23827, #23847 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22558 `Ca <- (Al<=0.8, Mg<=1.3, Na<=0.1, Si<=0.1, Type<=0) [RHS<=1]` | #22751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22564 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Si<=0, Type<=2) [RHS<=1]` | #22571, #23839, #23866 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22566 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=0.5, Type<=3) [RHS<=1]` | #22587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23773 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #22576, #22898 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22577 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22594 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.3) [RHS<=1]` | #23313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22595 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.5, Na<=1.5, Si<=0.6) [RHS<=1]` | #22703, #23312 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22597 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=1]` | #23329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22598 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=1]` | #22655, #22716, #22721, #23347, #23349 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22599 `Ca <- (Al<=1.5, Ba<=1, K<=0, Mg<=1.5, Na<=0.1, Si<=0.4) [RHS<=1]` | #22696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22603 `Ca <- (Al<=1.2, Ba<=0, K<=0, Mg<=1.4, Na<=1, Si<=0.4) [RHS<=1]` | #22693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23326 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Si<=0.9, Type<=2) [RHS<=1]` | #22607, #22634, #23333 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23222 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=1]` | #22608, #22629, #22639, #23560 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22666 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.5, Si<=0.3) [RHS<=1]` | #22614, #23335 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22616 `Ca <- (Al<=1.3, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22622 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.3, Si<=1.3) [RHS<=1]` | #22673, #22681 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22624 `Ca <- (Al<=1.3, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.4) [RHS<=1]` | #22648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22626 `Ca <- (Al<=0.2, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=1]` | #22636, #23537 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23744 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0) [RHS<=1]` | #22632, #23630 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22641 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #22653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22646 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=0.7, Si<=0.1) [RHS<=1]` | #22695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22652 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=1.2, Na<=0.2, Si<=0.8) [RHS<=1]` | #22675, #22685 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22663 `Ca <- (Al<=0.5, Ba<=0, K<=0.3, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=1]` | #22656, #22670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23226 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #22658 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22669, #22674 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22671 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #22672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22679 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=1]` | #22686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23749 `Ca <- (Al<=0.4, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #22684 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23736 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22687 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22694 `Ca <- (Al<=1.5, Ba<=0, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #22700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23392 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #22709, #23194 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22712 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #23345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22715 `Ca <- (Al<=0.2, Ba<=1, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #23346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22717, #23245 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23755 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #22719 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22725 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.4, Si<=0.4) [RHS<=1]` | #22778, #22966, #23268 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22726 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #22961, #22962, #23148, #23798 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22727 `Ca <- (K<=0, Mg<=1.1, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22730, #22795, #22897, #22903 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22771 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.3, Si<=1.2, Type<=0) [RHS<=1]` | #22728, #22742, #22772, #22899, #22900, #22901, #22902 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22766 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22729, #22785, #22873, #22877, #22882, #22895 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22732 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #23471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22734 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22788 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #22737, #22784 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22738 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22768, #22844, #22876, #22896 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22764 `Ca <- (K<=0.2, Mg<=1, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22739, #22754, #22787, #22881 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22741 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #22792, #22871, #22872 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23834 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #22752, #22819, #22821, #22852, #22856, #22857, #23848 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22858, #22884, #23409, #23828, #23863, #23865 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22763 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #22760, #22842, #22865, #22875, #22883 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22767, #22870, #22874 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22773 `Ca <- (ID<=2, K<=0.1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22831 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #22786, #22811 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22793 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22794, #22861 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23837 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.8, Si<=1.3, Type<=0) [RHS<=1]` | #22796, #22797, #22799, #22800, #22801, #22804, #22805, #22806, #22808, #22838, #23826, #23835, #23840, #23841 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22916 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.5, Type<=0) [RHS<=1]` | #22798, #22803, #23398, #23466, #23526, #23529, #23836 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23473 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22802, #22917, #23475, #23525 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23855 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #22807, #23844, #23845, #23856 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23846 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #22809 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22812 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #23531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22814 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #23532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23550 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22820, #22847, #23535 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22830 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22863, #22864, #23520, #23557 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837, #23538 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22836 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22846 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22841, #23545 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23517 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22843, #23552 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22845 `Ca <- (Al<=0.4, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22866, #22892 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23813 `Ca <- (Al<=0.7, K<=0, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=1]` | #22854 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22893 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #23566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #23867 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22910 `Ca <- (K<=0.1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #23829 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22911 `Ca <- (K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23854, #23868 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22918 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #23474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23783 `Ca <- (Al<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22919, #23561 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22923 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #23298, #23355, #23782 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23168 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #22967, #22979, #23035 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22976, #22997 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23003 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #22978, #23001 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23171 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.3) [RHS<=1]` | #22983, #23025, #23176 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22995 `Ca <- (ID<=4, K<=1.2, Mg<=0, Na<=1.5, Si<=0.8) [RHS<=1]` | #23357 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23020 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23000, #23007 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23028 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #23013, #23616 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23184 `Ca <- (ID<=5, K<=0, Mg<=0.4, Na<=1.4) [RHS<=1]` | #23018, #23438 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23021 `Ca <- (ID<=7, K<=0.4, Mg<=0, Na<=1.5, Si<=0.5) [RHS<=1]` | #23153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23022 `Ca <- (ID<=7, K<=1.2, Mg<=0, Na<=1.5, Si<=0.3) [RHS<=1]` | #23589 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23032 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=0.2, Si<=1.5) [RHS<=1]` | #23422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23121 `Ca <- (Al<=0.1, ID<=15, Na<=0, Si<=0.6) [RHS<=1]` | #23350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23129 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #23582, #23585, #23800 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23135 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #23141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23144 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #23224, #23237, #23556 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23154 `Ca <- (Al<=0.3, ID<=9, K<=0.3, Mg<=1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #23669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23166 `Ca <- (ID<=7, K<=0, Mg<=0, Na<=1.5) [RHS<=1]` | #23440 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23175 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #23177, #23432, #23434 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #23190 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23192 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23252, #23559 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23221 `Ca <- (Al<=0.1, Ba<=0, Mg<=1, Na<=0.1, Si<=0.9) [RHS<=1]` | #23197, #23244, #23551 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23203 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.5, Na<=0, Si<=0.7) [RHS<=1]` | #23377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23208 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.5, Si<=1.5) [RHS<=1]` | #23210, #23632 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23263 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #23400 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23271 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1]` | #23433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23280 `Ca <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.5) [RHS<=1]` | #23283, #23458 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23296 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #23478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23318 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #23320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23319 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #23540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23364 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #23574, #23713 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23365 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #23720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23691 `Ca <- (Ba<=0, ID<=15, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #23371, #23376 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23394 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #23818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23395 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #23820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23397 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #23407, #23823 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23853 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23401, #23410, #23852 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23406 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.8, Si<=1, Type<=0) [RHS<=1]` | #23404, #23405, #23411, #23524, #23527, #23528, #23530, #23542, #23567 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23423 `Ca <- (Al<=0.6, ID<=11, K<=0, Mg<=0.4, Na<=0.5) [RHS<=1]` | #23418, #23425 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23429 `Ca <- (Al<=0.5, ID<=4, K<=1.3, Mg<=0, Na<=0.5) [RHS<=1]` | #23431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23452 `Ca <- (K<=0, Mg<=0.2, Na<=1.5, Type<=0) [RHS<=1]` | #23467 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23492 `Ca <- (Al<=0.5, Ba<=0, ID<=15, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1]` | #23674 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23505 `Ca <- (Al<=0.5, Ba<=1, ID<=15, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #23493, #23506 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23518 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #23519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23593 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=1]` | #23595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23602 `Ca <- (Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #23596, #23606, #23655 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23607 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=1]` | #23611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23608 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #23613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23612 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #23617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23742 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=1) [RHS<=1]` | #23629 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23676 `Ca <- (Al<=0.5, Ba<=0, ID<=15, K<=0.3, Mg<=0.2, Na<=1.5, Si<=0.5) [RHS<=1]` | #23642, #23675 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23645 `Ca <- (Al<=1.5, Ba<=0, ID<=15, K<=0.2, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=1]` | #23663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23653 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8) [RHS<=1]` | #23648, #23654 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23650 `Ca <- (Al<=1.5, Ba<=1, ID<=15, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #23673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23651 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=1]` | #23652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23670 `Ca <- (Al<=0.3, Ba<=0, ID<=9, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #23656, #23657, #23667 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23659 `Ca <- (Al<=0.5, Ba<=0, ID<=10, K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6) [RHS<=1]` | #23661, #23662, #23664, #23665, #23666 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #23695 `Ca <- (Ba<=0, ID<=5, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23875 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23702 `Ca <- (Al<=0.8, ID<=2, K<=0, Si<=0.6) [RHS<=1]` | #23709, #23729 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23747 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #23761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23764 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #23770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23817 `Ca <- (Al<=0, K<=1.3, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=1]` | #23830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23821 `Ca <- (Al<=0, K<=1.3, Mg<=0.4, Si<=0.5, Type<=1) [RHS<=1]` | #23822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23842 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #23843, #23872 | sbilanciata × 2 |
| RHS=Ca, soglia 0 | #23890 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4, Si<=0.7) [RHS<=0]` | #23949, #24344 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #23896 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #23951, #23959, #24222 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #23900 `Ca <- (Al<=0.8, ID<=10, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0]` | #24118, #24119, #24159, #24173, #24174, #24405, #24413, #24459 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #23912 `Ca <- (Al<=0.3, ID<=15, Mg<=0.2, Na<=0, Si<=0.3) [RHS<=0]` | #24003, #24005, #24152 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24105 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #23918, #23935, #23936, #23944, #23948, #23962, #23979, #23980, #23983, #24023, #24024, #24033, #24106, #24107, #24112, #24131, #24163, #24219, #24487, #24494 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #24109 `Ca <- (Al<=0, ID<=15, Mg<=0.7, Na<=0) [RHS<=0]` | #23919, #23920, #23923, #23924, #23931, #23937, #24164, #24166, #24242, #24245, #24253, #24254, #24256, #24292, #24293, #24307 | condizione ridondante × 16 |
| RHS=Ca, soglia 0 | #23925 `Ca <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24006, #24169 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #23929 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23930 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #24028, #24220 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #23934 `Ca <- (Al<=0, ID<=7, Mg<=0.7, Na<=0.2, Si<=0.6) [RHS<=0]` | #24165, #24196 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #23940 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #24180, #24443, #24473 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24464 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #23958, #24361 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24177 `Ca <- (Al<=0.4, ID<=11, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #23969, #23970, #24179, #24198 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #23971 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #23976, #23986, #24041, #24057, #24072, #24082, #24102, #24103, #24277, #24430, #24432 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #23973 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #24027, #24039 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24483 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #24004, #24067, #24075, #24486 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24016 `Ca <- (Al<=0.7, ID<=2, K<=0, Mg<=0.1, Na<=0.7) [RHS<=0]` | #24019, #24029, #24035, #24058, #24080, #24151, #24206, #24218, #24236 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24069 `Ca <- (Al<=0.4, ID<=1, K<=0.5, Na<=0.2, Si<=0.2) [RHS<=0]` | #24070, #24428 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #24083 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #24400 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24115 `Ca <- (Al<=0.1, K<=1.3, Mg<=0, Na<=0, Type<=0) [RHS<=0]` | #24247, #24249, #24261, #24265, #24266, #24297, #24363 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24207 `Ca <- (Al<=0.7, ID<=2, K<=0, Mg<=0.1, Si<=0.3) [RHS<=0]` | #24123, #24143, #24227 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24212 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #24134, #24135, #24142, #24226, #24268, #24329, #24343 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24412 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24139 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24221 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #24140, #24323 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24141 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Na<=1.5, Si<=0.7) [RHS<=0]` | #24147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24150 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #24345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24155 `Ca <- (Al<=0.4, ID<=15, K<=0.4, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #24304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24157 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #24158, #24175, #24176 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #24161 `Ca <- (Al<=0.1, ID<=15, K<=0, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #24162, #24183, #24335, #24350, #24359, #24372 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24214 `Ca <- (Al<=0.2, ID<=4, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #24347, #24352, #24357 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24217 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.7) [RHS<=0]` | #24321 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24228 `Ca <- (Al<=0.2, ID<=2, K<=0.5, Mg<=0.1, Si<=0.2) [RHS<=0]` | #24322 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24452 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #24235 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24353 `Ca <- (Ba<=0, ID<=10, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #24313, #24392 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24319 `Ca <- (Ba<=0, ID<=15, K<=0.2, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #24332, #24338, #24339, #24351, #24391, #24393 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24377 `Ca <- (Al<=0.3, Ba<=0, ID<=14, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24379 `Ca <- (Al<=0.3, Ba<=0, ID<=15, K<=0.4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24404 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #24500 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24415 `Ca <- (ID<=3, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24431, #24434 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #24489 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #24492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24504 `Ba <- (Ca<=15) [RHS<=3]` | #24502, #24503, #24506, #24507, #24508, #24510 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24511 `Ba <- (Al<=1.2, ID<=15, Na<=0.6) [RHS<=2]` | #24841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24564 `Ba <- (Al<=0.2, Mg<=1.5, Si<=0.1) [RHS<=2]` | #24513, #24546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24514, #24815 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24730 `Ba <- (Al<=0.1, Mg<=1.5, Na<=0.5) [RHS<=2]` | #24515, #24541 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24732 `Ba <- (Al<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #24516, #24565, #24680, #24909 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24548, #24598, #24642, #24856 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24518 `Ba <- (Al<=0.7, Na<=0, Si<=1.5) [RHS<=2]` | #24624, #24722, #24866, #24938, #24941 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24523, #24524, #24525, #24529, #24530, #24531, #24533, #24534, #24678, #24690, #24691, #24740, #24789, #24819, #24843, #24848, #24868, #24870, #24885, #24886, #24887, #24893, #24897, #24898, #24899, #24910, #24934 | condizione ridondante × 19; sbilanciata × 8 |
| RHS=Ba, soglia 2 | #24808 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=2]` | #24532, #24601, #24603, #24606, #24787, #24817, #24820 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24890, #24891, #24900, #24954 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24689 `Ba <- (Al<=0.4, K<=1.3, Mg<=1.3, Na<=0.6) [RHS<=2]` | #24538, #24615 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24932 `Ba <- (Al<=0.1, Ca<=4, Type<=0) [RHS<=2]` | #24540, #24637 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24547 `Ba <- (Al<=0, Si<=1.5, Type<=1) [RHS<=2]` | #24542, #24543, #24636, #24739, #24857, #24888, #24930, #24933 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24641, #24719, #24902, #24905, #24918 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24907 `Ba <- (Al<=1.2, Ca<=3, Mg<=1.5, Na<=0.5) [RHS<=2]` | #24549, #24692, #24696, #24906 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24550 `Ba <- (Ca<=3, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #24679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24551, #24556, #24681, #24718, #24781 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24552, #24588, #24629, #24631, #24675, #24677, #24714, #24716, #24766, #24776, #24829, #24830, #24834, #24836, #24864, #24873, #24875, #24878, #24880, #24881 | condizione ridondante × 20 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24561, #24574, #24587, #24595, #24605, #24669, #24688, #24693, #24694, #24717, #24775, #24780, #24825, #24865, #24913 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24947 `Ba <- (Ca<=3, K<=0.4, Si<=0.5) [RHS<=2]` | #24557, #24558, #24849 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24867 `Ba <- (Mg<=1.5, Si<=0) [RHS<=2]` | #24559, #24658, #24723, #24917 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24560, #24914 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24648, #24752 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24724 `Ba <- (Ca<=0, Si<=1.3) [RHS<=2]` | #24563, #24942, #24946 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566, #24582 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24745 `Ba <- (Al<=0.2, K<=0.6, Na<=1.5, Si<=0.9) [RHS<=2]` | #24567, #24579, #24612, #24662, #24701, #24792 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24708 `Ba <- (Al<=0.6, K<=0.7, Si<=0.6, Type<=4) [RHS<=2]` | #24568, #24578, #24590, #24664 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24831 `Ba <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #24569, #24647, #24703, #24769, #24828, #24876, #24879, #24882, #24959 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24801 `Ba <- (K<=0.4, Si<=1.3, Type<=1) [RHS<=2]` | #24570, #24639, #24710 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24755 `Ba <- (Al<=0.4, K<=1.3, Na<=0.7, Si<=0.5) [RHS<=2]` | #24571, #24621, #24670 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24860 `Ba <- (Al<=0.5, Ca<=2, Si<=1.5, Type<=3) [RHS<=2]` | #24572, #24581, #24584, #24585, #24791, #24794 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24837 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.5) [RHS<=2]` | #24573, #24627, #24635, #24706, #24712, #24731, #24790, #24908, #24911, #24958 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24768 `Ba <- (K<=0.7, Na<=1.5, Si<=0.6, Type<=4) [RHS<=2]` | #24575, #24576, #24607, #24646, #24702, #24778, #24826, #24874 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24577, #24715, #24735, #24770, #24772, #24915 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24589, #24793, #24795, #24796 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24586, #24695, #24779, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24757 `Ba <- (Al<=0.5, K<=0.7, Na<=1.2, Si<=0.1) [RHS<=2]` | #24591, #24596, #24597, #24600, #24665, #24668, #24709, #24759, #24854 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24855 `Ba <- (Al<=0.6, Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24592, #24700 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24593 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #24666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24667, #24676 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24798 `Ba <- (K<=1.3, Si<=0.2, Type<=1) [RHS<=2]` | #24599, #24638, #24673, #24760 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24683 `Ba <- (Al<=0.6, Ca<=2, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24608, #24614, #24645, #24661 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24609, #24771, #24777, #24919, #24949 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24610, #24644, #24725, #24782, #24803, #24920 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24786 `Ba <- (Ca<=4, Mg<=1.5, Na<=0.1) [RHS<=2]` | #24611, #24728, #24774 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24912 `Ba <- (Al<=1.3, Ca<=3, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24613, #24697, #24833 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24861 `Ba <- (Al<=0.2, Ca<=1, Si<=1.5, Type<=4) [RHS<=2]` | #24616, #24847, #24929, #24935 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24649, #24671, #24742 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24620 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #24650, #24672, #24761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24751 `Ba <- (Al<=0.2, K<=1.3, Na<=0.7, Si<=0.7) [RHS<=2]` | #24622, #24753, #24754 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24626 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #24872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24654 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #24628, #24652, #24657, #24783, #24827, #24948 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24711 `Ba <- (Al<=0.8, K<=0.7, Si<=1.3, Type<=1) [RHS<=2]` | #24630, #24698, #24765 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24643 `Ba <- (Al<=0, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24937 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24651, #24863 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24656 `Ba <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=2]` | #24773, #24800, #24832, #24922, #24945 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24659 `Ba <- (Ca<=2, K<=1.3, Na<=0) [RHS<=2]` | #24845, #24895 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24660 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #24901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24846 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.5) [RHS<=2]` | #24674, #24705, #24741, #24746, #24748 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24682 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #24904, #24928 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24859 `Ba <- (Al<=0.4, Ca<=3, Si<=0.1, Type<=4) [RHS<=2]` | #24707, #24762 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24812 `Ba <- (Al<=0.8, ID<=15, Si<=1.5) [RHS<=2]` | #24713, #24811, #24923, #24943 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24734 `Ba <- (Al<=0.2, Mg<=1.3, Na<=0.5) [RHS<=2]` | #24729, #24884, #24926 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24738, #24749, #24750, #24844 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24763 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #24842, #24892 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24767 `Ba <- (K<=0.7, Na<=1.4, Si<=1.5, Type<=4) [RHS<=2]` | #24784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24840 `Ba <- (ID<=15, K<=0.1, Na<=1.4) [RHS<=2]` | #24785, #24818, #24852, #24924 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24824 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24799 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #24921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24821 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24853, #24862 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25150, #25497, #25612, #25712 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25740 `Ba <- (ID<=1, K<=1.3, Na<=0.6) [RHS<=1]` | #24964, #25713, #25802 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25600 `Ba <- (K<=1.2, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #24966, #25076, #25077, #25082, #25084, #25226, #25816 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25788 `Ba <- (Ca<=1, Na<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #24967 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048, #25269 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119, #25627, #25702 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25099, #25234, #25254, #25471, #25476, #25569, #25877 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25108 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #24971, #25007, #25060, #25100, #25239, #25473, #25483, #25565, #25566, #25690, #25878, #25881 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25264 `Ba <- (Ca<=2, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1]` | #24972, #24996, #25069, #25118, #25245, #25423, #25487, #25538, #25617, #25694, #25699 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #24994 `Ba <- (Ca<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=1]` | #24973, #25135, #25141 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25488 `Ba <- (Al<=0.8, ID<=6, Na<=0.4, Si<=1.4) [RHS<=1]` | #24974, #25115, #25248 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25113 `Ba <- (Al<=0.8, ID<=7, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24975, #25489, #25555, #25806 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24978 `Ba <- (Al<=0.7, ID<=15, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #24976, #25294, #25716 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25475 `Ba <- (Al<=0.7, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #24977, #25062, #25147, #25158, #25260 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24979, #24980, #25157, #25715 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #24986, #25314, #25836, #25913, #25914 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24982 `Ba <- (Al<=0.7, Na<=0.1, Si<=0.4) [RHS<=1]` | #25015 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24983 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #25377, #25605, #25735, #25915 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25916 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24988 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #25572 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25117 `Ba <- (Al<=0.5, ID<=11, Mg<=1.5, Na<=0.2) [RHS<=1]` | #24990, #25249, #25291, #25490, #25493, #25776 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25111 `Ba <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24991, #25292, #25479, #25887 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25696 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24993 `Ba <- (Ca<=1, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25741 `Ba <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #24995 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24997, #25023, #25085, #25125, #25126, #25127, #25516, #25517, #25603, #25636, #25720, #25725, #25726, #25728 | condizione ridondante × 14 |
| RHS=Ba, soglia 1 | #25184 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #24998, #25001, #25002, #25120, #25767, #25768, #25769, #25773, #25822, #25844, #25856 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25595 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #24999, #25000, #25057, #25196, #25199, #25200, #25201, #25205, #25208, #25213, #25215, #25216, #25219, #25221, #25222, #25223, #25224, #25333, #25334, #25339, #25348, #25359, #25360, #25361, #25396, #25398, #25399, #25400, #25401, #25402, #25404, #25405, #25406, #25410, #25415, #25416, #25430, #25439, #25562, #25564, #25655, #25667, #25674, #25732, #25770, #25779, #25794, #25848, #25893, #25895 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #25797 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #25003, #25071, #25421, #25865 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25513 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #25004, #25149, #25369, #25884 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25005, #25368, #25864, #25882 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25542 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #25006, #25008, #25009, #25134, #25136, #25422, #25530, #25688, #25693, #25697, #25698 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #25695 `Ba <- (Al<=1.3, ID<=15, K<=1.2, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25420, #25687, #25691 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25593 `Ba <- (Al<=0.1, Ca<=0, Na<=1.3) [RHS<=1]` | #25013, #25014, #25270, #25271, #25440, #25561, #25633, #25634, #25723, #25758, #25759, #25764, #25823, #25846 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25174, #25307 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25019, #25020, #25083, #25817, #25820, #25832, #25926 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25602 `Ba <- (K<=1.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25724 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25185 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #25022, #25024, #25096, #25733, #25774, #25824, #25825, #25827 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25026, #25428, #25805 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25050 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #25028, #25161, #25527, #25795, #25897 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25792 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #25030, #25193, #25315, #25357, #25358, #25365, #25419, #25444, #25675 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25035, #25320, #25448 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25786, #25902 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #25033, #25036, #25123, #25317, #25318, #25332, #25343, #25346, #25347, #25355, #25356, #25362, #25384, #25386, #25389, #25393, #25429, #25431, #25436, #25437, #25441, #25449, #25451, #25522, #25526, #25638, #25641, #25643, #25645, #25646, #25647, #25654, #25783 | condizione ridondante × 33 |
| RHS=Ba, soglia 1 | #25034 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #25178 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038, #25121, #25847 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25039, #25041, #25466, #25604, #25609 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25040, #25227, #25461, #25833 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25321 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=1.5) [RHS<=1]` | #25042, #25043, #25635, #25814 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25124 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #25044, #25088, #25089, #25433, #25462, #25525, #25581, #25661, #25939, #25940 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25546 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #25047, #25454, #25621, #25729 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25582 `Ba <- (Al<=0.9, K<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25054, #25078, #25081, #25086, #25091, #25092, #25160, #25162, #25354, #25524, #25583, #25587, #25589, #25793 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ba, soglia 1 | #25052 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #25051, #25335, #25432, #25523, #25571, #25574, #25898, #25901 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25055 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #25165, #25177, #25575 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25056, #25324, #25465, #25753, #25918 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25470 `Ba <- (Al<=0.7, ID<=9, Na<=0.4, Si<=1) [RHS<=1]` | #25059, #25102, #25103, #25233, #25258, #25492, #25567, #25689, #25775, #25807, #25879, #25880 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25501 `Ba <- (Al<=0.7, Ca<=1, ID<=13, Si<=0.4) [RHS<=1]` | #25061, #25063, #25155, #25246, #25256, #25268, #25478 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25871 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.5) [RHS<=1]` | #25064 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25873 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.5) [RHS<=1]` | #25065, #25067, #25128, #25872, #25876 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25066, #25154, #25868, #25875 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25262 `Ba <- (Ca<=2, ID<=11, Na<=0.2, Si<=1.5) [RHS<=1]` | #25068, #25244, #25544, #25700 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25070, #25133, #25152, #25261, #25505, #25531, #25686, #25869, #25870 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25935 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25072, #25280, #25287, #25304, #25306, #25930, #25937 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073, #25188, #25190, #25584 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25229, #25230, #25928 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25087, #25093, #25166, #25176, #25181, #25183, #25810 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25548 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #25090, #25172, #25326, #25464, #25585 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25094 `Ba <- (K<=1.3, Na<=0, Type<=0) [RHS<=1]` | #25611, #25743 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25253, #25467, #25500, #25705, #25837, #25849 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25101 `Ba <- (Al<=0.8, ID<=4, Mg<=1, Na<=0.5) [RHS<=1]` | #25257, #25469, #25494 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25484 `Ba <- (Al<=0.2, ID<=15, Na<=0.3, Si<=1.4) [RHS<=1]` | #25106, #25240, #25613 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25107 `Ba <- (Al<=0.4, ID<=11, Mg<=1.5, Na<=0.4) [RHS<=1]` | #25481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25109, #25110, #25482, #25615, #25854, #25857 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25112, #25151, #25498, #25610, #25886, #25924 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25491 `Ba <- (Al<=0.8, ID<=7, Na<=0.4, Si<=1.3) [RHS<=1]` | #25116, #25250, #25888 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25159 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25685 `Ba <- (Ca<=2, ID<=10, K<=1.3, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25130, #25131, #25132, #25138, #25139, #25140, #25426, #25427 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25425 `Ba <- (ID<=9, K<=1.2, Mg<=0, Na<=1.5, Si<=1.5) [RHS<=1]` | #25137 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25274 `Ba <- (K<=0.4, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25142, #25143, #25144, #25279, #25282, #25284, #25290, #25302, #25309, #25931, #25932, #25933, #25941, #25943 | condizione ridondante × 14 |
| RHS=Ba, soglia 1 | #25145 `Ba <- (Ca<=3, ID<=15, K<=0.1, Type<=0) [RHS<=1]` | #25800 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25146 `Ba <- (Al<=0.4, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #25801 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25297 `Ba <- (Ca<=0, ID<=5, Si<=1.5) [RHS<=1]` | #25153, #25237, #25238, #25265, #25266, #25267, #25507, #25508, #25509, #25798, #25841, #25866 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25706 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #25156, #25514 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25192 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #25167, #25168, #25169, #25180, #25418, #25903, #25904 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835, #25909 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25175 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #25308 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25826 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25417, #25586 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25191, #25225, #25300 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25194 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.5) [RHS<=1]` | #25762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25197 `Ba <- (Al<=0.4, Ca<=0, Na<=0.8, Si<=1.4) [RHS<=1]` | #25210, #25319, #25351, #25353, #25383, #25391, #25392, #25434, #25637, #25644, #25648, #25653, #25813 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25198 `Ba <- (Al<=0.5, Ca<=0, Na<=0.7, Si<=1.3) [RHS<=1]` | #25209, #25212, #25214, #25220, #25338, #25349, #25350, #25352, #25380, #25388, #25394, #25395, #25403, #25412, #25413, #25414, #25518, #25640, #25649, #25651, #25656, #25658, #25659, #25789 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #25203 `Ba <- (Al<=0.4, Ca<=0, Na<=1.1, Si<=0.8) [RHS<=1]` | #25218, #25340, #25341, #25342, #25345, #25363, #25364, #25381, #25382, #25385, #25387, #25390, #25397, #25408, #25411, #25519, #25639, #25650, #25663, #25666, #25669, #25790 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25206 `Ba <- (Al<=0.2, Ca<=0, Na<=1.3, Si<=0.9) [RHS<=1]` | #25211, #25336, #25337, #25407, #25662 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25231 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25313 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25232, #25818 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25259 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.5) [RHS<=1]` | #25235, #25252, #25371, #25373, #25504, #25545, #25570, #25629, #25885 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25236, #25502 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25241 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=1.5) [RHS<=1]` | #25679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25863 `Ba <- (Al<=0.1, Ca<=1, ID<=15, K<=0.2) [RHS<=1]` | #25242, #25680, #25858 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25243, #25247, #25370, #25372, #25485 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25515 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #25251 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25255, #25474, #25480, #25486, #25532, #25568, #25707, #25838, #25851, #25853 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25828 `Ba <- (Al<=0.8, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25272, #25281, #25311 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25599, #25942 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25278 `Ba <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25303, #25934 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25286 `Ba <- (K<=1.2, Mg<=0.3, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #25285, #25305, #25927, #25929, #25936 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25477 `Ba <- (Al<=0.7, ID<=15, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25295 `Ba <- (Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #25558, #25704 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25889 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #25301 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25549 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #25328, #25463, #25553, #25588, #25761, #25834 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25330, #25910 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25450 `Ba <- (Al<=0.2, Ca<=0, Mg<=1.5, Si<=1.5) [RHS<=1]` | #25344, #25409, #25435, #25664, #25672 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25528 `Ba <- (Al<=0.6, ID<=15, K<=0, Type<=0) [RHS<=1]` | #25366 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #25424, #25808, #25809 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25594 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #25438, #25521, #25563, #25597, #25657, #25670, #25731, #25766, #25772, #25780, #25892, #25894 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #25445 `Ba <- (Al<=0, Ca<=2, Mg<=1.5, Si<=0.5) [RHS<=1]` | #25906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25446, #25631, #25763, #25781, #25821, #25845 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25455, #25541, #25557, #25717, #25749, #25796, #25861 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25460 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #25456, #25457, #25540, #25619, #25620, #25681, #25860, #25862 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25458, #25510, #25874 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25459 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #25799, #25867 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472, #25839, #25850 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25495, #25496, #25537, #25539, #25556 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25709 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #25503, #25852 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25791 `Ba <- (Ca<=0, Na<=1.2, Si<=0.8, Type<=3) [RHS<=1]` | #25520, #25642, #25652, #25665, #25668, #25673 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #25554 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25573 `Ba <- (Al<=1.3, K<=0, Na<=1.5, Si<=0.1) [RHS<=1]` | #25752, #25938 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25614 `Ba <- (Al<=1.3, ID<=11, K<=0.7, Na<=0.4) [RHS<=1]` | #25692 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25616 `Ba <- (Al<=1.2, ID<=11, K<=0.6, Na<=0.5) [RHS<=1]` | #25618, #25678 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25623 `Ba <- (Ca<=0, Mg<=1.5, Na<=0.6) [RHS<=1]` | #25660, #25671, #25765, #25771, #25778, #25785 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25625 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1]` | #25730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25701 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25734 `Ba <- (K<=1.3, Mg<=1.5, Na<=1.2, Si<=0) [RHS<=1]` | #25737, #25911 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25739 `Ba <- (Ca<=1, ID<=15, Na<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #25883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25922 `Ba <- (Ca<=2, ID<=3, Na<=0.5) [RHS<=1]` | #25923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25945 `Ba <- (Al<=0, ID<=15, Na<=0.5) [RHS<=0]` | #25990, #26035, #26039, #26111, #26187, #26189, #26261 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25949 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #25950, #25951, #25967, #26055, #26058, #26061, #26121, #26159, #26178, #26254 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26250 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #25952, #26028, #26034, #26054, #26057, #26060, #26102, #26105, #26158 | condizione ridondante × 9 |
| RHS=Ba, soglia 0 | #26243 `Ba <- (Al<=0.2, ID<=15, Na<=0.3, Si<=0.1) [RHS<=0]` | #25953, #26030, #26032, #26040, #26100, #26106, #26231, #26242 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #26271 `Ba <- (Al<=0.1, ID<=14, K<=0, Type<=0) [RHS<=0]` | #25965, #26046, #26049, #26050, #26080, #26176, #26267 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #26071 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #25966, #26010, #26115, #26117, #26118, #26130 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25969 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #26146, #26147 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25971 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #26149, #26181 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25977 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #25987, #26031, #26033, #26047, #26062, #26073, #26079, #26086, #26089, #26094, #26179, #26202, #26204 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25979 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #25997, #26002, #26019, #26042, #26048, #26081, #26128, #26145 | condizione ridondante × 8 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25991 `Ba <- (Al<=0, ID<=15, K<=0.3, Na<=1) [RHS<=0]` | #26004, #26022, #26037, #26064, #26166 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25992 `Ba <- (Al<=0.1, ID<=8, K<=0, Na<=1.3) [RHS<=0]` | #25993, #26025, #26182, #26219 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26041, #26233 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26018 `Ba <- (Al<=0.1, ID<=15, K<=1.3, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26107, #26167 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26026 `Ba <- (Al<=0.2, ID<=8, K<=1.3, Na<=0.8, Si<=0.1) [RHS<=0]` | #26059, #26099, #26157 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #26027, #26029, #26103, #26232 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #26252 `Ba <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0]` | #26068, #26101, #26160, #26262 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #26191 `Ba <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1) [RHS<=0]` | #26075, #26125, #26198 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #26206 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #26076, #26197 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26078 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #26085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26091 `Ba <- (Al<=0.3, Ca<=1, Na<=0.3, Si<=0) [RHS<=0]` | #26211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26265 `Ba <- (Al<=0, Ca<=1, ID<=7, Si<=1.1) [RHS<=0]` | #26108, #26109, #26110, #26162, #26164, #26266 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26183 `Ba <- (Al<=0.3, ID<=2, K<=1.3, Si<=0.1) [RHS<=0]` | #26249, #26264 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26193 `Ba <- (Al<=0, ID<=1) [RHS<=0]` | #26220, #26222, #26223, #26226, #26227 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #26218 `Ba <- (Al<=0, ID<=15, K<=0.3, Mg<=1.5) [RHS<=0]` | #26221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #26275 `Fe <- (Ca<=15) [RHS<=1]` | #26273, #26274, #26276, #26277, #26278, #26279, #26281 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26339, #26469, #26470, #26577 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26284, #26341, #26423 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285, #26342, #26424 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522, #26604 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26287 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #26609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26288 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #26289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26290 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #26378, #26541 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26291 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #26330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #26292, #26327, #26332 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26588 `Fe <- (Ca<=4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26293, #26400 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26294 `Fe <- (Al<=0.7, Na<=0.4, Si<=0.4) [RHS<=0]` | #26439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26331 `Fe <- (Al<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26295, #26314, #26326, #26449 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26296 `Fe <- (Al<=1.4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26397, #26587 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26298 `Fe <- (Mg<=0.1, Na<=1.5) [RHS<=0]` | #26537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26379, #26441 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26333 `Fe <- (Al<=0.7, Mg<=1.4, Si<=0.1) [RHS<=0]` | #26300, #26415, #26562, #26593 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26563 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #26301, #26316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26446 `Fe <- (Al<=0.2, Mg<=1.4, Na<=1.5) [RHS<=0]` | #26302, #26303, #26308, #26309, #26310, #26329, #26371, #26406, #26414, #26419, #26425, #26447, #26558, #26561, #26615 | condizione ridondante × 10; sbilanciata × 5 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26304, #26305, #26338, #26460, #26461, #26513, #26515 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26311, #26456, #26459, #26462, #26551, #26552, #26553, #26580, #26581 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26364 `Fe <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0]` | #26312, #26345, #26361, #26362, #26452 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26325 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #26313, #26352 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26317 `Fe <- (Al<=0.5, Si<=0.1, Type<=2) [RHS<=0]` | #26328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26586 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #26318, #26319, #26323, #26344, #26354, #26357, #26358, #26374, #26384, #26407, #26535, #26540, #26595 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26385, #26503 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26321 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #26504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26465, #26584 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26466 `Fe <- (Al<=0.2, Ca<=1, Na<=1.2) [RHS<=0]` | #26335, #26417, #26418, #26523, #26528 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26444 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #26336, #26387, #26473, #26483, #26567 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26337 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26340 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #26346, #26367, #26471, #26556 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26560 `Fe <- (Mg<=1.5, Na<=0.8, Si<=0.4) [RHS<=0]` | #26343, #26373, #26386, #26404, #26436, #26539, #26565, #26590 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #26502 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #26347, #26348, #26350, #26368, #26370, #26428, #26451, #26518, #26546, #26547, #26555, #26557, #26582, #26614 | condizione ridondante × 14 |
| RHS=Fe, soglia 0 | #26402 `Fe <- (Ca<=0, K<=0, Na<=1.5) [RHS<=0]` | #26349, #26366, #26375, #26534, #26594 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26427 `Fe <- (Al<=0.5, ID<=15, Na<=1.5, Si<=0.4) [RHS<=0]` | #26351, #26578 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26377 `Fe <- (Al<=0.5, Na<=1.5, Si<=0.4, Type<=2) [RHS<=0]` | #26353, #26356, #26420, #26531, #26589, #26592 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #26359 `Fe <- (Al<=0.7, Ca<=1, Na<=0, Si<=1.5) [RHS<=0]` | #26360, #26405 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26434 `Fe <- (Al<=0.3, Ca<=0, ID<=9, Si<=1.5) [RHS<=0]` | #26363 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26365 `Fe <- (Ca<=2, ID<=13, Na<=0.5, Si<=0.4) [RHS<=0]` | #26549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26372 `Fe <- (Ca<=2, ID<=13, Si<=0.1) [RHS<=0]` | #26490, #26499 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26572 `Fe <- (K<=0.3, Mg<=1.4, Si<=0.4) [RHS<=0]` | #26376, #26474, #26505, #26506, #26507, #26568 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26392 `Fe <- (Al<=0.2, ID<=13, Mg<=1.5) [RHS<=0]` | #26381, #26421, #26422, #26573 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26416 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.5) [RHS<=0]` | #26388, #26390, #26525, #26532 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26389, #26571 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26391 `Fe <- (ID<=7, Mg<=1.5, Type<=0) [RHS<=0]` | #26496, #26613 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26393 `Fe <- (Al<=0.4, ID<=6, Mg<=1.5) [RHS<=0]` | #26435, #26487 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26395 `Fe <- (Al<=0.3, ID<=9, Mg<=1.5) [RHS<=0]` | #26430, #26485, #26492, #26583 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26396 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #26426, #26536 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26464 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #26524 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26467 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #26412, #26495 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26413 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #26520 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26429 `Fe <- (Al<=0.4, ID<=9, Na<=1.5, Si<=0.5) [RHS<=0]` | #26431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26544 `Fe <- (Ca<=1, ID<=5, Type<=0) [RHS<=0]` | #26432, #26542, #26603 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26543 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #26433, #26511, #26545, #26605 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26497 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #26437 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26616 `Fe <- (Al<=0, Type<=2) [RHS<=0]` | #26445, #26509 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26450 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #26448, #26559, #26597 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26453, #26521 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26548, #26575 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26458 `Fe <- (ID<=7, K<=0.2, Si<=1.5) [RHS<=0]` | #26579 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26476 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #26477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26481 `Fe <- (K<=0, Mg<=1.2, Na<=1.5) [RHS<=0]` | #26566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26486 `Fe <- (Al<=0.2, ID<=15, Si<=0.5) [RHS<=0]` | #26576 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26500 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #26498, #26516 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26501 `Fe <- (ID<=9, Mg<=0.2, Si<=1.2) [RHS<=0]` | #26517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26510 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #26574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26533, #26569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26564, #26591 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26610 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #26554 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26600 `Fe <- (K<=0.1, Si<=0) [RHS<=0]` | #26570 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #26621 `Type <- (Ca<=15) [RHS<=6]` | #26619, #26620, #26622, #26623, #26624, #26625, #26626 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #26627 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26635, #26644 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #26637 `Type <- (Ba<=0, Na<=0.1, Si<=0.2) [RHS<=5]` | #26628, #26630, #26639, #26640, #26642, #26643 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Type, soglia 5 | #26629 `Type <- (Al<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #26636 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #26631, #26646 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26649, #26652, #26658, #26665 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26675 `Type <- (ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #26768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26680 `Type <- (ID<=14, Si<=0.9) [RHS<=2]` | #26750 | condizione ridondante × 1 |
| RHS=Type, soglia 2 | #26707 `Type <- (Ca<=0, ID<=15, Si<=0.9) [RHS<=2]` | #26767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26764 `Type <- (ID<=14, Mg<=1.3) [RHS<=2]` | #26726, #26765 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26749 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26775 `Type <- (Al<=1, ID<=3, Na<=1.4) [RHS<=1]` | #26774, #26780, #27018 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26776 `Type <- (Al<=1.5, ID<=7, Na<=0.5) [RHS<=1]` | #26924, #27085 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26966 `Type <- (ID<=8, K<=1.3, Na<=0.3) [RHS<=1]` | #26777, #26982, #27073, #27089 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26778 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #26972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27048 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #26779, #26913, #26922, #26923, #26964, #26980 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #27060, #27082, #27084 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26785 `Type <- (Al<=0.1, ID<=6, Na<=1.5) [RHS<=1]` | #27083 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26787 `Type <- (Al<=0.2, ID<=6, Na<=0.7) [RHS<=1]` | #26861 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26788 `Type <- (Al<=1.5, ID<=13, Na<=0) [RHS<=1]` | #26984, #27059, #27077 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26844 `Type <- (Ba<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26789, #26790, #26855, #26858 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #27020 `Type <- (Al<=0.5, Ca<=2, ID<=15, Mg<=1.5, Si<=0.4) [RHS<=1]` | #26791, #26792 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27027 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Si<=0.6) [RHS<=1]` | #26793 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26919 `Type <- (ID<=15, K<=0.4, Mg<=0.5) [RHS<=1]` | #26795 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27030 `Type <- (Al<=0.5, ID<=14, Mg<=1.4, Si<=1.5) [RHS<=1]` | #26796, #26932, #27021 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26798 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #26883, #27071, #27088 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26851 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #26799, #26814, #26875, #26937, #26938, #26951, #26974, #26977, #26994, #27001, #27010, #27013, #27014, #27024, #27076 | condizione ridondante × 15 |
| RHS=Type, soglia 1 | #27074 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #26800, #27000 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26973 `Type <- (ID<=13, K<=1.5, Na<=0) [RHS<=1]` | #26801, #27097 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26802 `Type <- (Al<=0.7, Ba<=0, ID<=15, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26912 `Type <- (ID<=1, Mg<=1) [RHS<=1]` | #26804, #26850, #26885, #27050 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26965 `Type <- (ID<=7, K<=1, Na<=0.5) [RHS<=1]` | #26806, #26820, #26830, #26853, #26981, #27007, #27072, #27099 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26807 `Type <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26823, #26834, #26854, #26934 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26808 `Type <- (Ca<=1, ID<=13, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26809 `Type <- (Ca<=2, ID<=15, Mg<=1.1, Na<=0.5) [RHS<=1]` | #26811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26810 `Type <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=1]` | #26856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26940 `Type <- (Ca<=2, ID<=9, Mg<=1.4) [RHS<=1]` | #26812 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26857, #26936 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #26822 `Type <- (ID<=13, Mg<=1.5, Na<=0.2, Si<=1.4) [RHS<=1]` | #26817, #26931 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27093 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #26818, #26997, #27079 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26819 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26825, #26833 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26877 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Si<=1.5) [RHS<=1]` | #26826, #26827, #26828, #26876, #26882, #27045 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26829 `Type <- (ID<=15, K<=0, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26831 `Type <- (ID<=15, K<=0.1, Mg<=1.5, Na<=0.2) [RHS<=1]` | #27004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26832, #26837, #26881, #26929, #26933, #26935, #26942, #26949, #26954, #27012, #27015, #27026 | condizione ridondante × 12 |
| RHS=Type, soglia 1 | #27098 `Type <- (ID<=3, Na<=0.8, Si<=1.4) [RHS<=1]` | #26838, #26898, #26899, #26943, #26957, #26971, #27006, #27033, #27075 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26975, #27003, #27005, #27040 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26879, #27031 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26968 `Type <- (ID<=3, K<=1, Na<=0.8) [RHS<=1]` | #26845, #26921, #26939, #26963, #26983 | sbilanciata × 5 |
| RHS=Type, soglia 1 | #26930 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #26847 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26959 `Type <- (Al<=1.2, Ca<=0, ID<=13) [RHS<=1]` | #26848, #27056, #27078 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26859 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26865 `Type <- (Al<=0.2, ID<=13, K<=0, Na<=0.7) [RHS<=1]` | #27037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26866 `Type <- (Al<=0.1, ID<=13, K<=0, Na<=1.5) [RHS<=1]` | #27054 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26926 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.7) [RHS<=1]` | #26871, #26928, #26987 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26992 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.5, Si<=1.5) [RHS<=1]` | #26872, #26993 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26915 `Type <- (Fe<=0, ID<=15, K<=0.1, Mg<=1.3) [RHS<=1]` | #26874, #26914 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26948 `Type <- (ID<=14, Mg<=1.3, Si<=1.4) [RHS<=1]` | #26880, #26945, #26947 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26884 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #27049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27055 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #26886 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26887 `Type <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=1]` | #27046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27058 `Type <- (Al<=0.1, Ca<=2, ID<=15, Na<=0.3) [RHS<=1]` | #26888 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26889 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #26892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26893 `Type <- (Al<=0.4, ID<=10, K<=0.1, Na<=1.4, Si<=0.4) [RHS<=1]` | #26894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27042 `Type <- (Al<=0.1, ID<=13, K<=0.1, Si<=0.6) [RHS<=1]` | #26895 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27039 `Type <- (Al<=0.4, ID<=13, K<=0, Si<=0.4) [RHS<=1]` | #26896 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27034 `Type <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=1]` | #26897 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27092 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #26900, #26944, #27081, #27102 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26901 `Type <- (Al<=1, ID<=7, Si<=0.1) [RHS<=1]` | #26902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26905 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #27087 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26908 `Type <- (Ba<=1, Fe<=0, ID<=14, Mg<=1.3) [RHS<=1]` | #26907, #26917 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26911 `Type <- (ID<=13, Mg<=0.6) [RHS<=1]` | #26920, #27016 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26918, #27067, #27069, #27070 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26950 `Type <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.4, Na<=1.5) [RHS<=1]` | #27011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27043 `Type <- (Al<=0.5, ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26958 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26961 `Type <- (Al<=0.8, Ca<=1, ID<=3) [RHS<=1]` | #26995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #27063, #27064, #27104 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26988, #26991 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26989 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26996 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #27080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27095 `Type <- (ID<=15, Na<=0, Si<=0.3) [RHS<=1]` | #26999 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27023 `Type <- (Ca<=1, Fe<=0, ID<=15, Mg<=1.1) [RHS<=1]` | #27025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #27103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27029 `Type <- (Al<=0.5, ID<=8, Mg<=1.5, Si<=0.4) [RHS<=1]` | #27108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27061 `Type <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.5) [RHS<=1]` | #27105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27106 `Type <- (Al<=0.4, Ca<=2, ID<=13, Si<=0.4) [RHS<=1]` | #27109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27278, #27325 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27119 `Type <- (Al<=1.5, ID<=2, Na<=0.2) [RHS<=0]` | #27281, #27415 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27434 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #27120, #27123, #27242 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27187 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #27121, #27287, #27307, #27309, #27389 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27268 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27127 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27131 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27156, #27273 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27133 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #27256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27439 `Type <- (Ca<=1, ID<=5, Na<=0.1) [RHS<=0]` | #27134 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27141 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #27147, #27158, #27391 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27142 `Type <- (ID<=4, Mg<=0.3, Na<=0.2, Si<=0.8) [RHS<=0]` | #27160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27148 `Type <- (ID<=3, Mg<=0, Na<=0.7, Si<=1) [RHS<=0]` | #27159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27150 `Type <- (ID<=7, K<=0, Mg<=0, Na<=1.5) [RHS<=0]` | #27155, #27219 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27151 `Type <- (ID<=9, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #27221 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27313 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #27152, #27253, #27316, #27336, #27402, #27423, #27436 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Type, soglia 0 | #27431 `Type <- (Al<=0.5, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | #27165, #27269 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27185 `Type <- (ID<=7, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #27198, #27248 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27186 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #27387, #27388 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27189 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #27197 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27251 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #27193, #27208 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27195 `Type <- (Ca<=2, ID<=4, K<=0, Mg<=0.2, Si<=0.1) [RHS<=0]` | #27196, #27303 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27201 `Type <- (Ca<=2, ID<=3, K<=0, Mg<=0.2, Si<=0.3) [RHS<=0]` | #27284 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27203 `Type <- (Ca<=2, ID<=13, K<=0, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0]` | #27283, #27290 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27213 `Type <- (Al<=1.5, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0]` | #27206 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27209 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #27353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27417 `Type <- (Al<=0.1, ID<=10, K<=0, Mg<=0) [RHS<=0]` | #27214, #27215, #27216, #27286, #27378 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27218 `Type <- (Al<=0.6, ID<=14, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #27234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27420 `Type <- (Al<=0.2, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #27220, #27299 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27424 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #27227, #27229 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27228 `Type <- (Al<=0.4, ID<=5, K<=0, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27235, #27355 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27239 `Type <- (Al<=0.2, ID<=7, K<=0, Na<=0.7, Si<=0.2) [RHS<=0]` | #27241, #27244, #27304, #27385 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #27254 `Type <- (Ca<=1, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | #27255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27267 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27294 `Type <- (Al<=1.5, ID<=10, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #27295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27428 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #27311 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27315 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #27437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27317 `Type <- (ID<=3, K<=0.4, Na<=0.2) [RHS<=0]` | #27412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27318 `Type <- (ID<=5, K<=0.3, Na<=0.1) [RHS<=0]` | #27413, #27416 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27320 `Type <- (ID<=2, K<=1.3, Na<=0.2) [RHS<=0]` | #27326, #27441 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27410 `Type <- (ID<=1, Na<=0.7, Si<=1.4) [RHS<=0]` | #27321, #27346, #27392 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #27322 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #27347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27374 `Type <- (Ca<=1, ID<=14, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #27376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27409 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #27429 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 26272 | `Fe <- (Mg<=1.5) [RHS<=1]` | 2108 |
| 26278 | `Fe <- (RI<=1.5) [RHS<=1]` | 3528 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 62.63%; il minimo è 62.63%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 13453 regole riduce il termine quadratico di circa **4.2 volte** ((27445/13453)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7348 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_5/soglia_15/rfd_potate_glass_107_5_soglia_15.csv`
