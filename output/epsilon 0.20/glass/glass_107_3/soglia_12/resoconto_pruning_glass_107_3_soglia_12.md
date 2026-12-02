# Potatura semantica delle RFD — glass_107_3, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_107_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 10495 |
| RFD rimosse | 8252 |
| Riduzione | 44.0% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 10495 |
| Cluster con più di una RFD | 2619 |
| Cluster da una sola RFD | 7876 |
| RFD con donor set vuoto (non fuse) | 6343 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.19x |

## Lettura del risultato

La riduzione è 44.0% (8252 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2619 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 2 regole; rappresentante scelta: #16710 `Ba <- (K<=1.2, Na<=0.6, Si<=1.2, Type<=4) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16550 | `Ba <- (Al<=1.2, K<=1.2, Na<=0.6, Si<=1.2, Type<=4) [RHS<=2]` | 5 | 663 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 16710 | `Ba <- (K<=1.2, Na<=0.6, Si<=1.2, Type<=4) [RHS<=2]` | 4 | 722 | 0.0000 | 0.0000 | **rappresentante** |

La regola #16550 ha 5 attributi LHS contro 4 di #16710, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 55 regole; rappresentante scelta: #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17013 | `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | 3 | 5 | 8.0000 | 0.1667 | sbilanciata (somma distanze 8.0000 contro 1.1667) |
| 17278 | `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | 3 | 6 | 1.1667 | 0.0000 | **rappresentante** |
| 17516 | `Ba <- (Ca<=0, K<=0.1, Mg<=1.2) [RHS<=1]` | 3 | 5 | 8.0000 | 0.1667 | sbilanciata (somma distanze 8.0000 contro 1.1667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #17278 ha la somma di distanze minima (1.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #17013 (8.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #231 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #13, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #17 `Na <- (Al<=0, K<=0, Si<=0.4) [RHS<=1.2]` | #14, #15, #16, #20, #23, #25, #27, #32, #49, #51, #53, #57, #60, #67, #70, #81, #89, #93, #108, #115, #136, #140, #175, #179, #182, #186, #191, #201, #217, #227, #254, #255, #257 | condizione ridondante × 33 |
| RHS=Na, soglia 1.2 | #98 `Na <- (Ca<=0, ID<=1, Mg<=0) [RHS<=1.2]` | #18, #19, #22, #24, #26, #31, #44, #50, #52, #54, #59, #65, #69, #74, #83, #91, #95, #111, #125, #139, #145, #153, #154, #156, #158, #161, #162, #171, #174, #178, #180, #184, #189, #204, #211, #215, #226, #228, #248, #249, #251, #252 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #84 `Na <- (Al<=0, ID<=12, Si<=0.3) [RHS<=1.2]` | #21, #105, #222, #230, #233, #237, #253 | condizione ridondante × 7 |
| RHS=Na, soglia 1.2 | #62 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #28, #58 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #177 `Na <- (Ca<=2, ID<=2, Mg<=0, Si<=1) [RHS<=1.2]` | #29, #207, #212 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #225 `Na <- (Al<=0.8, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.2]` | #30, #141, #176, #206, #260, #281, #282 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #46, #129, #234, #277 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #34 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #130, #235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #35, #94, #110, #121, #135, #236 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #131, #238 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #37 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #64, #116, #134, #246 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #245 `Na <- (Al<=0.7, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.2]` | #38, #55, #117, #128 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #132, #243 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #41 `Na <- (Al<=0.9, Ca<=1, ID<=12, K<=0.4, Si<=0.1) [RHS<=1.2]` | #47, #56, #113, #122, #278 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #143 `Na <- (Al<=0, Ca<=0, Si<=0.8, Type<=0) [RHS<=1.2]` | #45, #72, #75, #88, #109, #123, #144, #150, #166, #187, #232, #240, #242, #274 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Na, soglia 1.2 | #87 `Na <- (Al<=0, ID<=3, Si<=1.2) [RHS<=1.2]` | #48, #68, #73, #76, #103, #112, #124, #138, #192, #205, #213, #239, #262, #263, #265, #266, #268, #283, #292 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #61, #66, #173, #210, #214 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #63 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #261, #293 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #71, #167 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #147 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #78, #82, #102, #104, #120, #127, #155, #271, #287 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #106 `Na <- (Al<=0.2, ID<=3, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #79, #80 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #216, #221 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #148, #197, #199, #290 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #92 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.2) [RHS<=1.2]` | #107, #119 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #114 `Na <- (Al<=0.7, ID<=3, K<=0.4, Mg<=1.2, Si<=0.3) [RHS<=1.2]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #224 `Na <- (Al<=0.7, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #126, #200, #209, #259, #280 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #165 `Na <- (Al<=0, Mg<=1.2, Si<=0.3, Type<=1) [RHS<=1.2]` | #142, #168, #193, #269, #270, #273, #284, #285, #286, #288, #289 | condizione ridondante × 6; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #159 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #169 `Na <- (Al<=0, Mg<=0.1, Si<=0.6, Type<=1) [RHS<=1.2]` | #267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #170 `Na <- (Ca<=1, ID<=3, Mg<=0, Si<=1) [RHS<=1.2]` | #202 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #272 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #194 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #275 `Na <- (Al<=0.3, K<=0.1, Si<=0, Type<=1) [RHS<=1.2]` | #196 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #256 `Na <- (Al<=0.2, Ca<=3, ID<=3, K<=0) [RHS<=1.2]` | #258 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #294 `Na <- (ID<=12, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #297, #346 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #340 `Na <- (ID<=12, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #295, #299, #344, #354, #355, #356, #373, #381, #399 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #296, #345, #378 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #312 `Na <- (Al<=0, K<=0, Si<=0.1) [RHS<=1.1]` | #298, #306, #308, #319, #320, #323, #330, #333, #334, #335, #338, #339, #347, #348, #350, #351, #352, #357, #358, #380, #382, #383, #390, #391, #392, #406 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #300, #341, #374, #384 | condizione ridondante × 4 |
| RHS=Na, soglia 1.1 | #302 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #327, #337, #366, #394, #397, #398 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #359 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #304, #311, #314, #315, #318, #326, #396 | condizione ridondante × 7 |
| RHS=Na, soglia 1.1 | #307 `Na <- (Ca<=1, ID<=12, K<=0, Si<=0.1) [RHS<=1.1]` | #349, #375 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #316 `Na <- (ID<=12, K<=0.4, Si<=0) [RHS<=1.1]` | #329, #332, #362, #402 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #322 `Na <- (Al<=0, Ba<=0, Ca<=1, Si<=0.1) [RHS<=1.1]` | #336, #386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #328 `Na <- (Al<=0.1, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #365, #370 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #331 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #361, #400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #377 `Na <- (Al<=0.5, ID<=9, K<=0.3, Si<=0.1) [RHS<=1.1]` | #343, #376, #379 | sbilanciata × 3 |
| RHS=Na, soglia 1.1 | #395 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #368, #371, #403, #404, #405 | condizione ridondante × 6 |
| RHS=Na, soglia 1 | #438 `Na <- (ID<=7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #409, #433, #436, #440, #442, #445, #456, #457, #458 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #419 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #410, #412, #415, #416, #420, #431, #437, #444, #446, #450, #451, #454 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Na, soglia 1 | #453 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434, #448 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #417, #430, #435, #447 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1 | #422 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #439 `Na <- (ID<=12, K<=0.2, Mg<=1.2, Si<=0) [RHS<=1]` | #443, #449, #452 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.9 | #482 `Na <- (ID<=7, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #459, #460, #461, #462, #463, #465, #472, #473, #477, #483, #486, #487, #492, #503, #504, #505, #506, #507, #509, #511, #514 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #464 `Na <- (Al<=0.7, ID<=7, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #466, #470, #489, #490 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #474, #494, #496, #497 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #484 `Na <- (Al<=0.1, ID<=12, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #478, #495, #498 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #501 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #485 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #515 `Na <- (Al<=0.3, K<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #542 `Na <- (ID<=2, K<=0.2, Mg<=0, Si<=0.1) [RHS<=0.8]` | #519, #540, #544, #554 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #520 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.2, Si<=0.1) [RHS<=0.8]` | #522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #524 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #534, #549 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.8 | #528 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #558, #562 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #551 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #559, #563 | condizione ridondante × 2 |
| RHS=Na, soglia 0.7 | #587 `Na <- (Al<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #564, #567, #570, #573, #574, #576, #580, #582, #584, #592, #595 | condizione ridondante × 11 |
| RHS=Na, soglia 0.7 | #569 `Na <- (Al<=0.1, ID<=5, Si<=0.1, Type<=0) [RHS<=0.7]` | #578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #579 `Na <- (Al<=0.1, ID<=12, Mg<=1.2, Si<=0) [RHS<=0.7]` | #583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #628 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #596, #599, #600, #606, #611, #613, #614, #617, #621, #622, #626, #630, #632, #633, #635, #636, #637, #638 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #602 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.6]` | #603, #605 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #604 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #607, #623 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.5 | #664 `Na <- (Al<=0, ID<=7, K<=0, Si<=0.1) [RHS<=0.5]` | #640, #641, #642, #643, #644, #646, #647, #648, #649, #650, #652, #653, #654, #655, #656, #657, #658, #659, #661, #665, #669, #670, #671, #673, #674, #675, #676 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.4 | #683 `Na <- (Al<=0.1, ID<=1, Mg<=0.1, Si<=0.1) [RHS<=0.4]` | #678 | condizione ridondante × 1 |
| RHS=Na, soglia 0.3 | #702 `Na <- (Al<=0, ID<=1, Si<=0.1) [RHS<=0.3]` | #688, #689, #690, #692, #693, #695, #698 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.2 | #709 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #707, #748, #753, #754 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #716 `Mg <- (Al<=0, K<=0, Na<=1, Type<=0) [RHS<=1.2]` | #708, #760, #809 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #710 `Mg <- (Al<=0.5, Ca<=0, K<=0.1, Na<=0.1, Type<=5) [RHS<=1.2]` | #741, #744, #745, #775, #796 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #725 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.3) [RHS<=1.2]` | #712, #714, #733, #735, #739, #752, #779, #788, #789, #790, #792, #794, #798, #799, #801, #805, #807 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #802 `Mg <- (Al<=0.1, Ca<=0, K<=0.3, Na<=0.4) [RHS<=1.2]` | #713, #731 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #800 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2) [RHS<=1.2]` | #715, #742, #755, #756, #757, #758, #795, #797 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.2 | #723 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #776, #783, #784 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #724 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #746 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #726 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=1) [RHS<=1.2]` | #791 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #728 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, Na<=1.2, Si<=0.8) [RHS<=1.2]` | #780 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #749 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0, Type<=2) [RHS<=1.2]` | #787 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #750 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #768, #778 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #766 `Mg <- (Al<=0.8, Ca<=1, K<=0.2, Na<=0.4, Si<=0, Type<=2) [RHS<=1.2]` | #767, #773 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #804 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=0) [RHS<=1.2]` | #781, #786 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #810 `Mg <- (Al<=0.1, Ba<=0, Ca<=0, Na<=1.2, Si<=0.8, Type<=2) [RHS<=1.1]` | #890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #824 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #811, #842, #870 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #850 `Mg <- (Al<=0.1, Ca<=0, Na<=0.4, Si<=1, Type<=4) [RHS<=1.1]` | #812, #854, #874 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #813 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1.1]` | #896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #836 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, Na<=0.7, Si<=0.5) [RHS<=1.1]` | #814, #837, #839, #866, #873 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #822 `Mg <- (Al<=0.1, Ca<=0, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #838, #849, #855, #872, #904 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #823 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #853, #856, #905 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #830 `Mg <- (Al<=0.9, Ca<=2, ID<=2, Na<=0.7, Si<=0.5) [RHS<=1.1]` | #891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #833 `Mg <- (Ca<=4, ID<=2, Na<=0.2, Si<=1.1) [RHS<=1.1]` | #863, #867 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #834 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, ID<=12, Na<=0.7, Si<=1.1) [RHS<=1.1]` | #835, #895 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #840 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #846, #894 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #859 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #869 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.3, Type<=4) [RHS<=1.1]` | #879, #881, #883 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #876 `Mg <- (ID<=2, K<=0.3, Si<=0.1) [RHS<=1.1]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #986 `Mg <- (Al<=0.8, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=1]` | #922, #923 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #949 `Mg <- (Al<=0.2, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1]` | #924, #925, #930, #962, #967, #977, #990, #1006, #1011, #1017, #1043, #1056, #1062, #1078, #1087, #1116 | condizione ridondante × 16 |
| RHS=Mg, soglia 1 | #928 `Mg <- (Al<=0.4, Ca<=0, Fe<=0, Na<=0) [RHS<=1]` | #926, #947, #948, #950, #953, #960, #988, #993, #1099, #1109, #1110 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1 | #936 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2, Type<=4) [RHS<=1]` | #938, #981, #1010, #1026, #1027, #1028, #1045, #1048, #1051, #1060 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #937 `Mg <- (Al<=0.1, Ca<=0, K<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #1018, #1024, #1054, #1055, #1058 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #943, #1040, #1063 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 1 | #956 `Mg <- (Al<=0.5, Ca<=0, ID<=12, Na<=0.6, Si<=1.1) [RHS<=1]` | #958, #1041, #1068, #1069, #1120 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #957, #998, #1014 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #975 `Mg <- (Al<=0.9, Ca<=0, K<=0.2, Na<=0.1, Si<=0.7) [RHS<=1]` | #1044, #1047, #1050, #1052 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #1103 `Mg <- (Ca<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #989, #1003, #1007, #1016, #1021, #1046, #1059, #1070, #1080 | condizione ridondante × 9 |
| RHS=Mg, soglia 1 | #1104 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #991 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #994 `Mg <- (Al<=0, ID<=3) [RHS<=1]` | #996, #1039, #1066 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #995 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #1097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #997, #1001, #1013, #1064 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #1112 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #1015 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1079 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=1]` | #1025 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1035 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4) [RHS<=1]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1067 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #1111 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1280 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.2) [RHS<=0.9]` | #1124, #1141, #1142, #1143, #1144, #1146, #1159, #1163, #1247, #1248, #1250, #1251, #1252, #1254, #1260, #1262, #1264, #1265, #1349, #1350, #1351, #1355, #1356, #1362, #1366, #1371, #1410, #1412, #1425, #1427, #1430, #1432 | condizione ridondante × 32 |
| RHS=Mg, soglia 0.9 | #1345 `Mg <- (Al<=0, Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #1125, #1289, #1375, #1382 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #1381 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1126 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1128 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #1205 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1153 `Mg <- (Al<=0.2, Ca<=0, Na<=0) [RHS<=0.9]` | #1129, #1283, #1320, #1333, #1378, #1418, #1419 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.9 | #1134 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #1376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1137 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1249 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0.9]` | #1145 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1155 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #1192, #1203, #1209, #1231 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #1323 `Mg <- (Ca<=0, ID<=12, Na<=0.2, Si<=1.1) [RHS<=0.9]` | #1174, #1175, #1186, #1196, #1197, #1200, #1225, #1293, #1296, #1297, #1299, #1327, #1328, #1330, #1374, #1435, #1436 | condizione ridondante × 17 |
| RHS=Mg, soglia 0.9 | #1176 `Mg <- (Al<=0.4, Ca<=1, ID<=12, K<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1184 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #1221, #1234 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1193 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #1188, #1204 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #1189 `Mg <- (Al<=0, Ca<=1, ID<=12, K<=0.3, Na<=1.2) [RHS<=0.9]` | #1190, #1304 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1206 `Mg <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1216 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1321 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1270, #1309, #1318, #1424 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #1300 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1271, #1308, #1313, #1314, #1315 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1420 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1311, #1403 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1398 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1319, #1423 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1396 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #1397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1575 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1444, #1596, #1655 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1445 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #1462, #1492, #1511, #1512, #1595, #1630, #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Mg, soglia 0.8 | #1463 `Mg <- (Al<=0.1, ID<=2, K<=0, Na<=0.8) [RHS<=0.8]` | #1493, #1516 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1467 `Mg <- (Ca<=5, Fe<=0, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1573 `Mg <- (Ca<=0, ID<=12, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #1469, #1472, #1485, #1523, #1524, #1559, #1560, #1583 | condizione ridondante × 8 |
| RHS=Mg, soglia 0.8 | #1520 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #1490, #1542, #1565, #1635, #1658 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1570 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1518, #1566, #1590, #1632, #1654 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1548 `Mg <- (Al<=0.1, Ca<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #1610 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1636 `Mg <- (Ca<=0, Na<=0, Si<=0.1) [RHS<=0.8]` | #1551, #1554, #1567, #1568, #1599, #1624 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1668 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1669 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1) [RHS<=0.7]` | #1698 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1717, #1787 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1768 `Mg <- (Al<=0.1, Ca<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.7]` | #1675, #1676 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1695 `Mg <- (Al<=0.1, Ca<=0, ID<=12, K<=0.3, Na<=0.9) [RHS<=0.7]` | #1682, #1697, #1731, #1739 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1785 `Mg <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #1711, #1788, #1798 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1712 `Mg <- (Al<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #1713, #1724, #1738, #1775 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1726 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.2) [RHS<=0.7]` | #1728, #1767 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1740 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1755, #1779 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1744 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1758 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #1748 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1772 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #1782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #1842 `Mg <- (Al<=0.2, Ca<=0, Na<=0, Si<=0.3) [RHS<=0.6]` | #1873 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #2048 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #1894 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1966 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #1895, #1948, #1951, #2015 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1896, #1997, #2003, #2017, #2044 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #1900 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #1903, #1905 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #1902 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #1941, #1949 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #1935 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #1946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2034 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #1936, #1944, #1945, #2023, #2026 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #1998 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2041 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #2052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2086 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2108 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2100, #2109, #2125 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2151 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2202, #2203, #2214 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2193, #2196, #2197 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2207 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #2160 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2231 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2171, #2189 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2194 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2212 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #2208 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2218 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2211 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2215 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #2216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2232 `Mg <- (Al<=0.5, Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #2233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2306 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2265 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2291 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #2277, #2278, #2289, #2290, #2294, #2316 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2409 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.6, Type<=3) [RHS<=1.2]` | #2415 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2443 `Al <- (Ca<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #2410, #2411, #2414, #2425, #2460, #2463, #2492, #2511 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2418 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #2429, #2458, #2461, #2488 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #2419 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #2453 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2427 `Al <- (Ba<=0, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2420, #2471, #2473, #2487, #2499, #2509, #2515 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2421, #2426, #2464, #2469, #2479, #2502, #2503, #2514 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2422 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #2470, #2504 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2501 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2477 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #2428 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2430 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #2462, #2490 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431, #2457, #2459, #2489 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #2496 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2432, #2433, #2493 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2434, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2444 `Al <- (Ca<=1, Mg<=0.7, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2436, #2445 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2480 `Al <- (Ca<=3, Na<=0.1, Type<=0) [RHS<=1.2]` | #2437, #2468, #2533 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2448 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #2447, #2531 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2485, #2524 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2452, #2474, #2484, #2532 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2517, #2519 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2518 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2466 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2527 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2497 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #2507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2512 `Al <- (Ba<=0, Ca<=6, Si<=0.5, Type<=0) [RHS<=1.2]` | #2508, #2510 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2647 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2534, #2536, #2582, #2621, #2648, #2698 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2546 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2583 `Al <- (Ca<=0, Mg<=1.2, Na<=0.3, Type<=1) [RHS<=1.1]` | #2537, #2541, #2545, #2547, #2549, #2551, #2569, #2600, #2622, #2713 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2538 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #2544, #2552 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2540 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #2711, #2717 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2570 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2548, #2550, #2571 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2553 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #2575, #2593, #2601, #2615, #2660, #2718 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2559, #2599, #2654, #2667, #2724 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2555 `Al <- (ID<=8, Si<=0.1) [RHS<=1.1]` | #2680 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2632 `Al <- (ID<=12, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #2556, #2580, #2631, #2668, #2669, #2690, #2699 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2557, #2561, #2568, #2628, #2651, #2673, #2692, #2700, #2703, #2710, #2726 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2670 `Al <- (Ca<=1, ID<=11, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2562, #2607, #2653, #2655, #2657, #2671, #2719 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2633 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2564, #2574, #2585, #2590, #2627, #2663, #2666, #2694, #2696 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2565 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2616, #2630, #2645, #2708 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2723 `Al <- (Ca<=2, ID<=12, Na<=0.1) [RHS<=1.1]` | #2566, #2650, #2709, #2727 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2728 `Al <- (ID<=7, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2567, #2646, #2652, #2683 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2572, #2665, #2682, #2695, #2738 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2659 `Al <- (Ca<=2, Na<=0.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2634, #2661, #2737 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2577 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #2681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2579 `Al <- (ID<=12, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #2588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2697 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2581 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2594 `Al <- (Ca<=0, Mg<=1.2, Si<=0.4, Type<=1) [RHS<=1.1]` | #2595, #2603, #2623, #2701, #2702 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2688 `Al <- (Ba<=1, Ca<=3, Na<=0, Si<=0.2) [RHS<=1.1]` | #2596, #2720 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2617, #2618, #2677, #2678, #2679 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2604 `Al <- (Ca<=1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #2684, #2686 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2611 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #2733, #2735 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2612 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #2640, #2729 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2712 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2730 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2674, #2676, #2714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2689 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2739 `Al <- (Ba<=1, ID<=6, Mg<=1.2, Si<=0.3) [RHS<=1]` | #2952, #2958, #2968, #2985, #3009 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2740 `Al <- (Ba<=1, ID<=3, Mg<=1.2, Si<=0.4) [RHS<=1]` | #2794, #2861, #2967, #2984, #3001 | sbilanciata × 5 |
| RHS=Al, soglia 1 | #2741 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2838, #2894, #2986 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2743, #2753, #2837, #2868, #2891, #2927, #2941, #3006 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2744, #2836, #2859, #2867, #2882, #2997 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3021 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #2745, #2797, #2884, #2890, #2938, #3005, #3024 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2746 `Al <- (Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #2923, #2989, #2993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2914 `Al <- (ID<=12, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #2747, #2805, #2807, #2845, #2851, #2852, #2858, #2947, #2948, #2949 | condizione ridondante × 10 |
| RHS=Al, soglia 1 | #2748 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.2) [RHS<=1]` | #2752, #2803, #2809, #2810, #2978 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2749 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #2827, #2863 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2999 `Al <- (Ca<=2, Na<=0, Si<=0.2) [RHS<=1]` | #2750, #2751, #2771, #2781, #2826, #2862 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #2754 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2756, #2916, #2946 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2936 `Al <- (ID<=8, Mg<=1.2, Si<=0.1) [RHS<=1]` | #2757, #2889, #2917, #2970, #3022 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #3019 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #2758, #2760, #2883, #2885, #2937 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2759, #2888, #2913, #2960 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2779, #2784, #2931 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2982 `Al <- (Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #2768 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2772 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #2811, #2821 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2991 `Al <- (Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #2774, #2804, #2973 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2815, #2816, #2975 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2777 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #2877 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2788, #2814, #2900 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2790 `Al <- (Ca<=1, ID<=12, K<=0.3, Si<=0.3) [RHS<=1]` | #2799, #2857, #2865, #2866, #2922 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2792, #2823, #2915 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #3000 `Al <- (Ba<=1, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #2793, #2831, #2833, #2840, #2853, #2893, #2959, #2963, #3010 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Al, soglia 1 | #2796 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2795, #2855, #2897, #2919, #2950 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2806, #2854 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2800 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #2856, #2899, #2921, #2951 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3003 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2822, #2844, #3002 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2824 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #2872, #2929, #2983 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #2896 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #2832, #2898, #2920 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2964 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #2834, #2961, #2962 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2965 `Al <- (ID<=7, K<=0.7, Na<=0.3, Si<=1) [RHS<=1]` | #2835, #2892, #2942 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2908 `Al <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=1]` | #2846, #2848, #2849, #2850, #2901, #2902, #2903, #2910, #2933, #2956, #2957, #2981, #2998, #3017 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2954, #2992 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2873 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #2990 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2911 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.2, Type<=4) [RHS<=1]` | #2912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3007 `Al <- (Ba<=0, ID<=8, Na<=0.4, Si<=0.6) [RHS<=1]` | #2924 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2925, #2926, #2939, #2940 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2945 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #3004, #3023 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2987 `Al <- (Ca<=1, ID<=12, Mg<=1.2, Si<=0.1) [RHS<=1]` | #2969, #2971, #3026 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3186, #3251, #3395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3028 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3188, #3253, #3396 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3029 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3066, #3171, #3272, #3306, #3379, #3403 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3031 `Al <- (ID<=2, Si<=0) [RHS<=0.9]` | #3056, #3057, #3067, #3132, #3162, #3234, #3248, #3291, #3294, #3330, #3376, #3377, #3402, #3425 | condizione ridondante × 14 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3032, #3176, #3182, #3242, #3340 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3239 `Al <- (ID<=7, K<=0.4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3033 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3035 `Al <- (ID<=12, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #3034, #3113, #3204, #3335, #3371 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3038 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3039 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #3193, #3237, #3243, #3338 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3244 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3443 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #3041, #3232 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3445 `Al <- (Ca<=3, ID<=7, Na<=0) [RHS<=0.9]` | #3042 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3043 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3071, #3392 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3414, #3416 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3112 `Al <- (Ba<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #3045, #3046, #3061 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3047, #3114, #3311 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3271 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3048, #3058, #3060, #3115, #3275, #3312, #3314 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3109 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3050 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3106, #3151, #3281, #3366 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3125 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #3051, #3074, #3108, #3369 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3431 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #3054 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3429 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3274 `Al <- (Ca<=1, ID<=9, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3059 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3062 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3064 `Al <- (ID<=3, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=0.9]` | #3063, #3164, #3166, #3172 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070, #3120, #3123, #3299, #3378 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3236 `Al <- (ID<=7, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #3068, #3260, #3308 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3249 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #3069, #3124 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3073 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3095, #3098, #3389 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3075 `Al <- (Ca<=1, Mg<=1.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3086, #3207, #3283 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3080 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3365 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3160 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #3083, #3119, #3156, #3209, #3341, #3368 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3085 `Al <- (Ca<=2, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #3211, #3370 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3145, #3246, #3430 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3090 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #3439 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3322 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3091, #3092, #3093, #3096, #3134, #3135, #3139, #3140, #3219, #3288, #3319, #3323, #3324, #3381, #3382, #3387, #3410 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3099, #3229, #3303 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3102 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3216 `Al <- (Na<=0, Si<=1.1, Type<=0) [RHS<=0.9]` | #3116, #3279, #3286, #3320, #3350, #3351, #3411 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3307 `Al <- (Ca<=1, ID<=10, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=0.9]` | #3121, #3122, #3278 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3126 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3344, #3347, #3408, #3421 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #3423 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #3129, #3225, #3230, #3442 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3130, #3141, #3144, #3212, #3214, #3292 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3418 `Al <- (Ba<=1, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3131, #3358, #3360 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3295 `Al <- (ID<=8, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3142, #3202, #3203 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3426 `Al <- (ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3143, #3213, #3293, #3357, #3359, #3424 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3161 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #3342 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3168 `Al <- (ID<=7, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3167, #3173 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3170, #3290 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3267 `Al <- (Ca<=2, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3174, #3194, #3268 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3175 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3264, #3270, #3276, #3277, #3315, #3317 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3179 `Al <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3178, #3181, #3185, #3263, #3339 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3183 `Al <- (Ca<=2, ID<=11, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3191, #3265, #3337, #3446, #3448 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3189 `Al <- (Ba<=0, ID<=9, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3198, #3334 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3190 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3192, #3336 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3196 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3215 `Al <- (Na<=1, Si<=0, Type<=0) [RHS<=0.9]` | #3280, #3297, #3309, #3352, #3406, #3412 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3221 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.2, Type<=4) [RHS<=0.9]` | #3438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3226, #3240, #3356 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3327 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #3231, #3328 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3238, #3447 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3332 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3250 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #3325, #3326 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3282 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3321, #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3302 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3348 `Al <- (ID<=4, K<=1.2, Na<=0.1) [RHS<=0.9]` | #3422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3373 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3404 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3750 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #3449 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3534 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #3450, #3451, #3453, #3535, #3558, #3572, #3576, #3587, #3588, #3589 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3597 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #3452, #3506, #3519, #3568, #3582, #3584, #3625, #3697, #3745 | condizione ridondante × 9 |
| RHS=Al, soglia 0.8 | #3457 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3471, #3655 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3473 `Al <- (ID<=7, K<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #3460, #3462, #3463 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3468 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3461, #3493, #3599, #3711, #3726 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470, #3503 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3616 `Al <- (ID<=7, K<=1.2, Na<=0) [RHS<=0.8]` | #3474, #3502, #3541, #3598, #3607, #3617, #3747 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3476, #3563, #3684, #3734, #3748 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3478 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #3524, #3700, #3701, #3720, #3722 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #3498 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #3479, #3499, #3501, #3512, #3528, #3696, #3731 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705, #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3492, #3495, #3561 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3730 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3487, #3491, #3500, #3704 | sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #3488 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #3510, #3526, #3592 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3489 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3490, #3513, #3560, #3593 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3707 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3496, #3514, #3530, #3594 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3497 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #3515, #3531, #3595, #3708 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3505 `Al <- (K<=1.2, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3539, #3575, #3577, #3623, #3634, #3648, #3649, #3650, #3653, #3679, #3680, #3681, #3715 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #3508 `Al <- (K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.8]` | #3574, #3654, #3698 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3591 `Al <- (Ba<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3509, #3516, #3525, #3532, #3596 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3566 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3517, #3746 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3520 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3709 `Al <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #3533, #3562, #3706 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3536 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #3618, #3659 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3537 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #3619, #3660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3538 `Al <- (ID<=1, K<=1.2, Si<=0.1, Type<=0) [RHS<=0.8]` | #3665, #3735, #3739 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3667 `Al <- (ID<=12, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3542 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606, #3608 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3693 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #3611, #3635, #3641, #3651 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #3691 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #3613, #3702 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3621 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #3627, #3658, #3664 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3628 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3663, #3733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3736 `Al <- (Ba<=1, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3629, #3656, #3666 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #3737 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3630, #3637, #3662 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3652 `Al <- (K<=0.4, Mg<=1.2, Na<=0.2, Si<=0, Type<=1) [RHS<=0.8]` | #3682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3723 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3672 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3687 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #3699, #3710, #3721 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3727 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #3728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3771 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #4077, #4099 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3776 `Al <- (ID<=7, K<=0.3, Mg<=1.2, Si<=0) [RHS<=0.7]` | #3877 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #3785, #3946, #3947, #3951, #3986, #4007 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3791 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3913 `Al <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #3792, #3865 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3892 `Al <- (ID<=10, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3793, #3809, #3821, #3856, #3857, #3866, #3894, #3903, #3904, #3918, #3925, #3972, #3974 | sbilanciata × 7; condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #3794 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3912 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3795, #3805, #3808, #3820, #3860, #3861, #3862, #3922, #4058 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3801 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3983, #4098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3906 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #3807, #3859 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3811 `Al <- (Ba<=0, Ca<=1, ID<=12, Na<=0) [RHS<=0.7]` | #3979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3813, #3832, #3882, #3941, #3988, #4034, #4038, #4085 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3814 `Al <- (ID<=1, K<=1.2, Mg<=0.2, Si<=0.2, Type<=0) [RHS<=0.7]` | #3910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3847 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #3815, #3896, #4076 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3923, #3989, #4050 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #3980, #4020, #4094 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3824 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #4043, #4087 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #4049, #4089, #4090 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4086 `Al <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3826, #4004, #4029, #4047 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4048 `Al <- (ID<=10, K<=1.2, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #3827, #4091 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #4044 `Al <- (ID<=9, K<=1.2, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3833, #4040, #4088 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #3849 `Al <- (Ba<=0, K<=0, Na<=0, Type<=0) [RHS<=0.7]` | #3840, #3948, #3949, #3950, #3981, #3987 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3844, #3883, #3884, #3938, #4042 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4052 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #3845 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3852 `Al <- (Ba<=0, ID<=12, K<=0.5, Na<=0, Type<=0) [RHS<=0.7]` | #3853, #3872, #3873, #3930, #4022 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889, #3916 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #4046 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3878, #3997, #4056 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3905, #3971, #3975 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3890 `Al <- (ID<=4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #3970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3893 `Al <- (ID<=2, K<=1.2, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=0.7]` | #4078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4071 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #3895, #3907, #3908, #3964, #4075 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #4003 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #3952, #3990, #3994 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4037 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #3957, #3992, #4060 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #4051 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #3991 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4036 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3993 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4015 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.2, Na<=0.3) [RHS<=0.7]` | #4055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4019 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #4053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4161 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4101, #4102, #4107, #4109, #4110, #4163 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4125 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #4130, #4157 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4258 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #4127, #4129, #4159, #4261 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4131 `Al <- (ID<=4, K<=0.3, Si<=0) [RHS<=0.6]` | #4292 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4133, #4190, #4197, #4297, #4317, #4322, #4439, #4473 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #4134 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #4179, #4195, #4307, #4308, #4323, #4334, #4390 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4289 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4138, #4139, #4155, #4198, #4199, #4202, #4213, #4244, #4291, #4306, #4381, #4405, #4406, #4429 | condizione ridondante × 12; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4151, #4383, #4391, #4408, #4413 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #4167 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #4396, #4441, #4470 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4169 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #4399, #4427, #4469 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4181, #4303, #4310, #4315, #4339, #4458 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #4420 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #4183, #4187, #4238, #4304, #4335, #4337, #4338, #4370 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #4418 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4184, #4305, #4316, #4343 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #4425 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #4186, #4237, #4266, #4344, #4366, #4367, #4440 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4222 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #4194, #4277, #4398, #4435, #4446, #4447, #4472 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4410 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4232, #4362, #4415 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4426 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4233, #4268 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4421 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #4234, #4240 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4239 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #4267, #4363 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #4246 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #4457 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4294, #4448 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4352 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.1, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511, #4553 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4510 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #4665, #4680, #4684, #4728, #4786 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4528, #4719, #4736 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4636 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4515, #4578, #4581, #4639, #4650, #4659, #4681, #4717, #4735, #4757, #4762, #4764, #4765, #4788 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #4531 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #4708, #4729 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4661 `Al <- (ID<=1, K<=0, Na<=0.5, Si<=0.6) [RHS<=0.5]` | #4573, #4666, #4685, #4718, #4787 | condizione ridondante × 5 |
| RHS=Al, soglia 0.5 | #4733 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4610, #4693, #4742 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4613 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #4702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4651 `Al <- (ID<=10, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #4654, #4660, #4711 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4705 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4670, #4741, #4754 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4760 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=1, Si<=0.1) [RHS<=0.5]` | #4789 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #4794 `Al <- (ID<=2, K<=0.2, Si<=0) [RHS<=0.4]` | #4869, #4876, #4879 | condizione ridondante × 3 |
| RHS=Al, soglia 0.4 | #4798 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4905, #4929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #4799 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #4906, #4930 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #4881 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.4]` | #4888, #4892, #4959 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #4920 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5158 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #5122 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5124 `Si <- (Al<=0, ID<=12, Na<=0.2) [RHS<=1.2]` | #5165, #5166, #5167, #5204, #5229, #5255, #5256, #5329, #5330, #5350, #5442, #5443, #5444, #5466, #5509, #5541, #5542, #5543 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5496 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5125 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5126 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5129, #5335 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5296 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.5) [RHS<=1.2]` | #5131, #5237, #5248, #5302, #5368, #5392, #5470, #5518 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5201 `Si <- (Al<=1.1, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5132, #5134, #5304 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5133 `Si <- (Ca<=3, ID<=12, Mg<=1.2, Na<=0) [RHS<=1.2]` | #5196, #5300 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5135 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5136 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5247, #5337, #5524 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5425 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #5137 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5144 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5491 `Si <- (Al<=0.6, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5146, #5179, #5181 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5148 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #5359, #5366 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5517 `Si <- (Al<=0.4, Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #5150 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5151 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5287, #5448 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5152 `Si <- (Al<=0.1, Ca<=1, ID<=6, K<=0, Mg<=0.5) [RHS<=1.2]` | #5324, #5341, #5342, #5363, #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5246 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5154 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5157, #5189 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5426 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.2) [RHS<=1.2]` | #5160, #5213, #5233 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5499 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5163, #5336 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5441 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #5170, #5190, #5194, #5308 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5212 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #5174 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5191 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #5306, #5377, #5467 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5197 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5360, #5391, #5397, #5526 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5317, #5318, #5437 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5280 `Si <- (Al<=0.1, Ca<=1, ID<=2, Na<=1.2) [RHS<=1.2]` | #5202, #5508, #5510, #5511, #5534 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5370, #5393 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5400 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5211 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5270, #5386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5214 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5264, #5265, #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5262 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=1.2]` | #5217, #5269 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5291 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5221, #5313 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5413 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #5222, #5223, #5224 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5380 `Si <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.2, Type<=1) [RHS<=1.2]` | #5228 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5232 `Si <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=1.2]` | #5423, #5501, #5539 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5236, #5468, #5469 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5399 `Si <- (Ba<=0, Ca<=1, ID<=5, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #5238, #5417 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5440 `Si <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #5239, #5438 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5478 `Si <- (Al<=0.2, Ba<=0, K<=0.4, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5520 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5259 `Si <- (Al<=0.4, K<=0.3, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5381 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5283 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #5348, #5419 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5295 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #5303, #5340, #5449 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5298 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #5307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5462 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5362 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5339 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.3) [RHS<=1.2]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5516 `Si <- (Al<=0.1, Ca<=1, ID<=2, K<=0.2) [RHS<=1.2]` | #5344 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5385 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #5411 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5388 `Si <- (Al<=0.7, Ba<=0, Ca<=2, Fe<=0, Na<=0, Type<=0) [RHS<=1.2]` | #5450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5407 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #5477 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5412 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5446 `Si <- (Al<=0.3, Ba<=2, ID<=2, K<=0.5, Mg<=0.1, Na<=1.1) [RHS<=1.2]` | #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5512 `Si <- (Al<=0, Ca<=4, ID<=4, Mg<=0.5) [RHS<=1.2]` | #5515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5531 `Si <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0.7, Na<=0.6) [RHS<=1.2]` | #5533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5806 `Si <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1.1]` | #5546, #5608, #5763 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5637 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #5552, #5554 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5634 `Si <- (Ca<=1, Mg<=0.9, Na<=0, Type<=1) [RHS<=1.1]` | #5553, #5638, #5696, #5715, #5716, #5807 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5847 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5563 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5755, #5843 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5564 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5589, #5642, #5740, #5828 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5599 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5567, #5601 | sbilanciata × 2 |
| RHS=Si, soglia 1.1 | #5592 `Si <- (ID<=5, K<=0, Mg<=0, Na<=0.8) [RHS<=1.1]` | #5570, #5594, #5596, #5710, #5741, #5745, #5748, #5777, #5796, #5797, #5814, #5826 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #5572 `Si <- (Ca<=1, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.1]` | #5626 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5590, #5732, #5743 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5600, #5737 | sbilanciata × 3 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5582 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5782 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #5587 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5593 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5705 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #5609 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5650 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.3, Na<=0.7) [RHS<=1.1]` | #5615 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5645 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #5622, #5623, #5684, #5685, #5728, #5730 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5627 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5682 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #5639, #5703, #5749 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5818 `Si <- (Ba<=0, K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5643 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5654 `Si <- (Al<=0.5, Ca<=1, ID<=5, K<=0.2, Na<=0.3) [RHS<=1.1]` | #5727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5855 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #5657 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5658 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #5764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5659 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #5803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5708 `Si <- (K<=0, Mg<=0, Na<=0.4, Type<=3) [RHS<=1.1]` | #5670, #5711, #5721, #5750, #5852 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5692 `Si <- (Ca<=1, K<=0.1, Mg<=1.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5713, #5717, #5758 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5706 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=4) [RHS<=1.1]` | #5846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5709 `Si <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5753 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5718 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5760 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5722 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5724 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #5757 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5853 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.7) [RHS<=1.1]` | #5729, #5731, #5830 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5761 `Si <- (Al<=0.2, Ca<=1, K<=0.4, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5799 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5815 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5801 `Si <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5819 `Si <- (Al<=0.1, Ca<=4, ID<=1, Mg<=0.3) [RHS<=1.1]` | #5808 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5923, #6169 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5941 `Si <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1]` | #5859, #5866, #5937, #5995, #6013, #6134, #6153, #6223 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5860 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #6135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5867 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5872 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #5917, #6014, #6253 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #5874, #5907, #5909, #6017, #6238 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5876 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #5878, #5885, #5886, #5888, #5910, #5918, #5919, #5920, #5924, #6008 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5879 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #5928, #5934, #5949, #5992, #6004, #6009, #6010, #6011, #6012, #6015, #6062, #6067, #6099, #6100, #6107, #6116, #6117, #6128, #6138, #6187, #6218, #6219, #6222, #6263, #6269, #6270, #6283 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883, #6246 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5891 `Si <- (Ca<=1, ID<=12, Mg<=1.2, Na<=0) [RHS<=1]` | #6140 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5893 `Si <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=1]` | #5911, #5912, #6101 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5897 `Si <- (Ca<=3, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #5922, #6118 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5900 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5901, #5914, #6122 | sbilanciata × 3 |
| RHS=Si, soglia 1 | #5902 `Si <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.2) [RHS<=1]` | #5916, #6255 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5929 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #5904, #6159 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6274 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5939, #6133, #6139, #6160, #6277 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5942 `Si <- (Al<=0.1, Ca<=4, ID<=4, K<=0, Mg<=0.3) [RHS<=1]` | #5944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5945 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #5954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5947 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #6092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6090 `Si <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5948, #6080 | sbilanciata × 2 |
| RHS=Si, soglia 1 | #6026 `Si <- (Al<=0.3, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1]` | #5974, #6061 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6168 `Si <- (ID<=1, Mg<=1, Na<=0.2) [RHS<=1]` | #5987 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5988 `Si <- (Al<=0.6, Fe<=0, K<=0.2, Na<=0, Type<=0) [RHS<=1]` | #5989, #5990, #6038, #6079, #6188, #6194, #6195, #6196 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6081, #6129 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6105 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.7) [RHS<=1]` | #6056, #6060 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6057 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #6064, #6189 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6086 `Si <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6254 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6104 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6267 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6167 `Si <- (ID<=1, Mg<=1.2, Na<=0.1) [RHS<=1]` | #6119 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6237 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6293 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #6370, #6387, #6421, #6422, #6439, #6523 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6294 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #6303, #6312, #6474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6311, #6385, #6386, #6452, #6460, #6466 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6300, #6302 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6301 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #6305, #6306, #6307, #6315, #6316, #6318, #6319 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.9 | #6309 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #6393, #6420 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6313 `Si <- (ID<=2, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6373, #6469 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6317 `Si <- (ID<=1, K<=0.3, Mg<=0.9, Na<=0.2) [RHS<=0.9]` | #6425, #6471, #6483, #6561 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6329 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #6330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6337 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6350, #6356 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418, #6426 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6374 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #6415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6410 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6451 `Si <- (K<=0.1, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #6465, #6522 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6454 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #6489, #6555 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6509 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #6478 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6574 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #6600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6772 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6575, #6595, #6735, #6882, #6884 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6576 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #6669 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6599, #6602, #6852, #6855 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6776 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #6594, #6601, #6869 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6699 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6623 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6626 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #6721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6627 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6628 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6668, #6708, #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #6634 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #6702, #6839 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6638 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #6691, #6723, #6729 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6743 `Si <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6666, #6677, #6695, #6696, #6697, #6704, #6846, #6847, #6885 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6672 `Si <- (Al<=0.1, Ca<=1, ID<=7, K<=0, Na<=0.3) [RHS<=0.8]` | #6700, #6783, #6831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6692 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #6718, #6727, #6788, #6798, #6836 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6736 `Si <- (Al<=0.1, ID<=11, Mg<=0, Na<=0.6) [RHS<=0.8]` | #6705 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6707 `Si <- (Al<=0.1, ID<=8, K<=0.4, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #6800 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6725 `Si <- (Ba<=0, ID<=2, K<=0.3, Mg<=0, Na<=0.6) [RHS<=0.8]` | #6726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6728 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #6789 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6874 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6771 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6872 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6868 `Si <- (Al<=0.1, Ca<=1, ID<=8, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #6779 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6879 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.3) [RHS<=0.8]` | #6796 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6797 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #6804, #6840 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.7 | #6886 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #6887, #6912, #6944, #6951, #6959, #6974 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6926 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #6907, #6927, #6937, #6939 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #6910 `Si <- (Ba<=0, ID<=12, K<=0.1, Na<=0) [RHS<=0.7]` | #6961, #6975 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #6980 `Si <- (Al<=0, ID<=12, Na<=0) [RHS<=0.6]` | #6994, #7001, #7006, #7012, #7013, #7015, #7016, #7021, #7031, #7049, #7054 | condizione ridondante × 11 |
| RHS=Si, soglia 0.6 | #6983 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #6990, #6997, #7044, #7045, #7047 | condizione ridondante × 5 |
| RHS=Si, soglia 0.6 | #7007 `Si <- (Al<=0.1, ID<=12, K<=1.2, Na<=0) [RHS<=0.6]` | #6998, #7002, #7004, #7008, #7009, #7010, #7011, #7018, #7020, #7025, #7026, #7030, #7032, #7035, #7046, #7048 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 0.5 | #7109 `Si <- (Al<=0.3, ID<=12, K<=0.1, Mg<=0.4, Na<=0) [RHS<=0.5]` | #7062, #7063, #7113, #7114, #7115, #7121, #7127, #7138, #7140 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Si, soglia 0.5 | #7075 `Si <- (Al<=0.2, Ba<=0, ID<=10, Mg<=0.4, Na<=0) [RHS<=0.5]` | #7076, #7091 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #7143 `Si <- (Al<=0.2, ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #7096, #7108, #7128 | condizione ridondante × 3 |
| RHS=Si, soglia 0.4 | #7174 `Si <- (Al<=0.1, ID<=9, K<=1.2, Mg<=0.3, Na<=0) [RHS<=0.4]` | #7184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #7196 `Si <- (Al<=0, ID<=12, Mg<=0.4, Na<=0) [RHS<=0.4]` | #7191 | condizione ridondante × 1 |
| RHS=Si, soglia 0.3 | #7238 `Si <- (Al<=0, ID<=8, Mg<=0.4, Na<=0) [RHS<=0.3]` | #7217 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7303 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7282 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7251, #7270, #7276, #7304 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7256 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7264 `K <- (Al<=0.5, Mg<=1.2, Si<=0) [RHS<=1.2]` | #7255, #7275 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7259 `K <- (Al<=0.5, Ca<=5, Si<=0) [RHS<=1.2]` | #7260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7261 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #7273, #7274 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7262 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #7290, #7296 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7263 `K <- (Al<=0.6, Mg<=0.7, Si<=0) [RHS<=1.2]` | #7293, #7294, #7297 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #7277 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7265 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7267 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=1.2) [RHS<=1.2]` | #7268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7269, #7302 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7286, #7288, #7299, #7300 | condizione ridondante × 4 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7382 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #7306 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7308 `K <- (Al<=0.2, Na<=1.2, Si<=0) [RHS<=1.1]` | #7315, #7327 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7334 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7311 `K <- (Al<=1.2, Ba<=0, Si<=0.1) [RHS<=1.1]` | #7416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7413 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7312, #7392 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7313 `K <- (Ba<=0, Ca<=2, Mg<=1.2, Na<=0.8) [RHS<=1.1]` | #7322, #7323, #7324, #7325, #7366, #7369, #7370, #7376, #7384, #7389 | condizione ridondante × 10 |
| RHS=K, soglia 1.1 | #7425 `K <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7314, #7336, #7404, #7405, #7429 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7424 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #7317, #7319, #7337, #7338, #7354, #7419 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7320, #7321, #7326, #7345, #7390, #7391, #7414 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7364 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1.1]` | #7328, #7344, #7365, #7377, #7379, #7385 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7329 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7426 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7331, #7428 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7347, #7421 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7333 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=0.9) [RHS<=1.1]` | #7335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7362 `K <- (Al<=0, Mg<=1.2, Na<=0.5) [RHS<=1.1]` | #7341 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7342 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7400 `K <- (Al<=0.5, Ba<=2, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=4) [RHS<=1.1]` | #7348, #7349, #7350, #7398, #7399 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #7355 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #7352, #7381 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7353 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #7383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356, #7395, #7396 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7411 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7406 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7363 `K <- (Al<=0.7, Ba<=0, Mg<=1.2, Si<=0.6) [RHS<=1.1]` | #7402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7410 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #7372 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7380 `K <- (Ba<=0, Mg<=1.2, Si<=0.1) [RHS<=1.1]` | #7387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409, #7415 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7420, #7423 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #7434 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7433, #7474, #7498, #7500, #7515, #7516, #7548, #7565, #7568, #7578, #7583 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=K, soglia 1 | #7446 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #7435, #7454, #7520, #7530, #7532, #7540, #7542, #7546, #7569 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #7586 `K <- (Ba<=0, Ca<=2, Si<=1.2, Type<=0) [RHS<=1]` | #7436, #7462, #7463, #7528, #7560, #7585, #7587 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 1 | #7537 `K <- (Ca<=1, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=1]` | #7437, #7443, #7444, #7464, #7488, #7489, #7490, #7529, #7550, #7551, #7552, #7553, #7554 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7471, #7475, #7577, #7582, #7584 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #7527 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #7439, #7556 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7547 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #7440 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7441 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #7465, #7491 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442, #7447 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7504 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #7445, #7453, #7519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7472 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.2) [RHS<=1]` | #7448, #7476, #7499, #7501, #7566, #7567 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451, #7526, #7558, #7559, #7573, #7574, #7581, #7592 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #7591 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #7452, #7579, #7588 | sbilanciata × 3 |
| RHS=K, soglia 1 | #7531 `K <- (Ba<=0, Ca<=6, Mg<=0.6, Na<=1.2, Si<=0.6) [RHS<=1]` | #7455, #7534 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7456, #7466 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7538, #7545 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459, #7495, #7503, #7518, #7576 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460, #7544 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7461, #7486, #7487, #7555, #7557 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7470, #7482, #7483, #7484, #7494, #7561, #7563, #7575 | condizione ridondante × 8 |
| RHS=K, soglia 1 | #7473 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.2) [RHS<=1]` | #7514, #7517 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7523 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #7477, #7521, #7541 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7580 `K <- (Ca<=1, Si<=0.5, Type<=1) [RHS<=1]` | #7479, #7480 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7493 `K <- (Al<=0.1, Ba<=0, Mg<=1.2) [RHS<=1]` | #7481, #7570 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7485 `K <- (Ca<=0, ID<=12, Si<=1.2) [RHS<=1]` | #7595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502, #7510 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7507 `K <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #7509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7571 `K <- (Al<=0.3, Ba<=1, Ca<=1, Si<=1.1) [RHS<=1]` | #7522, #7564, #7572 | sbilanciata × 3 |
| RHS=K, soglia 1 | #7524 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #7535 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7596, #7630, #7634, #7635, #7643, #7645, #7646, #7648, #7652, #7653, #7668, #7672, #7680, #7696, #7726, #7742 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7673 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.9) [RHS<=0.9]` | #7597, #7628, #7671, #7678, #7698, #7699 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7639 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #7598, #7642, #7679, #7694 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7600 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7709, #7710 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601, #7689, #7748, #7752 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7743 `K <- (Al<=0.5, Ca<=1, Mg<=1.2, Na<=1) [RHS<=0.9]` | #7602, #7644, #7682, #7701, #7702 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7607, #7608, #7609, #7612, #7614, #7686, #7688, #7716, #7740, #7744 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7687 `K <- (Ca<=1, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7610, #7615, #7617 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611, #7690, #7750 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7657 `K <- (Al<=1.2, Ca<=1, Mg<=1.2, Si<=0.5) [RHS<=0.9]` | #7613, #7712, #7718, #7723 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #7616 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Si<=1, Type<=1) [RHS<=0.9]` | #7629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7660 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #7618, #7661, #7662, #7685, #7700, #7706, #7734, #7735, #7754 | condizione ridondante × 9 |
| RHS=K, soglia 0.9 | #7747 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7619, #7620, #7625, #7626, #7627, #7676, #7751 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7707 `K <- (Ca<=0, Na<=1.2, Type<=0) [RHS<=0.9]` | #7622, #7623, #7692, #7746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7715 `K <- (Ca<=1, Na<=0.9, Si<=1, Type<=2) [RHS<=0.9]` | #7624, #7636, #7637, #7638, #7654, #7655, #7713, #7714, #7717, #7736, #7737, #7739, #7755, #7756 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=K, soglia 0.9 | #7632 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #7641, #7721 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7738 `K <- (Ba<=2, Ca<=1, Na<=1.2, Si<=0.5) [RHS<=0.9]` | #7640, #7727, #7732, #7741 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7647, #7656, #7670, #7681, #7719, #7729, #7731 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7650 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #7649, #7703, #7704, #7705 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7651 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #7725 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7663 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Type<=0) [RHS<=0.9]` | #7664, #7691, #7720 | sbilanciata × 3 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7697 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7669 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #7711 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7722 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #7730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7724 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7759 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8142 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #7760, #7761, #7762, #7784, #7787, #7800, #7829, #7888, #7893, #7935, #7957, #7958, #7969, #7971, #7996 | condizione ridondante × 15 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7763, #7981, #8030, #8099 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #8079 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #7764 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8124 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #7765, #7943, #8078 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7798 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #7766, #7880, #7881, #7894, #7933, #7934, #7960, #7966, #8000, #8003, #8072, #8073 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7767, #7789, #7869, #7870, #7871, #7874, #7890, #8004, #8026, #8027, #8033, #8090 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7768 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #7873 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7769 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #7972 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7771 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #7931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8065 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #7772, #7812, #7840, #7843, #7850, #7912, #7915, #7918, #7985, #8045, #8091, #8131 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #7773 `K <- (Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.8]` | #7781, #7844, #7987, #7989, #8044, #8115, #8116 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7774 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0.9) [RHS<=0.8]` | #7920, #8062, #8063, #8092, #8093, #8098 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7776 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #8023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7777 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #8038, #8137 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7876 `K <- (Ca<=0, ID<=12, Si<=1) [RHS<=0.8]` | #7778, #7877, #7927, #7940, #7941, #8054, #8064, #8112, #8127, #8130, #8132, #8154 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #8118 `K <- (Ca<=1, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.8]` | #7779, #8134 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7780, #7865, #7904, #7929 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7906 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #7782, #7836, #7908, #8028, #8039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7783 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #8082, #8087 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7954 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Type<=3) [RHS<=0.8]` | #7785, #7792, #7955, #8083 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7892 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.5, Type<=4) [RHS<=0.8]` | #7786, #7959, #7974, #8006 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #7788, #8074, #8111 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7830 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=1.2, Type<=5) [RHS<=0.8]` | #7790, #7889, #7900 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7791, #7794, #7795, #8080, #8109 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7956 `K <- (Al<=0, Ca<=1, Na<=1.2, Type<=4) [RHS<=0.8]` | #7793 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7824 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #7828, #7967, #7975, #7978, #7994, #8001 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8037 `K <- (Al<=0.8, Ba<=0, ID<=4, Si<=1.2) [RHS<=0.8]` | #7802, #8150 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7803 `K <- (Al<=1.2, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7916, #7982 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7856 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7805, #7860, #7905, #8035 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8121 `K <- (Al<=0.5, Ca<=1, Mg<=0.5, Na<=1) [RHS<=0.8]` | #7807, #7810, #8120 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8022 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7808, #7886, #7898, #7993, #8069, #8070 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7809, #7882, #7887, #7895, #7961, #8014 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7845 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #7811, #7988, #7990 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7817 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #8041, #8086 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7818 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #8101 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7819 `K <- (Al<=0, Ca<=1, Si<=1.2) [RHS<=0.8]` | #7858 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8075 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #7820, #7821, #7835, #7995 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #8139 `K <- (Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.8]` | #7822, #8136 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8135 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7825, #7827, #7992, #8024 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7826, #7963, #8008, #8015, #8122 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8138 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #7831, #7832, #7833, #7875 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7837 `K <- (Ba<=1, Ca<=1, ID<=12, Si<=0.9) [RHS<=0.8]` | #8119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7841 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #7839, #7847, #7853, #8095, #8096 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7944, #8050, #8060, #8061 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7849 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #7991 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8157 `K <- (Ca<=1, ID<=7, Na<=1.2) [RHS<=0.8]` | #7852, #7879, #8055, #8114, #8158 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7950 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #7854, #7965, #7968, #8007, #8009, #8040 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7902, #7910, #7911 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7859 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #8110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7939 `K <- (Al<=0.4, Ca<=1, ID<=12, Si<=1.1) [RHS<=0.8]` | #7861, #7862, #7928, #7937, #8043, #8133 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7864 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #8094 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8021 `K <- (Ca<=1, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #7885, #8067 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8005 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #7891, #7970, #8011 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8010 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=0.2, Na<=1.1) [RHS<=0.8]` | #7896, #8012 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7897 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.1, Type<=1) [RHS<=0.8]` | #7899, #7962, #7977, #8068, #8071 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7909 `K <- (Ba<=1, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7901, #7907, #8032, #8081 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7903 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #8059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8051 `K <- (Al<=1.2, Ba<=0, Ca<=2, ID<=12, Na<=0.8) [RHS<=0.8]` | #7913, #7914, #7919, #7986, #8046, #8049, #8097 | sbilanciata × 7 |
| RHS=K, soglia 0.8 | #7923 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7925 `K <- (Al<=0.2, Ca<=1, ID<=12, Na<=1.1) [RHS<=0.8]` | #8048 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938, #8126 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7945 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #7984 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8084 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #7946, #7953, #8077, #8102 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7947 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #7980 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #7964, #8002, #8017, #8104, #8105, #8143, #8144 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #8147 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7973, #8146 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7979 `K <- (Ba<=0, Ca<=3, Mg<=0.3, Na<=0.8, Si<=1.2) [RHS<=0.8]` | #7976, #8016 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7999 `K <- (Al<=1.1, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #8013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8042, #8076, #8107, #8108, #8140 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #8047 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8057 `K <- (Al<=1, Ca<=0, ID<=3) [RHS<=0.8]` | #8117 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8106 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Si<=1.2, Type<=2) [RHS<=0.8]` | #8145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8619 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #8159, #8279, #8513, #8631 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8160 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #8234, #8304, #8383, #8556 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8235 `K <- (Ba<=0, Fe<=0, ID<=6, Mg<=1.2, Si<=0.8) [RHS<=0.7]` | #8161, #8381, #8557 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8391 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #8162, #8236, #8301, #8303, #8310, #8382, #8385, #8388, #8392, #8396, #8472, #8655 | condizione ridondante × 9; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8169 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.2) [RHS<=0.7]` | #8163, #8555, #8558 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8164 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=12, Si<=0.4) [RHS<=0.7]` | #8440 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8165, #8167, #8574 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8200 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.2) [RHS<=0.7]` | #8166, #8442 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8198 `K <- (Ca<=0, Fe<=0, ID<=6, Si<=1.2) [RHS<=0.7]` | #8168, #8171, #8172, #8173, #8201, #8202, #8218, #8305, #8306, #8390 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8176, #8177, #8346, #8452, #8469, #8476, #8659 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8357 `K <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8178, #8347, #8468, #8561, #8660 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8179 `K <- (Al<=0.5, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8180, #8370, #8373, #8424 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8439 `K <- (Ba<=0, Ca<=2, ID<=3, Type<=0) [RHS<=0.7]` | #8182, #8263, #8294, #8406, #8479 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8190, #8459, #8460, #8618, #8658 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8184 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #8192, #8239, #8360, #8667, #8733 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8438 `K <- (Ba<=0, Ca<=1, ID<=4, Type<=0) [RHS<=0.7]` | #8185, #8211, #8224, #8225, #8240, #8264, #8296, #8299, #8407, #8431, #8455, #8475, #8495, #8520, #8564, #8612, #8617, #8669, #8713, #8735 | condizione ridondante × 15; sbilanciata × 5 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8186, #8593 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8461 `K <- (Ba<=0, ID<=12, Mg<=0.2, Na<=1.1, Si<=0.8) [RHS<=0.7]` | #8187, #8189, #8213 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8188 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=0.7]` | #8624, #8625 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8467 `K <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8191, #8197, #8238, #8367, #8661 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8217, #8281, #8282, #8597, #8600, #8604 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8645 `K <- (Al<=0.2, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8194, #8229, #8584, #8636 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8196, #8368, #8371, #8372, #8398, #8401, #8423, #8425, #8444, #8539, #8547, #8572, #8598, #8720, #8767, #8768 | condizione ridondante × 16 |
| RHS=K, soglia 0.7 | #8696 `K <- (Ca<=1, ID<=4, Si<=1.2, Type<=0) [RHS<=0.7]` | #8203, #8416, #8664, #8719 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8622 `K <- (Al<=0.4, Ca<=0, ID<=6) [RHS<=0.7]` | #8204, #8205, #8206, #8207, #8208, #8262, #8288, #8300, #8334, #8341, #8342, #8343, #8351, #8352, #8413, #8414, #8437, #8489, #8504, #8516, #8521, #8611, #8666, #8693, #8695, #8714, #8730, #8731, #8732, #8750, #8759 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8292 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #8209, #8362, #8518, #8563, #8566, #8567 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8210, #8562 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8290 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #8212 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8297 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.7) [RHS<=0.7]` | #8214, #8265, #8494, #8499, #8728 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8512 `K <- (Ca<=2, Mg<=1.2, Si<=0) [RHS<=0.7]` | #8215, #8259, #8483, #8536, #8653, #8715 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8216, #8277, #8285, #8349, #8484, #8533, #8601, #8634, #8662, #8737, #8766 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #8220 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #8404, #8428, #8635, #8637, #8642, #8650, #8691, #8711, #8712 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8222, #8474, #8492, #8493, #8753 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8751 `K <- (Ba<=0, ID<=2, Na<=1.1, Si<=1.2) [RHS<=0.7]` | #8223, #8298, #8458, #8565 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8592 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #8226, #8227 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228, #8233 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8326 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8232 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8237 `K <- (Ba<=0, Ca<=0, Na<=0.5, Type<=0) [RHS<=0.7]` | #8280, #8283, #8528, #8579, #8580, #8583, #8761 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8701 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.2) [RHS<=0.7]` | #8241, #8704 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8242 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #8702, #8707 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8703 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=1) [RHS<=0.7]` | #8243, #8628, #8629 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8244 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #8630, #8708 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8245 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #8271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8246 `K <- (Al<=0.8, Si<=0, Type<=0) [RHS<=0.7]` | #8307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8742 `K <- (Ca<=0, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8247, #8312, #8313 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8248 `K <- (Ca<=1, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8254, #8450, #8639, #8709 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8255, #8522, #8748 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8449 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8250, #8256, #8749 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8744 `K <- (Ca<=0, Na<=0.5, Si<=1.1) [RHS<=0.7]` | #8251, #8317, #8448, #8510, #8638 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8258, #8697, #8698, #8746, #8747 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8253, #8325, #8640, #8673, #8710, #8769 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8621 `K <- (Al<=1, Ca<=1, ID<=1) [RHS<=0.7]` | #8260, #8387, #8408, #8626, #8758 | sbilanciata × 5 |
| RHS=K, soglia 0.7 | #8266 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #8319, #8378 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311, #8689 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8268 `K <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0.7]` | #8320, #8323, #8527 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8269 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #8726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8544 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.8) [RHS<=0.7]` | #8272, #8302, #8523, #8543, #8550, #8573, #8602, #8607 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8531 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8273, #8481, #8485, #8524, #8541, #8546, #8551, #8552, #8553 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8286 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8274, #8596, #8632 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8284 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #8275, #8276, #8599 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8641 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8278, #8411, #8421, #8435, #8488, #8699, #8700 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8293 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8503, #8623 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8363, #8364, #8365, #8517 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8384, #8394, #8395 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8389 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2) [RHS<=0.7]` | #8309, #8393 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8684 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8314, #8369, #8374, #8633, #8644, #8765 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8315 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8375, #8545, #8554 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8741 `K <- (Ca<=0, Na<=0.4, Si<=1.2) [RHS<=0.7]` | #8316 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8688 `K <- (Al<=0, Ba<=2, Ca<=1, Si<=1.2) [RHS<=0.7]` | #8318, #8643 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8606 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #8321, #8676, #8677, #8740, #8745, #8764 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8608 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #8322, #8721, #8722 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8535 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8324, #8445, #8540, #8548 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8739 `K <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8328, #8379, #8405, #8591 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8436 `K <- (Ba<=1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329, #8402, #8403 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8354 `K <- (Ca<=1, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8335, #8356, #8415, #8663 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8694 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #8336, #8355, #8665, #8718 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8729 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8337, #8338, #8340, #8514 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8339 `K <- (Al<=0.1, Ca<=1, ID<=12, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8366, #8515, #8615 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8345 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8464 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8361, #8657 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8376 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #8670 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8427 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8409, #8426, #8675 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8429 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #8410 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8418 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #8417, #8560 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8419 `K <- (Al<=0, Ba<=0, Mg<=1.2) [RHS<=0.7]` | #8610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8537 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #8422, #8671, #8672 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8430 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8674 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8434 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #8681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8760 `K <- (Ca<=0, Fe<=0, ID<=6, Na<=1.2) [RHS<=0.7]` | #8441, #8443, #8571 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8446 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8595, #8646, #8685 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8447 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8647, #8686 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8451 `K <- (Al<=0.8, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8456 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8457 `K <- (Ba<=0, ID<=6, Mg<=0.7, Na<=1.2, Si<=0.4) [RHS<=0.7]` | #8462, #8585 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8463 `K <- (Ba<=0, ID<=5, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8480 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #8526 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8486 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #8482, #8525, #8542, #8586, #8588 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8490 `K <- (Al<=0.2, Ca<=0, ID<=12, Na<=1.2) [RHS<=0.7]` | #8491, #8506, #8519, #8577, #8717 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8496 `K <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8505 `K <- (Al<=0.2, Ca<=1, ID<=12, Si<=0.5) [RHS<=0.7]` | #8508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8725 `K <- (Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #8511, #8723 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8532 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8587, #8590, #8679 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8534 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8614 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=11, Na<=0.6) [RHS<=0.7]` | #8616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8620 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #8727 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8648 `K <- (Al<=0.5, Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #8687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8762 `K <- (Al<=0.2, Na<=0.8, Si<=0) [RHS<=0.7]` | #8652 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8668 `K <- (Ba<=0, Ca<=2, ID<=6, Si<=0.8, Type<=0) [RHS<=0.7]` | #8734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8724 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #8692 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8705 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #8706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9104 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8770 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9658 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9275, #9318, #9319, #9529 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8895, #9692 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872, #9487 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #8911, #8912, #8923, #8937, #8961, #8964, #8970, #9043, #9173, #9184, #9267, #9276, #9280, #9290, #9339, #9405, #9417, #9448, #9567, #9571, #9573, #9574, #9617, #9619, #9655, #9663, #9670, #9672, #9682 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #8778 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9139, #9337, #9631 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8779 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #9037, #9128 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9045, #9108, #9429, #9665 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8781 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9040, #9683 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8782 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #9297, #9351 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8785 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9029, #9300, #9537 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9094 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8786, #9065, #9225, #9518 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9088 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8787, #9364 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9255 `K <- (Al<=0.5, ID<=4, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8793, #9056 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9057 `K <- (Al<=0.2, Ca<=2, ID<=12, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8794, #8900 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9058 `K <- (Al<=0.4, Ca<=2, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8795, #8901, #9012 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9366 `K <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8796, #8798, #9223, #9365 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #8818 `K <- (Ba<=0, ID<=12, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #8799, #9218, #9369 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9063 `K <- (Al<=0.5, Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8800, #8803, #8902, #9367 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8801, #8903, #9064, #9164 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8802 `K <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8862 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8804, #8928, #9544, #9546 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8927 `K <- (Al<=1.1, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #8805, #8933, #9545 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9452 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #8806, #8972, #8974, #9402, #9408, #9409, #9587 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #9407 `K <- (Al<=0, Ca<=1, Mg<=1.2, Type<=3) [RHS<=0.6]` | #8807, #8837, #9589 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8808 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9590 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8809, #8877, #8881, #9036, #9101, #9168 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8810 `K <- (Al<=0, Ba<=0, Mg<=1.2, Na<=0.5) [RHS<=0.6]` | #8873, #8874, #9100 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9657 `K <- (Ca<=1, Na<=0, Si<=1.2) [RHS<=0.6]` | #8811, #8882, #8885, #9099, #9395, #9511, #9535, #9536 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313, #9594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9397 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8813, #8886, #9273 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8820 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8814, #8824, #8938, #9390, #9457, #9559 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8815 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8834, #8835, #9202, #9214 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8947 `K <- (Ba<=0, ID<=11, Si<=0) [RHS<=0.6]` | #8816, #8985, #8986, #9112, #9230, #9431, #9445, #9684 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #8861, #9213, #9519 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8994 `K <- (Al<=1.2, Ba<=0, ID<=1, Mg<=0.4) [RHS<=0.6]` | #8819, #8898, #8940, #9007, #9456 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9261 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #8821, #9697 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8950 `K <- (Ba<=1, ID<=7, Si<=0) [RHS<=0.6]` | #8822, #9446, #9599 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #8823, #9115, #9447, #9585 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9204 `K <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=0.6]` | #8825, #8827, #8860, #9206, #9401 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8826 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9374 `K <- (Al<=0.8, Ba<=0, ID<=8, Mg<=0.2, Na<=1.1) [RHS<=0.6]` | #8828, #8857, #8859, #9203, #9371, #9372, #9383, #9398, #9400, #9560 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8829 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.1, Si<=1.2) [RHS<=0.6]` | #8858, #8992, #9205, #9399 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9379 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Na<=1.1) [RHS<=0.6]` | #8830, #9212 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9380 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.4, Na<=1.1) [RHS<=0.6]` | #8831, #8832, #9378 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8995 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #8833, #9209, #9210, #9514 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8998 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #8836, #9000, #9296, #9370, #9373, #9381, #9384, #9466, #9520, #9600 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8955, #8957, #9119, #9120, #9122, #9434, #9437, #9481, #9485, #9523, #9525, #9527 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #9124, #9125, #9310, #9393, #9411, #9442, #9593 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8841 `K <- (Ca<=0, Fe<=0, ID<=5, Si<=1.2) [RHS<=0.6]` | #8868, #9021, #9022, #9116, #9464 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8842 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #8883, #9707 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9476 `K <- (Al<=0.4, Ca<=0, ID<=5) [RHS<=0.6]` | #8843, #8844, #8848, #8851, #8852, #8855, #8941, #8942, #8993, #9151, #9238, #9242, #9295, #9461, #9541, #9564, #9565, #9576, #9603, #9604, #9611, #9701 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9477 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #8845, #9577, #9605 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9578 `K <- (Ca<=1, ID<=4, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8846, #8847, #8849, #9084, #9161, #9566 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9080 `K <- (Ca<=1, ID<=3, Na<=0.8, Si<=1.2) [RHS<=0.6]` | #8850, #9228, #9614 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8853 `K <- (Ca<=1, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8854 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #9388 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8987 `K <- (Al<=0.5, ID<=3, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #8856, #9091, #9250 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8863 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #9191, #9526 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8908 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #8864, #8865, #8960, #8980, #8981, #9136, #9186, #9413, #9418, #9419, #9420, #9421, #9426, #9443, #9488, #9489, #9490, #9491, #9492, #9497, #9498, #9499, #9501, #9572, #9597, #9623 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9435 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #8958 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9392 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #8869, #8870 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9689 `K <- (Ba<=0, ID<=5, Na<=1.1, Si<=0.2) [RHS<=0.6]` | #8871, #9232 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8875 `K <- (Al<=0, Ba<=1, Ca<=1, Na<=1.2, Type<=0) [RHS<=0.6]` | #8878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8880 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.3, Type<=4) [RHS<=0.6]` | #8876, #9103 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9041 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #8879, #9102 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8884 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #8953, #8979, #9181, #9298 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8887 `K <- (Ba<=0, Ca<=3, Mg<=0.6, Na<=0) [RHS<=0.6]` | #9269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9137 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #8888, #9003 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9004 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #8889, #9474 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #8890, #8891, #9200, #9385 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8892 `K <- (Al<=1.2, Ba<=0, ID<=12, Na<=0) [RHS<=0.6]` | #8920, #9005, #9081, #9087, #9239, #9262, #9669, #9691, #9696 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=K, soglia 0.6 | #8893 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #9006, #9386, #9690 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9020 `K <- (Al<=0.1, ID<=4, Na<=0.4, Type<=0) [RHS<=0.6]` | #8896, #8990, #9059, #9243, #9257 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9025 `K <- (Ba<=1, ID<=2, Na<=0.1) [RHS<=0.6]` | #8899, #9008 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8905 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #9345, #9512 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8906 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #8954, #9568, #9570, #9615 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8907 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #9127, #9182, #9188, #9425, #9495, #9622, #9624 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #8909 `K <- (Ca<=0, Mg<=0.4, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #8910, #8936, #9412 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8913 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #9266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8914 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #9547, #9639 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9287 `K <- (Ca<=1, Mg<=1.2, Si<=0) [RHS<=0.6]` | #8915, #9598 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #8916, #9305, #9307, #9316, #9394 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #8935, #9548, #9638 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #8918 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8919, #9038, #9131, #9177, #9503, #9538 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9281 `K <- (Ba<=1, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #8921, #9333, #9650, #9664, #9666 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9147, #9555 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8924 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9557 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8925 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #9353, #9354, #9486 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9630 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Na<=1.2, Si<=0.4) [RHS<=0.6]` | #8926, #9299, #9444 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8929 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #9633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9018 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #8930, #9303, #9441 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8932 `K <- (Al<=1.1, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #8931, #9556 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #8934, #9637 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9687 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.2) [RHS<=0.6]` | #8939, #9207, #9208, #9222, #9389, #9454, #9455, #9458, #9563 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9480 `K <- (Al<=0.5, Ca<=0, ID<=3) [RHS<=0.6]` | #8943, #9077, #9190, #9294, #9403, #9463, #9575, #9584, #9606 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #8948 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #9113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #9114, #9433 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317, #9323 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9118 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #8956, #8973, #9117, #9438, #9482, #9483, #9484, #9524 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959, #9067 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9506 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #8962, #9150, #9176, #9179, #9265, #9534, #9551, #9554 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8963, #8968, #8983, #9072, #9552 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9647 `K <- (Al<=0.5, Ca<=3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #8965, #9329, #9645 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9268 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #8967, #9019, #9311, #9312, #9314, #9348, #9350, #9450 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #9659 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #8969, #9189 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9550 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #8971, #9142, #9145, #9146, #9170, #9172 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8976 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #8977, #9033, #9039, #9277, #9282, #9406, #9502, #9558, #9569, #9618, #9656, #9671, #9676, #9677 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9175, #9415, #9422, #9430 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9183 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9134, #9424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8988 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.2) [RHS<=0.6]` | #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8997 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4) [RHS<=0.6]` | #9609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9002 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #9562 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9152 `K <- (Al<=1.1, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #9009, #9011, #9285, #9355, #9629 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9153 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #9010, #9162, #9286, #9357 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9013 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #9110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9049 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #9014, #9508 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9015 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9632 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #9016, #9301, #9304, #9306, #9634, #9635, #9636 | sbilanciata × 7 |
| RHS=K, soglia 0.6 | #9439 `K <- (Al<=0.7, Ba<=0, Mg<=0.1, Si<=1, Type<=3) [RHS<=0.6]` | #9017, #9302 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9023 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #9109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9031 `K <- (Al<=0.1, Ca<=0, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #9341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9292 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #9032, #9588 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #9069 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132, #9675 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9335, #9540, #9652 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9047 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9579 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9050, #9075, #9159, #9359, #9625 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9054, #9211, #9361, #9382, #9468, #9515, #9626 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #9052 `K <- (Al<=0.7, Ca<=1, ID<=6, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #9360, #9362 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9076 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #9053, #9542, #9581 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9055 `K <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #9471, #9473 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9060 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9061, #9247, #9686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9667 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9068, #9640 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9073 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9517 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9086 `K <- (Ca<=2, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9700 `K <- (Ba<=1, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9089, #9263 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9093 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9259, #9685 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9095 `K <- (Ca<=2, ID<=1, Na<=0.8, Si<=0.2) [RHS<=0.6]` | #9699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9376 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9097, #9215, #9469 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9105 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9171 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9106, #9140, #9322, #9528 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9510 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #9107, #9416 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9123, #9308, #9309, #9440, #9592 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9178 `K <- (Al<=0.4, Ca<=2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=0.6]` | #9141 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9143, #9169, #9530, #9549, #9553 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9651 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9144, #9148, #9149, #9531, #9532, #9533 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9155 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #9154, #9356, #9358 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9582 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #9156, #9157, #9158, #9160, #9561, #9608, #9627, #9628 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9165 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #9451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9187 `K <- (Ba<=1, Na<=0, Si<=0.5, Type<=0) [RHS<=0.6]` | #9334, #9387, #9504 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9192 `K <- (Al<=0, Ca<=1, Mg<=1.1, Si<=0.1) [RHS<=0.6]` | #9427 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9193 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #9340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9194 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9195 `K <- (Al<=0.2, Ca<=2, Mg<=1, Si<=0) [RHS<=0.6]` | #9496, #9662 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9196 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #9197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9216 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9219 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9220 `K <- (Ba<=1, ID<=3, Mg<=0, Na<=0.4, Si<=1.2) [RHS<=0.6]` | #9460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9479 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #9227, #9240, #9241, #9244, #9293, #9462 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9233 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #9688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9235 `K <- (Ba<=1, ID<=5, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.6]` | #9245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9703 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #9237 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9254 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #9459, #9693 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9256 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9327, #9332, #9641 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9678 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9284, #9681 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9320 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9325 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9326 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9330, #9644, #9648 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9338 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #9436 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9347 `K <- (Ba<=0, Ca<=6, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #9349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9375 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9396 `K <- (Ca<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9539 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9423, #9428 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9465 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=5, Na<=0.6) [RHS<=0.6]` | #9467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9478 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #9601, #9607 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9494 `K <- (Al<=0, Ca<=1, Si<=1.2, Type<=3) [RHS<=0.6]` | #9493, #9543, #9668 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9509 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #9513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9522 `K <- (Ba<=0, Ca<=2, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #9621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9679 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9649 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9733, #9751, #9757, #9768, #9801, #9808 | condizione ridondante × 6 |
| RHS=K, soglia 0.5 | #9717 `K <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #9746, #9815, #9838, #9842, #9909 | sbilanciata × 5 |
| RHS=K, soglia 0.5 | #9960 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9719 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9737 `K <- (Ca<=1, ID<=8, Mg<=1.2, Na<=0) [RHS<=0.5]` | #9720, #9833, #9855, #9859, #9948, #9961 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9721 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9745, #9754, #9900, #9905 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #9928 `K <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9722, #9844, #9850 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9723 `K <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9724 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #9782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9725 `K <- (Al<=0.3, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9741, #9742, #9777, #9780, #9879, #9920, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9728 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #9915 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9730 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #9790, #9791, #9794, #9827, #9895, #9921, #9923, #9942 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9731 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #9826, #9888, #9894 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9738 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9744, #9807, #9899 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9856 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9755, #9834, #9912 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9769 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #9962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9944 `K <- (Al<=0.1, Ca<=4, ID<=4, Na<=0.3) [RHS<=0.5]` | #9770, #9803, #9820, #9963 | sbilanciata × 4 |
| RHS=K, soglia 0.5 | #9930 `K <- (Ba<=0, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9772, #9902 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9773 `K <- (Al<=0, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.5]` | #9785, #9787, #9788, #9816, #9817, #9824, #9825, #9837, #9839, #9949, #9950, #9951, #9974, #9975 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9917, #9941 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9786 `K <- (Al<=0.1, Ba<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=0.5]` | #9864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9792 `K <- (Ba<=0, Na<=0, Si<=0.1) [RHS<=0.5]` | #9868, #9896 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9969 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #9811, #9832, #9848, #9849, #9927, #9953, #9954 | condizione ridondante × 7 |
| RHS=K, soglia 0.5 | #9818 `K <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=0.5]` | #9878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9819 `K <- (Al<=0.9, Ca<=0, ID<=1) [RHS<=0.5]` | #9861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9828 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #9866, #9887 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9964 `K <- (Al<=0.1, ID<=8, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #9840, #9913 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9858 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #9843, #9924, #9931, #9935, #9959 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #9851 `K <- (Ca<=2, ID<=12, Na<=0.3, Si<=0) [RHS<=0.5]` | #9860, #9903, #9904, #9929, #9933, #9957, #9967, #9968 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9916 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #9886 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9925 `K <- (Al<=0.7, ID<=12, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #9936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #9977 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #10052 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10059 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #9981, #9986, #9990, #10088 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #9984 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #10106, #10116, #10142 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10023 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #10094, #10164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10165 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.4]` | #10034 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10066 `K <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0, Si<=0.7, Type<=0) [RHS<=0.4]` | #10120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10069 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #10168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10072 `K <- (Ca<=0, Na<=0, Si<=0.3, Type<=0) [RHS<=0.4]` | #10073, #10076, #10110, #10127 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.4 | #10075 `K <- (Al<=0, Ca<=2, Na<=0.2, Si<=0.1) [RHS<=0.4]` | #10111, #10150 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10149 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #10080, #10081 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #10093 `K <- (Al<=0.4, Ca<=1, ID<=5, Na<=0, Si<=1.2) [RHS<=0.4]` | #10137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10167 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #10100 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10179 `K <- (Al<=0, ID<=3, Na<=0.5) [RHS<=0.3]` | #10219, #10234, #10248, #10307, #10325 | condizione ridondante × 5 |
| RHS=K, soglia 0.3 | #10183 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #10185, #10186, #10187, #10192, #10211, #10298 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.3 | #10283 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #10204, #10268, #10269, #10270, #10278 | condizione ridondante × 5 |
| RHS=K, soglia 0.3 | #10205 `K <- (Al<=0, Ba<=0, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #10206, #10227, #10276 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #10240 `K <- (Al<=0, ID<=4, Mg<=1.2, Na<=0.5) [RHS<=0.3]` | #10253, #10321 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10251 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #10310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10327 `K <- (Al<=0.1, ID<=4, Na<=0) [RHS<=0.2]` | #10330, #10350, #10362, #10363, #10404, #10413, #10464, #10465, #10533, #10552, #10553, #10561, #10566 | condizione ridondante × 13 |
| RHS=K, soglia 0.2 | #10431 `K <- (Al<=0, ID<=6, Mg<=0.8, Na<=0.4) [RHS<=0.2]` | #10347, #10348, #10432, #10556 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10445 `K <- (Al<=0.4, Ca<=0, Na<=0, Si<=0.1) [RHS<=0.2]` | #10448, #10467, #10491 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 11 | #10750 `Ca <- (Fe<=12) [RHS<=11]` | #10748, #10749, #10751, #10752 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10754 `Ca <- (Al<=0.7) [RHS<=10]` | #10758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10763, #10767, #10768, #10770 | condizione ridondante × 4 |
| RHS=Ca, soglia 8 | #10788 `Ca <- (Al<=1, Na<=1.2) [RHS<=8]` | #10774, #10778 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10783 `Ca <- (Al<=0.9, Si<=1.2) [RHS<=8]` | #10776 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10780 `Ca <- (Si<=1.2, Type<=2) [RHS<=8]` | #10782 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10781 `Ca <- (Na<=1.2, Type<=2) [RHS<=8]` | #10787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10791 `Ca <- (Al<=0.6, Mg<=1.2) [RHS<=8]` | #10792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10793 `Ca <- (Al<=0.6, ID<=12, Na<=0.7) [RHS<=7]` | #10840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10795 `Ca <- (Al<=0.8, Na<=1.2, Si<=1.2) [RHS<=7]` | #10830, #10843, #10844, #10863 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10796 `Ca <- (Al<=1.2, Mg<=1.2, Na<=1.2) [RHS<=7]` | #10800, #10824, #10851, #10852 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10828 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #10798, #10826, #10827, #10829, #10864 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10799 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #10833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10808 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #10803, #10806 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10846 `Ca <- (ID<=5) [RHS<=7]` | #10811 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10816 `Ca <- (Al<=0.8, Na<=0.3, Type<=0) [RHS<=7]` | #10817 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10819 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #10820, #10822 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10831 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #10855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10845 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10838 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10848 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #10849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10850 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #10861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10905, #10958 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10867 `Ca <- (Al<=0.8, Na<=1.2, Si<=0.5) [RHS<=6]` | #10932, #10956, #10965, #11004 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10975, #11006 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10942 `Ca <- (Al<=0.2, Mg<=1.2, Type<=4) [RHS<=6]` | #10872, #10906 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10913 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #10873 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10874 `Ca <- (Al<=1, K<=0.3, Si<=0.1) [RHS<=6]` | #10875, #10931 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10876 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #10895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10877 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #10879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10921 `Ca <- (Ba<=1, Na<=1, Si<=0.2) [RHS<=6]` | #10878, #10901, #10933, #11008 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #10881, #11001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10882, #10900, #10923, #10940, #10984, #11000 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10964 `Ca <- (Al<=1.2, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=6]` | #10883, #10884, #10935, #10943, #10966, #10986 | sbilanciata × 6 |
| RHS=Ca, soglia 6 | #10885 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #10903, #10960 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #10973 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #10886, #10887, #10888, #10889, #10890, #10892, #10936, #10972, #10977 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10963 `Ca <- (Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=6]` | #10891, #10915, #10952, #10953, #10976, #11007 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10982 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=1.2) [RHS<=6]` | #10897 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10898 `Ca <- (K<=0.5, Na<=1.2, Si<=1.2, Type<=0) [RHS<=6]` | #10992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10899 `Ca <- (ID<=4, Na<=1.2) [RHS<=6]` | #10909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10916, #10934, #10938, #10941, #10950, #10981 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10920 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #10946 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10944 `Ca <- (Al<=1.2, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #10945, #10980 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10948 `Ca <- (Al<=0.8, Ba<=0, Na<=1.2, Si<=1.1) [RHS<=6]` | #10947, #10979 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10951, #10954, #10955 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10968 `Ca <- (Al<=0.2, Ba<=2, K<=0.8, Si<=1.1) [RHS<=6]` | #10991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10974 `Ca <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=6]` | #10969, #10998 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10970 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #10971, #10996, #10997 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11010 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #11098, #11102, #11251 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11011 `Ca <- (Al<=1.2, ID<=4, Na<=0.4) [RHS<=5]` | #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11258 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #11012, #11260 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11013, #11141, #11158, #11283 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11257 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #11014 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11031 `Ca <- (Al<=1, Mg<=1.2, Na<=0.3) [RHS<=5]` | #11018, #11166 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11022 `Ca <- (Al<=0.7, Na<=1.2, Si<=0) [RHS<=5]` | #11026, #11040, #11054, #11104, #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 5 | #11115 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #11024 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11242 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #11025, #11078, #11097, #11203 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11028, #11130 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11289 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #11029, #11056, #11195, #11227, #11228 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11239 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2) [RHS<=5]` | #11032, #11177 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11285 `Ca <- (Al<=1, K<=1, Mg<=1.2, Type<=2) [RHS<=5]` | #11033, #11034, #11286, #11287 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11045 `Ca <- (Mg<=1.2, Si<=1.2, Type<=1) [RHS<=5]` | #11036, #11051, #11052, #11095, #11144, #11152, #11178, #11220, #11222 | condizione ridondante × 9 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11109, #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11039 `Ca <- (Al<=0.2, K<=1.2, Si<=0) [RHS<=5]` | #11079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11042 `Ca <- (Al<=0.4, K<=0.5, Si<=0) [RHS<=5]` | #11043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11044 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #11076, #11154 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11143 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #11046, #11151, #11179, #11215, #11216, #11264 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11211 `Ca <- (Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=5]` | #11047, #11067, #11199 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11048 `Ca <- (ID<=12, K<=0.5, Si<=0.2) [RHS<=5]` | #11275, #11279 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11049 `Ca <- (ID<=12, K<=0.4, Si<=0.3) [RHS<=5]` | #11127 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11108 `Ca <- (ID<=12, K<=0.1) [RHS<=5]` | #11050, #11137 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11057 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #11191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11231 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #11058, #11065, #11292 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11059 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #11077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11060 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #11190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11062 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #11192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11064 `Ca <- (Al<=0.4, K<=1.2, Na<=0.3, Si<=1.2) [RHS<=5]` | #11197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11066 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #11198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11068, #11070, #11073, #11074, #11113, #11201, #11212, #11230, #11234, #11268, #11284 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 5 | #11224 `Ca <- (K<=1.2, Na<=0.6, Si<=0.2) [RHS<=5]` | #11069, #11200, #11290 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11236 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #11071, #11072, #11075, #11161, #11233, #11235 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11112 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Si<=0.6) [RHS<=5]` | #11080 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11081 `Ca <- (K<=0.5, Na<=1.2, Si<=0, Type<=0) [RHS<=5]` | #11196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11084 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #11085, #11122 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11261 `Ca <- (Al<=0.1, ID<=12, K<=0.3) [RHS<=5]` | #11086 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11172, #11173, #11274 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11099 `Ca <- (Al<=0.1, Na<=0.3, Type<=0) [RHS<=5]` | #11090 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11091 `Ca <- (Al<=0.5, K<=0.1, Na<=1.1, Type<=0) [RHS<=5]` | #11121 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11092, #11194, #11246, #11249 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11094, #11145, #11147, #11171, #11175, #11240, #11267 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11100 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #11269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11139 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11259 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11118 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #11111, #11213, #11225, #11291 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11119 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=1.2) [RHS<=5]` | #11271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11124 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #11129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11125 `Ca <- (Al<=0.2, ID<=12, Si<=0.6) [RHS<=5]` | #11277 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11126 `Ca <- (Al<=0.4, ID<=12, Si<=0.5) [RHS<=5]` | #11165, #11253 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11188, #11189 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11133 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #11184 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11140 `Ca <- (ID<=10, K<=1.1, Mg<=0.9) [RHS<=5]` | #11136, #11138, #11217, #11265 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11263 `Ca <- (Al<=1.2, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11146, #11150, #11202, #11219, #11223, #11266 | sbilanciata × 6 |
| RHS=Ca, soglia 5 | #11159 `Ca <- (ID<=12, K<=0.4, Na<=0.2) [RHS<=5]` | #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11162 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #11163, #11164, #11169, #11176 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11167 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #11170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11168 `Ca <- (Al<=1.2, ID<=12, Mg<=1.2, Type<=0) [RHS<=5]` | #11270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11182 `Ca <- (Al<=0.4, Ba<=0, Na<=0.9, Si<=0.7) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11250 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #11243 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11244 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11272 `Ca <- (Al<=0.4, ID<=9, Na<=0.7, Si<=1.2) [RHS<=5]` | #11276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11447 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=4]` | #11293, #11310, #11324, #11352, #11380, #11383, #11386, #11413, #11444, #11446, #11449, #11468, #11473, #11474, #11482, #11483, #11496, #11510, #11512, #11514, #11544, #11595, #11597 | condizione ridondante × 13; sbilanciata × 10 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11409 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #11296, #11321, #11363, #11472, #11518, #11519, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11298, #11407, #11412, #11509, #11523, #11602 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11300 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #11307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11410 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #11302, #11520, #11605 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11306 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=4]` | #11470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11484 `Ca <- (K<=0.8, Mg<=0.7, Si<=1.2, Type<=4) [RHS<=4]` | #11308, #11594 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11315 `Ca <- (Mg<=1.2, Si<=0.5, Type<=1) [RHS<=4]` | #11309, #11311, #11338, #11381, #11382, #11450, #11451, #11469, #11485, #11513, #11528, #11552, #11555, #11596 | condizione ridondante × 14 |
| RHS=Ca, soglia 4 | #11313 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #11542 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11314 `Ca <- (ID<=2, K<=0.3, Si<=1.2) [RHS<=4]` | #11539 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11316 `Ca <- (Mg<=1.2, Si<=1.2, Type<=0) [RHS<=4]` | #11354, #11359 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11317 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #11339, #11411, #11445, #11517, #11522, #11529, #11553, #11554 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11318 `Ca <- (Ba<=2, Mg<=1.2, Na<=0.3, Type<=2) [RHS<=4]` | #11325, #11586 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11497 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11332 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11323, #11334, #11385, #11414 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11590 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #11326, #11400 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11390 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=4]` | #11327, #11329, #11593 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11336 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #11328 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11330 `Ca <- (Al<=0.9, Ba<=2, Mg<=1.2, Si<=0.7) [RHS<=4]` | #11335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11331 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #11333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11337 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #11379, #11384, #11387 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11341 `Ca <- (Al<=0.1, K<=0.2, Na<=1.2, Si<=0.2) [RHS<=4]` | #11346, #11416, #11499 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11344 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11502 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #11345, #11415, #11423 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11489 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #11347 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11559 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.2) [RHS<=4]` | #11351 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11357 `Ca <- (K<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11353, #11426, #11427, #11428 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11521 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #11355 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11422, #11527 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11362, #11424 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11364 `Ca <- (Al<=0.1, ID<=11, K<=1.2, Na<=0.3) [RHS<=4]` | #11365, #11376, #11464, #11575 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11570 `Ca <- (Al<=0, Si<=0.2) [RHS<=4]` | #11367 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11370 `Ca <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #11551 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11434 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=4]` | #11373, #11433, #11435, #11443, #11481, #11492 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11437 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Type<=2) [RHS<=4]` | #11374, #11438 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11408 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #11375, #11486 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11388 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #11573, #11608 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11562 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11587 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #11398, #11591 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11448 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=4]` | #11399, #11533, #11556 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11588 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.6, Si<=0.7) [RHS<=4]` | #11401, #11530 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11557 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.9, Si<=1.2) [RHS<=4]` | #11402 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11500 `Ca <- (Al<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11419, #11431 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11572 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=4]` | #11425 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11429 `Ca <- (Al<=0.4, K<=0.5, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11436 `Ca <- (K<=0.2, Mg<=0.2, Na<=1.2, Type<=4) [RHS<=4]` | #11532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11560 `Ca <- (Al<=0.4, K<=1, Mg<=1.2, Na<=1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11558, #11564, #11567 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11487 `Ca <- (Al<=0.1, Ba<=0, Na<=1.2, Si<=0.1) [RHS<=4]` | #11453, #11455, #11600 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11516 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #11454 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11456 `Ca <- (ID<=12, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11457 `Ca <- (ID<=12, K<=0.1, Na<=1.1) [RHS<=4]` | #11475, #11476 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11460 `Ca <- (ID<=9, K<=0.3, Na<=0.2) [RHS<=4]` | #11462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11465 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #11535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11479, #11494, #11546, #11569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11568 `Ca <- (Al<=0.5, K<=1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11493, #11550, #11565, #11566 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11504, #11505 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11531 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #11545, #11583 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11536 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.2) [RHS<=4]` | #11540, #11578 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #11537 `Ca <- (Al<=0.2, ID<=11, K<=0.3, Si<=0.9) [RHS<=4]` | #11541, #11576 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11561 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.2, Na<=1.2) [RHS<=4]` | #11549 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11577 `Ca <- (Al<=0.1, ID<=12, Na<=0.4, Si<=1.1) [RHS<=4]` | #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11611 `Ca <- (Al<=0, ID<=9, Na<=1.2) [RHS<=3]` | #11612, #11762, #11796, #11799, #12013, #12212 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11613 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #12107 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11614 `Ca <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2) [RHS<=3]` | #11619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11675, #11681, #11905, #11936, #11937, #11967, #11982, #12199, #12352, #12359, #12382, #12433, #12487, #12488 | condizione ridondante × 15 |
| RHS=Ca, soglia 3 | #12042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #11617, #11807, #12305, #12459 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11618 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11620 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #11962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12030 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #11621, #12098, #12207, #12361, #12362, #12396 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11625 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #11622, #11989 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12031 `Ca <- (Na<=0, Si<=0.3, Type<=2) [RHS<=3]` | #11623, #11729, #11929, #12040, #12307, #12366, #12457 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12022 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.2, Si<=0.8) [RHS<=3]` | #11626, #11640, #11914, #11984, #12096, #12102, #12217, #12222, #12248 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #11782, #12108, #12231 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11631 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.1) [RHS<=3]` | #12110, #12113, #12115, #12238 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11632 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #12064, #12325 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11634 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #12063, #12229, #12478 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11635, #11686, #11845, #11881, #12387, #12392, #12393 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11759, #11942, #11944, #11956, #12129, #12376, #12383, #12386, #12395, #12400 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11672 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #11639, #11673, #11926, #12176 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12467 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #11645, #11646, #12228 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12469 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #11647 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11648 `Ca <- (Al<=0.5, Ba<=0, ID<=10, Na<=1.2, Si<=0.3) [RHS<=3]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12470 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #11650 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12471 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #11651 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11652 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #12299 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11653 `Ca <- (ID<=12, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #12008 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11654 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #12002, #12007 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11655 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #11802, #12006 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11657 `Ca <- (ID<=12, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #12324 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12070 `Ca <- (ID<=3, K<=1.2, Si<=0.3) [RHS<=3]` | #11658, #12323 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11752 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11661, #11725, #12397 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11664 `Ca <- (Al<=0, K<=0.2, Na<=1, Type<=0) [RHS<=3]` | #11931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11665 `Ca <- (Al<=0.3, K<=0, Na<=1.2, Type<=0) [RHS<=3]` | #11667, #11728, #11753, #12128 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11666 `Ca <- (Al<=0.1, K<=0.1, Na<=1.2, Type<=0) [RHS<=3]` | #12000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11669, #11670, #11671, #11786, #11792, #11793, #11964, #12049 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #12080 `Ca <- (Al<=0.1, Ba<=2, Mg<=1, Si<=0.7) [RHS<=3]` | #11676, #11680, #11949, #12074 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12016 `Ca <- (Ba<=0, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11679, #12078 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11950 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #11682, #11938, #12489 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11685 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #12473 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11687, #11689, #11764, #11768, #11778, #11860, #11861, #12279 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12427 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #11688, #11695, #11696, #12194, #12195, #12196, #12327, #12329, #12330, #12337, #12338, #12339, #12430 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11834 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11692 `Ca <- (Ba<=2, Mg<=0.1, Na<=1.2, Si<=1.2, Type<=1) [RHS<=3]` | #11691, #11890, #11892 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12226 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=3]` | #11693, #11773, #11842 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11694, #11765, #11857, #11940, #12034, #12046, #12432 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12018 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11697, #12227, #12276 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12224 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #11698, #11705, #12218, #12250 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11699, #11706, #11829, #11862, #11863, #12342 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12014 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11700 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12291 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=3]` | #11701, #11704, #11871, #11885, #11945 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11882 `Ca <- (K<=0.4, Mg<=1.2, Si<=0.2, Type<=4) [RHS<=3]` | #11702, #11941 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12131 `Ca <- (K<=1.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #11703, #12130 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11707 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=3]` | #12005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11708, #11874, #12313 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12421 `Ca <- (Al<=0.5, ID<=9, K<=1.2, Si<=0.3) [RHS<=3]` | #11710, #12422 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12401 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=3]` | #11711 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12065 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #11712, #12309, #12318 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #11714, #11734, #12133 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11717, #11718, #11743, #11744 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11719 `Ca <- (Al<=0.2, K<=0.2, Na<=0.8, Si<=1.2, Type<=0) [RHS<=3]` | #11720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11933 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11721 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11755 `Ca <- (Al<=0.4, K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #11722, #11723, #11756 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11726, #11727, #11737, #11742, #12142 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11730 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.9, Type<=2) [RHS<=3]` | #11732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11735, #11736 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12147 `Ca <- (K<=0.4, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #12137, #12140 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12036 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #11745, #11919, #12450 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11747, #11749, #11750, #11751, #12148 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12149 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #11748 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11928 `Ca <- (Al<=0.6, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #11754 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11758 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #11920, #12381, #12462, #12463 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11761 `Ca <- (Al<=0.5, Mg<=0.3, Si<=0) [RHS<=3]` | #11916, #11923, #11955, #12027, #12126, #12451 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11763 `Ca <- (Ba<=1, K<=0.8, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=3]` | #11772, #11777, #11847, #11852, #12033 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11876 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #11766, #11827, #11872, #12153 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12431 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #11769, #11770, #11853, #12091, #12095 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12273 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.7, Si<=0.9) [RHS<=3]` | #11771, #11828, #11835, #11856, #11864, #11865, #11877, #12272, #12284, #12285, #12290 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #11774 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=3]` | #11832, #12345, #12349 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11775 `Ca <- (Ba<=0, K<=1.2, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=3]` | #12100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12287 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #11868, #12293 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12028, #12127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11780 `Ca <- (Al<=1.2, ID<=1, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11781 `Ca <- (Al<=1.2, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11783 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11784 `Ca <- (Al<=1.2, ID<=2, Mg<=1, Na<=1.2) [RHS<=3]` | #12056, #12109, #12236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11785 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=1.2) [RHS<=3]` | #12402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #11787, #11789, #12111 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11790 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11791 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11797 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #12405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11800 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #12415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12417 `Ca <- (Al<=0.2, ID<=11, K<=0.3, Si<=0.6) [RHS<=3]` | #11801, #12413, #12416 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12069 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #11804 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11954 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #11805, #12424 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11819 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.9, Si<=1.2) [RHS<=3]` | #11809, #11844, #12150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11810 `Ca <- (Al<=0.5, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1) [RHS<=3]` | #11823, #11850, #12244, #12486 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11812 `Ca <- (Al<=0.6, K<=0.6, Mg<=1.2, Na<=1.1, Si<=1) [RHS<=3]` | #11841, #11849, #11851 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11980 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11813, #12241, #12484 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11975 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=1) [RHS<=3]` | #11814, #11815, #11821, #12242, #12255, #12263 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #11981 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Na<=1.2) [RHS<=3]` | #11816, #12483 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11878 `Ca <- (K<=0.2, Mg<=1.2, Si<=1.1, Type<=2) [RHS<=3]` | #11817, #11866, #12225, #12243, #12251, #12271, #12295, #12485 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12266 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #11818, #11822, #11826, #11836, #11854, #11855, #11879, #11880, #11886, #11887, #12267, #12268 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11820 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #11824, #12493 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12283 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.4, Si<=1) [RHS<=3]` | #11825, #11990, #12265 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11830, #11867, #11869 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11831 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #11843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11833, #11858, #11870 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11837 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=3]` | #12105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11839 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #12106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11976 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #11840, #12246 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12394 `Ca <- (Mg<=0.7, Na<=0.1, Si<=1.2, Type<=3) [RHS<=3]` | #11846, #12101, #12460, #12461 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11985 `Ca <- (Al<=0.6, K<=0.2, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11848 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12429 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #11859, #12045, #12343, #12348 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12053 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11873, #12303 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12280 `Ca <- (K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=3]` | #11883, #12216 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11884, #11979, #12221, #12441, #12442, #12490 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12379 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #11888, #12189, #12203, #12239, #12240, #12351, #12353, #12380, #12388, #12482 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #12249 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11987 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #11893, #11912 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11894 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.8, Type<=3) [RHS<=3]` | #12193, #12331, #12332, #12335 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11895 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=1.2, Type<=2) [RHS<=3]` | #11915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11896 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=3]` | #12254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11897 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=1.2, Type<=3) [RHS<=3]` | #12336 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11898 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Na<=1.2, Type<=2) [RHS<=3]` | #11899, #12328, #12333, #12334 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11969 `Ca <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.9) [RHS<=3]` | #11900, #12088, #12090, #12438 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11977 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.6, Na<=0.9) [RHS<=3]` | #11901, #12364, #12439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11902 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Na<=1.2, Type<=4) [RHS<=3]` | #11906, #12440 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11907 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=1, Type<=3) [RHS<=3]` | #11903, #12446 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11908, #12253 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11909 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.3, Type<=5) [RHS<=3]` | #12256 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12257 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #11910, #12261 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11911 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.3, Na<=1.2, Type<=1) [RHS<=3]` | #12258, #12259 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12435 `Ca <- (Al<=0.5, Ba<=1, K<=1.1, Mg<=0.2, Na<=1) [RHS<=3]` | #11913, #12447 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12029 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #11917 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11922 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #12119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #11924, #12356, #12453 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12077 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #11939, #12025 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11947 `Ca <- (Al<=0.9, K<=1.2, Mg<=0.2, Si<=0.1) [RHS<=3]` | #11943, #12269 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11960 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1.2) [RHS<=3]` | #11963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11968 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11966, #12434 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #12260, #12445 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #12437 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11992 `Ca <- (Al<=0.3, K<=1, Mg<=0.6, Na<=1) [RHS<=3]` | #11974, #11978, #12436 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11988, #12354, #12449, #12458 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #12089 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11995 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #12117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12003 `Ca <- (Al<=0.5, ID<=10, Na<=1.2, Si<=0.3, Type<=0) [RHS<=3]` | #12004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12104 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12017 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #12099 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12021 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=3]` | #12444 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #12026, #12360, #12399 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12492 `Ca <- (Al<=0.7, K<=0.8, Mg<=1.1, Si<=0.6, Type<=3) [RHS<=3]` | #12043, #12044, #12151, #12154, #12156, #12494, #12495 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12047 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #12202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12057 `Ca <- (ID<=12, K<=1.2, Mg<=1, Na<=1.1) [RHS<=3]` | #12054, #12055, #12058, #12235, #12237 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12059 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #12300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12060 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #12061, #12164, #12420 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #12312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #12418 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #12316 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12072 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #12079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12075 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #12455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12082 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=3]` | #12190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12215 `Ca <- (K<=1.2, Mg<=0, Na<=1.2, Type<=1) [RHS<=3]` | #12083, #12085, #12277, #12292 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12086 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=3]` | #12084, #12092 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12355 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.2, Type<=1) [RHS<=3]` | #12093, #12197, #12365, #12384, #12466 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12192 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #12094, #12191 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12270 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=3]` | #12097, #12103, #12281 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12112 `Ca <- (Al<=1.2, Ba<=0, ID<=9, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12114, #12167, #12168 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12116 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #12125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12124 `Ca <- (Al<=0.4, K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #12172 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12391 `Ca <- (Mg<=1.2, Na<=0.4, Si<=1, Type<=0) [RHS<=3]` | #12135, #12350 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12139 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #12143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12378 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #12145 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12198 `Ca <- (Al<=0.5, Ba<=0, Mg<=1.2, Si<=1, Type<=2) [RHS<=3]` | #12152 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12205 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1, Type<=3) [RHS<=3]` | #12155 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12157 `Ca <- (Al<=0.9, ID<=12, K<=0, Na<=1.1) [RHS<=3]` | #12163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12311 `Ca <- (ID<=12, K<=0.2, Na<=0.2, Si<=1) [RHS<=3]` | #12159, #12315 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12408 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=1.1) [RHS<=3]` | #12161, #12411, #12412 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12165 `Ca <- (Al<=0.9, ID<=12, K<=0.1, Na<=0.8) [RHS<=3]` | #12321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12180 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #12183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12200 `Ca <- (Al<=1.2, Ba<=2, Mg<=0.7, Si<=0.6, Type<=2) [RHS<=3]` | #12341, #12344 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12428 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #12204 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12206 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=3]` | #12294 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12213 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #12410 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12214 `Ca <- (Al<=0.4, ID<=2, Si<=0.5) [RHS<=3]` | #12409 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12219 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.2, Type<=2) [RHS<=3]` | #12252 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12262 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=1, Type<=3) [RHS<=3]` | #12245, #12247, #12373 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12264 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.7, Type<=4) [RHS<=3]` | #12448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12302 `Ca <- (ID<=9, K<=0.3, Na<=0) [RHS<=3]` | #12314, #12477 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12479 `Ca <- (ID<=12, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #12304, #12480 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12308 `Ca <- (ID<=12, K<=0, Na<=1.1, Si<=1) [RHS<=3]` | #12320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12340 `Ca <- (Al<=1.1, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=5) [RHS<=3]` | #12346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12363 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.6, Type<=4) [RHS<=3]` | #12454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12367 `Ca <- (Al<=1.2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #12368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12370 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=3]` | #12371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12389 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.1, Type<=4) [RHS<=3]` | #12452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12481 `Ca <- (ID<=7, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #12404 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12419 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Si<=0.3) [RHS<=3]` | #12423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #12582, #12948, #13801 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12500 `Ca <- (Al<=0, ID<=4, Na<=1.2) [RHS<=2]` | #12796, #13718, #14040 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12503 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #13362 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12504 `Ca <- (Al<=0.1, ID<=2, Na<=1.2) [RHS<=2]` | #13642, #13960 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13639 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #12505, #13876, #13961 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13968 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.7) [RHS<=2]` | #12506, #12510, #12642, #14017 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13869 `Ca <- (ID<=10, K<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #12507, #12630, #13640 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13972 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.9) [RHS<=2]` | #12508, #13973 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13953 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=2]` | #12511, #12845 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12514 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #12518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12793 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #12515, #12792, #13279 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12795 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=1) [RHS<=2]` | #12516 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12519 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=1.2, Si<=1.2) [RHS<=2]` | #12824, #13711 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #12521, #13559 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #13560 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12835, #12838, #13942, #13969 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12526, #13696, #13945 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12528 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #13314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12529 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #13203, #13389, #13464, #13465, #13466 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12530 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #12535, #13460 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #13335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12532 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #13036, #13214, #13332, #13492, #13783 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13413 `Ca <- (Al<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #12533, #13517, #13528, #13898 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12534 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=0) [RHS<=2]` | #12710, #12726, #12745, #12746, #12767, #12898, #12904, #12930, #13213, #13277, #13379, #13401, #13511, #13623, #13638 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13417 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #12538, #12567, #12782, #13004, #13320, #13388, #13421, #13520, #13903, #14043, #14046 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13270 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12539, #14013 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12541 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #13255 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12543 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=1.1) [RHS<=2]` | #12848, #12850 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13296 `Ca <- (Ba<=1, ID<=12, Mg<=0.7, Na<=1.2, Si<=0.3) [RHS<=2]` | #12546, #13649, #13888 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #12547 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12549 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Si<=0.4) [RHS<=2]` | #12631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13428 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #12553, #13682 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13437 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #12554, #13436, #13448, #13687, #13744 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12555 `Ca <- (ID<=12, K<=0.6, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #12560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13684 `Ca <- (Al<=1.2, ID<=12, K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=2]` | #12556, #12644, #13739 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13447 `Ca <- (ID<=9, K<=1.1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12557, #12558 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12559 `Ca <- (ID<=10, K<=0.3, Mg<=1.2, Na<=0.5, Type<=0) [RHS<=2]` | #13289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12561 `Ca <- (ID<=10, K<=0.2, Mg<=1.2, Na<=1, Type<=0) [RHS<=2]` | #12585, #12586, #12587, #12588, #12589 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13433 `Ca <- (ID<=9, K<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12562 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12563 `Ca <- (ID<=12, K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #12564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13555 `Ca <- (Al<=0.3, Ba<=0, ID<=10, Mg<=0.8, Na<=1) [RHS<=2]` | #12565 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13546 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12566 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13224 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #12568, #12569, #12763, #12764, #12768, #12891, #12927, #12929, #12950, #12951, #12963, #12968, #13005, #13227, #13231, #13233, #13266, #13579, #13672, #13805, #13806, #14014 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #13241 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #12570, #12571, #12760, #14071 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12830 `Ca <- (Al<=0.1, Ba<=1, K<=0, Na<=0.7, Si<=0.5) [RHS<=2]` | #12572 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13066 `Ca <- (Ba<=0, Fe<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #12575 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14054 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #12577, #12578, #13349 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12581 `Ca <- (Ba<=1, ID<=2, Mg<=1.2, Na<=0.2) [RHS<=2]` | #13363, #14057 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12583 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #12761, #12772, #12781, #12829, #13246, #13561, #13563, #13564, #13569, #13570, #13618, #13619, #14077 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #12592 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12590, #12591, #12593 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12597 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #12769, #13311, #13576 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13251 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #12599, #13345, #13583, #14078 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12601 `Ca <- (Al<=0.5, K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12762, #12766, #13225, #13226, #13582, #13622, #13904, #14038 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12605 `Ca <- (ID<=12, K<=1.2, Mg<=0, Si<=0.1) [RHS<=2]` | #12610, #12844, #12936, #13249, #14091 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12609 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #12842, #12843, #13284, #13432, #13910, #14087 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12612 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #13591 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13245 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #12613, #12615, #12620, #12623, #12692, #12701, #12750, #12868, #12928, #12931, #12932, #12967, #12969, #12970, #13079, #13096, #13143, #13165, #13180, #13181, #13268, #13371, #13374, #13385, #13422, #13427, #13505, #13506, #13527, #13578, #13594, #13596, #13661, #13668, #13669, #13670, #13671, #13677, #13795, #13799, #13800, #13936, #13956, #13986, #14045, #14066, #14088, #14089 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=Ca, soglia 2 | #13247 `Ca <- (Al<=0, K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #12614, #12621, #12622, #12917, #12957, #13666, #13764, #13933 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12618, #12619, #13485 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12629 `Ca <- (Al<=1.1, ID<=12, K<=0, Na<=1.2, Si<=0.8) [RHS<=2]` | #12638, #12646 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13875 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #12632, #12633, #13877 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12637 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #12635, #13103, #13260 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #12636 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #12639, #13870 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12645 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #14020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12647 `Ca <- (Al<=1.2, ID<=12, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #13694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12648 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #13107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12649 `Ca <- (Al<=0.1, ID<=9, K<=1.2, Na<=0.5, Si<=0.5) [RHS<=2]` | #13263 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12652 `Ca <- (Al<=1.1, ID<=7, K<=0, Na<=1.2, Si<=1) [RHS<=2]` | #13650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12653 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.2, Si<=1.2) [RHS<=2]` | #13532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13051 `Ca <- (Al<=0.6, Ba<=1, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12903 `Ca <- (Al<=0.7, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.7) [RHS<=2]` | #12656, #12657, #12658, #12675, #12900, #12902, #13121, #13157 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12677 `Ca <- (Ba<=1, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12659, #13216, #13295, #13534, #13825, #13827, #13828, #13829, #13830, #14011 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13471 `Ca <- (Al<=0.5, Ba<=1, Mg<=0, Na<=1.2, Si<=0.7) [RHS<=2]` | #12660, #13047, #13824, #13826 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13062 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #12661, #12662, #12663, #12664, #12665 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13043 `Ca <- (Al<=0.6, Ba<=1, K<=0.9, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12666, #13034 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13049 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=2]` | #12667, #12672 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13141 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #12668, #13837 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12869 `Ca <- (Al<=0.6, K<=0.8, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #12669, #12867, #12893, #12894, #12918, #13022, #13139, #13140 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13136 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.3, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #12670, #13845 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13239 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #12671, #13243, #13848 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #12673, #13026, #13041 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13819 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.7, Na<=1.2, Si<=0.7, Type<=3) [RHS<=2]` | #12674, #13123 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12954 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #12676, #12707, #12977, #12978, #13077 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #12678 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.2, Si<=1, Type<=0) [RHS<=2]` | #13855, #13862, #13867 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12724 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=2]` | #12679, #13396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12680 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #12712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13932 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12693, #12971, #12972, #13196, #13987, #14082 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13378 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #12682, #13205, #13207, #13630, #13831, #13916 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12683 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #12716, #12730, #13020, #13513, #13833 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12684 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #12717, #13019, #13834 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12685 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.6, Si<=0.2, Type<=0) [RHS<=2]` | #12700, #12989 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12687, #12722, #12856, #13479 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13908 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #12689, #13006, #13221, #13222, #13907, #14026 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12690, #13219, #13392 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12691 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.1, Type<=3) [RHS<=2]` | #13393, #13394 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13931 `Ca <- (Al<=0.8, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12974, #13083, #13193, #13985 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12790 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12695, #13206, #13737 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12696 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #12697, #13210 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12702, #12742, #12748, #13487, #13507 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #12699 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.5, Si<=1, Type<=0) [RHS<=2]` | #13199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12749 `Ca <- (Ba<=0, K<=0.9, Mg<=0.6, Na<=1, Si<=0.7) [RHS<=2]` | #12703, #12708, #12725, #12739, #12755, #13017, #13050, #13056, #13059, #13402, #13500, #13501, #13503, #13508, #13856 | sbilanciata × 9; condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13387 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #12705, #12734, #12735, #12736, #12737, #12753, #12757, #13491, #13493, #13518, #13635 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #12706, #12754, #13629, #13633, #13765, #13767, #13858, #14006 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #12709 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #13209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12711 `Ca <- (Ba<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=1.1) [RHS<=2]` | #12899, #12942, #13134 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12728 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.2) [RHS<=2]` | #12714, #12747 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13377 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #12715, #12729, #12731, #12732, #12733, #12738, #12743, #13018, #13031, #13038, #13055, #13376, #13398, #13484, #13857 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12718 `Ca <- (Ba<=1, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=2]` | #12874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12719 `Ca <- (Ba<=1, K<=1.2, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #12933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12721 `Ca <- (Ba<=1, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.3) [RHS<=2]` | #12934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12723 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12921, #13169, #13395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13325 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12727, #13212, #13397, #13472, #13637, #13785, #13792 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #13271 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #12740, #13994 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12744, #13499, #13502 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12751 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12752 `Ca <- (Ba<=1, K<=1, Mg<=0.7, Na<=0.1, Si<=1.1) [RHS<=2]` | #12994, #13391 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12756 `Ca <- (Ba<=0, K<=0.9, Mg<=0.3, Na<=0.5, Si<=1.2) [RHS<=2]` | #13636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13568 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0) [RHS<=2]` | #12770, #12775, #13571 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12771 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #12774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13574 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #12779 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13575 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #12780 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12783 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=1, Type<=2) [RHS<=2]` | #12785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13586 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #12787, #12788, #12789, #13587 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12791 `Ca <- (ID<=12, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #13603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12794 `Ca <- (Al<=0.7, ID<=12, Mg<=0, Na<=0.4) [RHS<=2]` | #13451, #13892 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #13429, #13535, #13683, #13738 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12798 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #12814, #13301, #13536, #13625, #13815 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #12807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #13695, #13697, #13700, #13808 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #13706, #13812 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12805 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #13809 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #13708, #13810 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #12808, #13710, #13715, #13716, #13811, #13814 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12812 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13305 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12815 `Ca <- (Al<=0.5, ID<=8, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13813 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12818 `Ca <- (ID<=12, K<=0.4, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=2]` | #14065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12820 `Ca <- (ID<=3, K<=1.2, Mg<=1.2, Si<=0.2, Type<=0) [RHS<=2]` | #13102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13726 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #12821, #12849, #13282, #13294, #13367, #13641, #13955, #13974, #13980, #14093 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #13688 `Ca <- (Al<=0.8, ID<=12, K<=0.2, Mg<=1.2, Na<=1) [RHS<=2]` | #12823, #12825, #12827, #12828 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13693 `Ca <- (Al<=0.7, ID<=10, K<=0.4, Mg<=1.2, Na<=1) [RHS<=2]` | #12826 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12831, #12834, #13285 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13975 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.4) [RHS<=2]` | #12832, #13984, #14095 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12836, #13970 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13944 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=2]` | #12839, #13287, #13868, #13963 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13721 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #12851, #13361, #13978 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12853 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #12854, #14050 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12857 `Ca <- (Al<=0.7, K<=1.2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=2]` | #13452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12858 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #13007 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13008 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12860 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #13046, #13060 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12861 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.3, Si<=1.1) [RHS<=2]` | #12862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12863 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #12864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12872 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #12870, #12897, #12915, #12916, #12925, #13012, #13023, #13042, #13129, #13131, #13146, #13186, #14067 | condizione ridondante × 7; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #12871, #13021, #13130, #13600, #13601, #13680, #13836, #14073, #14075, #14084 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #12873 `Ca <- (Al<=1.1, K<=1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #13142, #13144, #14074 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #14033 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #12875, #12985, #13897 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12876 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #13474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12877 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12926, #13475 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12878 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #13476, #13515 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12880 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #13478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12882 `Ca <- (Al<=1.1, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13238 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12883, #13138, #13147 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #13847 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12889 `Ca <- (Al<=1.2, K<=1.1, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #12888, #13135 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12890 `Ca <- (Al<=0.7, K<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=2]` | #13772, #13777 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12892 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=2]` | #12939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12896, #13016 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12901 `Ca <- (Al<=0.3, K<=1, Mg<=1.2, Na<=0.6, Si<=0.7) [RHS<=2]` | #13030 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12908 `Ca <- (Al<=0.8, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.1) [RHS<=2]` | #12905, #12907, #12909, #12938, #13013, #13120, #13124, #13189 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12906 `Ca <- (Al<=0.5, K<=1, Mg<=0.9, Na<=0.3, Si<=1.2) [RHS<=2]` | #13863 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12910 `Ca <- (Al<=0.7, K<=1, Mg<=0.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #13125, #13126, #13128 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12911 `Ca <- (Al<=0.1, K<=1, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12960, #12984, #13156, #13822 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12912 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=0.6, Si<=1.1) [RHS<=2]` | #12913, #13127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #13137, #13164, #13846, #13852 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12919 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #13044 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13045 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #13244 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12940 `Ca <- (Al<=0.8, K<=1, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=2]` | #12923, #12941, #12943, #13057, #13170, #13176, #13187 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #14072 `Ca <- (Al<=0.8, K<=1.2, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #12924, #13182, #13183, #13184, #13185, #13663 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12935 `Ca <- (Al<=0.6, K<=1, Mg<=0.5, Na<=0.6, Si<=1.2) [RHS<=2]` | #13159 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12944 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #13014, #13015, #13188 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #14031 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=1.2) [RHS<=2]` | #12946, #14044 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13074 `Ca <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12953, #13115, #13681 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12975 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12955, #13149, #13151, #13158, #13177, #13179, #13763 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13248 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12958, #12966, #13029, #13237, #13934 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13330 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=2]` | #12961, #12992 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13194 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13078, #13195, #13425, #13426, #13937, #13939, #13988, #14076, #14081, #14083, #14086 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12976, #12980, #13150, #13821 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12979 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12982 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=3) [RHS<=2]` | #12999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12988 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #12986, #12987 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13798 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13027 `Ca <- (Al<=1.1, Ba<=1, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #13009, #13844 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13024 `Ca <- (Al<=0.2, Ba<=1, K<=1.2, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=2]` | #13048, #13840, #13866 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13025 `Ca <- (Al<=0.5, Ba<=1, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #13595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13028 `Ca <- (Al<=0.6, Ba<=0, K<=1.2, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=2]` | #13839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13122 `Ca <- (Al<=1.2, K<=0.5, Mg<=1.2, Na<=0.6, Si<=0.4, Type<=4) [RHS<=2]` | #13033, #13040, #13173 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13052, #13999 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13275 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #13054, #13064, #13590, #13597, #13913, #13991 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13467 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1) [RHS<=2]` | #13058, #13404, #13462, #13820, #13861 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13061 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=2]` | #13063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13065 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #13071, #13256, #14051 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13291 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #13067, #13253 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13069 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=1.2, Si<=0.4) [RHS<=2]` | #13406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13075 `Ca <- (K<=1.1, Mg<=0.7, Na<=1.2, Si<=1, Type<=0) [RHS<=2]` | #13073, #13076, #13085, #13114, #13116, #13117, #13118, #13152, #13160, #13191, #13192, #13390, #13779 | condizione ridondante × 9; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13081, #13082, #13084, #13087, #13119, #13153, #13178, #13780 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #13086 `Ca <- (K<=0, Mg<=1.2, Na<=1.2, Si<=0.8, Type<=0) [RHS<=2]` | #14079, #14080 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13088 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.1, Type<=0) [RHS<=2]` | #13089, #13092, #13093, #13154, #13161, #13162, #13163, #13782 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13090 `Ca <- (K<=1.1, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #13095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13091 `Ca <- (K<=0.4, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #13097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13098 `Ca <- (K<=0.8, Mg<=0.6, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #13400 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13733 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #13099, #13190, #13732, #13778, #13790 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13882 `Ca <- (ID<=12, K<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #13100 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13101 `Ca <- (ID<=12, K<=1.2, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #13340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #13104, #13105, #13283 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13309 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #13108 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13872 `Ca <- (ID<=6, K<=0, Na<=1.2, Si<=1) [RHS<=2]` | #13109, #13110, #13654, #13660 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13334 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13133 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13756 `Ca <- (Al<=1.2, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #13148 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13769 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.2, Na<=1, Type<=0) [RHS<=2]` | #13155 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13167, #13220, #13921, #13996 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13324 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13168, #13319, #13760, #13761, #13854, #14008 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13174 `Ca <- (Al<=1.1, K<=1, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=4) [RHS<=2]` | #13171, #13172, #13175 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13197 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #13740, #13823 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13895 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #13198, #13728, #13787 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13200 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #13926, #13927, #14002 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13201 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.3, Na<=1, Type<=3) [RHS<=2]` | #13925, #14003 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13202 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.3, Na<=1, Type<=4) [RHS<=2]` | #13997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13338 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.6) [RHS<=2]` | #13204, #13454 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #13211, #13326, #13900, #14004 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #14012 `Ca <- (Al<=0.2, Ba<=1, K<=1.2, Mg<=0.1, Na<=0.9) [RHS<=2]` | #13217, #13459, #13461 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13218 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13230 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #13242, #13667, #13940, #14041 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #13679, #14070 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13274 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13743 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13380 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #13276, #13381 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13441 `Ca <- (ID<=9, K<=0.3, Mg<=1.2, Na<=1) [RHS<=2]` | #13278, #13280, #13281, #13288, #13290 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13293 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #14092 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13297 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #13298, #13300 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13299 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=2]` | #13557, #13748, #13749 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13951 `Ca <- (Al<=0.8, ID<=5, Mg<=1.2, Si<=0.3) [RHS<=2]` | #13302 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13306 `Ca <- (Ba<=1, ID<=12, Mg<=1.2, Na<=0, Si<=1.2) [RHS<=2]` | #13539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13577 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.1) [RHS<=2]` | #13307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13316 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13990 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13318 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13901, #14032 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #13321, #13993 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13757, #13758, #13762 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13323 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13759, #13766, #13915, #14000 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13339 `Ca <- (Al<=0.8, ID<=8, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #13342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13341 `Ca <- (Al<=0.8, ID<=12, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #13343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13352 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #13887, #14052 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #13355, #13874, #13959 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13357 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #14059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13364 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #13886, #14058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13368 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #13482 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #13463, #13473, #13512, #13521, #13530 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13375 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #13797, #14034 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13514 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=2]` | #13399, #13403 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13656 `Ca <- (Ba<=0, ID<=10, K<=0.1, Na<=0.7, Si<=1) [RHS<=2]` | #13410, #13651, #13652, #13653 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13431 `Ca <- (ID<=9, K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=2]` | #13657 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13438 `Ca <- (ID<=7, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13714 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #13439 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13442 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #13445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13712 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13446 `Ca <- (ID<=7, K<=0.4, Mg<=1.2, Na<=1) [RHS<=2]` | #13698, #13707 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13456 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #13490, #13495, #13504, #13817, #13853 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469, #14028 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13477 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #13470, #13483, #13516 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #13488, #13851 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #13496, #13665 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13664 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=2]` | #13498, #13673 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13509 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=2]` | #13510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13519 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=2]` | #13832, #13917, #13922 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13979 `Ca <- (Al<=0.7, ID<=1, K<=0.4, Si<=1.1) [RHS<=2]` | #13533 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13537 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13540 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13543, #13742 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13551 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13547, #13556 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13558 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13549, #13752 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13550 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.8, Na<=0.5) [RHS<=2]` | #13553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13662 `Ca <- (Al<=0.1, Ba<=1, Mg<=1.2, Si<=1, Type<=1) [RHS<=2]` | #13588 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13589 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.2, Si<=0.7, Type<=2) [RHS<=2]` | #13592, #13599 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13593 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #13598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13604 `Ca <- (Al<=0.9, ID<=12, K<=0, Na<=0.2) [RHS<=2]` | #13659 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #13964, #13966 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13725 `Ca <- (Al<=0.1, ID<=3, Si<=1.2) [RHS<=2]` | #13611, #13977 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13616 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=1) [RHS<=2]` | #13883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13631 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #13634, #13918 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13632 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #13919 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13645 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #13971 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13647 `Ca <- (Al<=0.1, Ba<=0, ID<=4, Si<=0.5) [RHS<=2]` | #13976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13658 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #13750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13674 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13675, #13676 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13691 `Ca <- (Al<=0.8, ID<=12, K<=1.1, Mg<=0.1, Na<=1) [RHS<=2]` | #13689, #13692 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13699 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13701 `Ca <- (Al<=0.7, ID<=11, K<=0.4, Mg<=0.9, Na<=0.5) [RHS<=2]` | #13702, #13703, #13704 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13705 `Ca <- (Al<=0.7, ID<=9, K<=0.5, Mg<=0.8, Na<=1) [RHS<=2]` | #13709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13713 `Ca <- (Al<=1.2, ID<=10, K<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #13754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13724 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #14094 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13727 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #13893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13734 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #13729, #13775, #13789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13736, #13776, #13788 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13745 `Ca <- (Ba<=1, ID<=12, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #13747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13746 `Ca <- (Ba<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.6) [RHS<=2]` | #13753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13755 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #13774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13768 `Ca <- (Al<=1.2, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #13992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13773 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13794 `Ca <- (K<=1.2, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #14027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13818 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=0.9, Si<=0.8, Type<=3) [RHS<=2]` | #13842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13835 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Na<=0.9, Si<=0.3, Type<=3) [RHS<=2]` | #13838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13841 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #13865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13849 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #13850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13859 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.7, Na<=0.2, Si<=1.2, Type<=3) [RHS<=2]` | #13860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13890 `Ca <- (Ba<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13889, #13891 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13905 `Ca <- (Al<=0, Mg<=1, Na<=1.2, Type<=0) [RHS<=2]` | #14090 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13911 `Ca <- (Al<=1.2, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=2]` | #13914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13998 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #13920 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14007 `Ca <- (Al<=0.5, Ba<=0, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #13923 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14039 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.3) [RHS<=2]` | #14047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14062 `Ca <- (Al<=0.8, ID<=8, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=2]` | #14063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15758 `Ca <- (Al<=0.1, ID<=3, K<=1.2, Si<=0.9) [RHS<=1]` | #14099, #14375, #14398 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15288 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #14100, #14103, #14104, #14708, #15762 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15293 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #14102 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15771 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #14105, #14380, #14399, #15775, #15778 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14108 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #14308 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14109 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #14309, #14628, #14635, #15542 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14110 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #14310 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14112 `Ca <- (Al<=0.1, ID<=4, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=1]` | #14125, #14405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14114 `Ca <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14500, #15239, #15433, #15501 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14115 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14614 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14117 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #14312 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14118 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14119 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14205, #14644 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14120 `Ca <- (Al<=0.8, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #15174, #15191 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14121 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #14122, #14145, #14260 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14524 `Ca <- (Al<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=1]` | #14123, #14126, #14852, #14857, #15302, #15653, #15694 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14128 `Ca <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #14144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15452 `Ca <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #14129, #14367, #14368, #14370, #14371, #14385, #14386, #14388, #14394, #14480, #14553, #14642, #14649, #14656, #14917, #15231, #15590, #15603, #15713, #15881, #15906 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14132 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=0.2, Si<=0.4) [RHS<=1]` | #14578 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14133 `Ca <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.1, Si<=1.2) [RHS<=1]` | #15187, #15254 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14532 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #14134, #15236, #15554, #15563, #15600 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14135 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14316 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15273 `Ca <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #14136, #14313, #14503, #14521, #15678 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14138 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14596 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15185 `Ca <- (ID<=10, K<=1.2, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #14140, #14149 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14141 `Ca <- (Al<=0.6, ID<=7, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #14643 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14142 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14645 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14143 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #15190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14147 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #15271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15596 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #14148, #14288, #14512, #15184, #15198, #15209, #15251, #15268, #15337, #15681 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #15377, #15393 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #14228, #14505, #15252, #15259, #15371, #15392, #15415, #15619, #15620 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14157 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #14204, #15166, #15168, #15321, #15322, #15848 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14165 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14166 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=1]` | #14225, #14231, #14239, #15512 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14169 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=1.1) [RHS<=1]` | #14170, #14171, #14174, #14175, #15507, #15508 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14173 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Mg<=0.4, Si<=0.1) [RHS<=1]` | #14188, #14217 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14179 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14243, #14247, #14677 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14182 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #14271, #15253, #15754 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15518 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #14183, #14190, #14993, #14994, #15030, #15423, #15428, #15521 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14184 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14185, #14244, #15265 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14186 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14242, #14249, #15266 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15332 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14191, #14202, #14203, #15172, #15570, #15571, #15574, #15575, #15675 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14193 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=1, Type<=0) [RHS<=1]` | #14638, #15556 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15197 `Ca <- (ID<=9, K<=0.3, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14194, #14286, #14289, #14301, #15177 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #14196, #14197, #15182, #15199, #15341, #15342 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14198 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #15559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14199 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #14297 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14534 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14200, #15345, #15601 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14201 `Ca <- (ID<=3, K<=1.1, Mg<=0.4, Na<=0.5, Type<=0) [RHS<=1]` | #15565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #14208, #14210, #14211, #14213, #14214, #14216 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14212 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.2) [RHS<=1]` | #14253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15350 `Ca <- (ID<=2, K<=1.2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14222 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15257 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=1]` | #14223 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15255 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #14224, #14248 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14226 `Ca <- (Al<=0.6, Ba<=0, ID<=8, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15258 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14227, #14235, #14256 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15297 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14229, #14269, #15299, #15436 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15261 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #14232 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15262 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14233 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15263 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #14234, #14258, #15725, #15728, #15734 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14238 `Ca <- (Al<=0.5, Ba<=0, ID<=3, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #14241, #14257 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14240 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Mg<=0.1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14252 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #14255, #15722, #15732, #15736, #15737 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14259 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14262, #14339, #14412, #14459, #14475, #14476, #14482, #14483, #14490, #14735, #14737, #14743, #14745, #14828, #14888, #14893, #15159, #15320, #15441, #15443, #15444, #15463, #15465, #15862 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #15298 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #14267 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14272 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #14273, #14527, #15338, #15666 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14277 `Ca <- (ID<=5, K<=1.1, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14295, #14299, #15163, #15330 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15217 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14279, #14280, #15325 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14283 `Ca <- (ID<=12, K<=0.5, Mg<=1, Na<=1.1, Si<=0.4, Type<=0) [RHS<=1]` | #14282, #14284, #14285 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14287 `Ca <- (ID<=12, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #14292, #14300, #14627 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15178 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14291, #14619, #14621 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14293, #14304, #14305 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15203 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #14294, #15179 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14323 `Ca <- (ID<=8, K<=1.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14324, #14651, #14679, #14814, #15149 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14328 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #14330, #14692, #14697, #15170, #15221, #15849 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #14329, #14703, #14802, #14831, #15349, #15742, #15747 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15589 `Ca <- (K<=0.1, Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #14336, #14355, #14746, #14748, #14767, #15466, #15467, #15592, #15859 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14340 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #15462 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15150 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #14341, #14350, #14747, #14765, #14797, #14827, #14833, #15863, #15893 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14349 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #14897, #14918, #15474, #15477, #15482, #15794, #15795 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14351 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14794 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #14352, #14443 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14353 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15129 `Ca <- (K<=1.2, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #14359, #14455, #14773, #14841, #14846, #14861, #14863, #14869, #14870, #14872, #15007, #15008, #15009, #15010, #15130, #15131, #15161, #15362, #15364, #15375, #15533, #15709, #15710, #15711, #15789, #15831, #15843, #15874, #15887, #15888, #15898, #15901 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 1 | #15895 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Si<=0.1, Type<=1) [RHS<=1]` | #14360, #14772, #15117, #15900, #15905 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15761 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #14366, #14369, #14406, #15229, #15773 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14374 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15230 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15785 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #14377, #14392 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15767 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #14378 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14379 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #14407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15777 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #14397, #14664 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15334 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.2) [RHS<=1]` | #14408, #14409, #14410, #14411, #14537, #14539, #14669, #15222, #15348, #15505, #15562, #15576, #15663, #15788, #15910, #15911, #15912, #15913 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413, #15632 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15384 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=1]` | #14414 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14924 `Ca <- (Al<=0.7, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14970 `Ca <- (Al<=1.1, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.8, Si<=0.4) [RHS<=1]` | #14417, #14441, #14905, #14925 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14931 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14418 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14932 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #14419 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14977 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.7) [RHS<=1]` | #14422, #14956 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14958 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #14423, #14972 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15804 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #14424, #14425, #14945, #14949, #14968 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14960 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #14427 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14941 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14428 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14962 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.5) [RHS<=1]` | #14429 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14915 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=1]` | #14433, #14435 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15585 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #14437, #15587 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14910 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=1]` | #14438, #14439, #15481 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15162 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14444, #14753, #14847, #14848, #14991, #15032, #15114, #15123, #15125, #15861 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #14982 `Ca <- (Al<=0.2, Ba<=1, K<=1, Mg<=0.7, Na<=1.2, Si<=0.3) [RHS<=1]` | #14445, #14446 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14990 `Ca <- (Al<=0.1, Ba<=1, K<=0.9, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14447, #14988, #15469, #15478 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14451 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14453, #15648 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14876 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14454, #15024 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15572 `Ca <- (K<=0.1, Mg<=1.2, Na<=0, Type<=0) [RHS<=1]` | #14457, #15015, #15016, #15021 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15139 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #14471, #14474, #14727, #14784, #14821, #14879, #14880, #15084, #15085, #15090, #15096, #15098, #15144, #15383, #15458, #15497, #15802, #15835, #15838 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14477 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #14769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14479 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #14488, #15027, #15122, #15902 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15137 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #14486, #15445 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15439 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #14487, #14733 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15141 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #14495 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14497 `Ca <- (Ba<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.4, Type<=0) [RHS<=1]` | #15682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14498 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14499 `Ca <- (Ba<=0, ID<=4, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15435 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #14502, #15242, #15500 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14507 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14511, #14516, #15748 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14508 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15749 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14509 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #14515, #15750 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14510 `Ca <- (Ba<=0, ID<=10, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #14519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15680 `Ca <- (Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #14514, #15676 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14523 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15301, #15810 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14525 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14535, #15564, #15599 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14530 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #15351 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14533 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15309, #15438, #15853 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14540 `Ca <- (ID<=2, K<=0.4, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #14725, #14726 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14541 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14716, #14717, #14718, #14719, #14720, #15907, #15908 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14544 `Ca <- (ID<=10, K<=1.2, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14545, #14547 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15664 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #14550, #15915 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14552 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15180 `Ca <- (ID<=7, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #14554, #14647, #15687 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15561 `Ca <- (Al<=0.3, ID<=3, K<=0.5, Mg<=0.4, Na<=1) [RHS<=1]` | #14558, #14637 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14560 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Mg<=1.1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14564 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.9, Na<=0.7, Si<=1.2) [RHS<=1]` | #14563, #14565, #14566, #14567 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14663 `Ca <- (Al<=0.4, ID<=11, K<=1.2, Mg<=1, Si<=0.1) [RHS<=1]` | #14568, #14665, #14666 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14570 `Ca <- (Al<=0.5, ID<=8, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15328 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14574 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #14571, #14617 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15183 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.2, Si<=0.6) [RHS<=1]` | #14576, #15228 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14579 `Ca <- (Al<=1.2, ID<=12, K<=0.4, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15207 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=1]` | #14582, #14615, #15210 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14622 `Ca <- (Al<=0.5, ID<=9, K<=1.2, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14583, #14640 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14639 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.9, Na<=0.2, Si<=1.2) [RHS<=1]` | #14585, #14641 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15547 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14586, #14616 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15019 `Ca <- (K<=0.3, Mg<=0, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #14587 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14588 `Ca <- (Al<=1.2, ID<=8, K<=0.3, Mg<=1, Na<=0.3, Si<=0.9) [RHS<=1]` | #14629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15347 `Ca <- (ID<=4, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #14589, #14602, #15195 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15194 `Ca <- (ID<=10, K<=0.3, Mg<=1.2, Na<=0.1, Si<=0.6) [RHS<=1]` | #14590, #15196 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14683 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #14591 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15205 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #14597, #14599, #15225 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15333 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14598, #15192, #15204 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15201 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14600 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14606 `Ca <- (Al<=0.5, ID<=3, K<=1.2, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #14611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14608 `Ca <- (Al<=0.4, ID<=10, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.4) [RHS<=1]` | #15716 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14609 `Ca <- (Al<=0.3, ID<=10, K<=1.2, Mg<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14630, #14632 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14691 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14610, #14689, #15609 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15181 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14618, #15219 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15805 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0, Na<=0.2) [RHS<=1]` | #14623 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14626 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15327 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15555 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14631, #14648, #15454, #15617 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14633 `Ca <- (Al<=0.3, ID<=6, K<=1.2, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14674 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14646, #14681 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14659 `Ca <- (Al<=0.1, ID<=9, K<=1.2, Mg<=0.9, Si<=1.1) [RHS<=1]` | #14660, #14661, #14662, #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14673 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14684 `Ca <- (Al<=0.7, ID<=4, K<=1.2, Mg<=0.2, Si<=0.3) [RHS<=1]` | #15212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14685 `Ca <- (Al<=0.8, ID<=4, K<=1.2, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14698 `Ca <- (Al<=0.5, ID<=2, K<=1.2, Mg<=0.2, Si<=0.4) [RHS<=1]` | #14992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15336 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.2) [RHS<=1]` | #14699, #15176, #15220, #15335 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14701 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14702, #15606 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15772 `Ca <- (Al<=0.8, ID<=1, K<=0.3, Si<=0.9) [RHS<=1]` | #14706, #14722, #14723, #14724, #15171, #15244, #15422, #15751, #15782, #15787 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15610 `Ca <- (Al<=0.1, Ba<=1, ID<=12, K<=0.4, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14714, #14715, #14721, #15605 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14728 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14793, #14818 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #14788, #15386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15285 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #14734, #14742, #14822, #14916, #14943, #15704, #15801 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15152 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #14736, #14750 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14738 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14739, #14887, #14890 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14741 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14781, #14867, #14884, #15031, #15065 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14751, #14874 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14752, #14771, #14790, #14832, #15075, #15118, #15119, #15896 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14754 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14779, #14780, #14783, #14817, #14913, #14920, #15063, #15064, #15067 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14755 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #14756, #15039 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14758 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #15038 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14760 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #14763, #14907, #15040 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14764 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #14761, #14834 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14762 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #14830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14770 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.6, Si<=0.1) [RHS<=1]` | #15657 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14782 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14986, #15066, #15490 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15643 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14815 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #14798, #15891 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14806 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14801, #15405 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14803 `Ca <- (Al<=0.7, K<=0.4, Mg<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #14807, #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15642 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14805 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14813 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #14809, #15408 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #15404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14811, #14987 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14816 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14823 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14826 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #15115, #15654 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14840 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #15116 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14843 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #14844, #14845, #15421, #15655 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14851 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #14866, #14868, #14885 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14856 `Ca <- (Al<=0.8, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14877 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #15089 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15416 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.7) [RHS<=1]` | #14896, #14939, #14975 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14898 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #14921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14900 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.6) [RHS<=1]` | #14899, #14976 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14902 `Ca <- (Al<=1.2, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=1]` | #14930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14908 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #14927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14909 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14934, #14944, #14951 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14929 `Ca <- (Al<=1.2, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.4, Si<=0.4) [RHS<=1]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15397 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #14937, #15639 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14947 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=1]` | #15484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #14954 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14967 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Na<=1.2, Si<=0.9) [RHS<=1]` | #15486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14981 `Ca <- (Al<=0.3, Ba<=1, K<=1.2, Mg<=0.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #15483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14984 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15470, #15489 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15378 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=1]` | #14989, #15380, #15532 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14995 `Ca <- (K<=0, Mg<=1.1, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #14998, #15006 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15002 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14996, #14997, #15026, #15101, #15105, #15120, #15121 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15000 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #15001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15013 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #15003, #15023 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15005 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #15102, #15106 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15011 `Ca <- (K<=1.2, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15086 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15012, #15088, #15128 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15014 `Ca <- (K<=1.2, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15099 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15022 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #15104 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15025 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #15103 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15506 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #15028, #15665, #15779 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15076 `Ca <- (Al<=0.3, K<=0.3, Mg<=1, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #15034, #15081 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15035 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15068 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15036, #15052, #15078, #15091, #15113 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15058 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #15037, #15082 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15870 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #15041, #15044, #15045, #15046, #15048, #15049, #15073, #15879, #15880, #15883, #15889 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15877 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.6, Si<=1.2, Type<=0) [RHS<=1]` | #15042 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15878 `Ca <- (Al<=0, K<=1.2, Mg<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #15047 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15885 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15050 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15054 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=0.4, Si<=0.9, Type<=0) [RHS<=1]` | #15055, #15056 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15875 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #15057, #15059, #15087, #15886 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15069 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15095 `Ca <- (Al<=0.3, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15077, #15326 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15080 `Ca <- (Al<=0.4, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15100, #15110 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15233 `Ca <- (Ba<=1, ID<=6, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #15097 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15897 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15112, #15899 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15867 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #15124 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15904 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15133 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15134, #15529, #15537, #15623, #15624, #15626, #15627, #15629 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15167 `Ca <- (Fe<=0, ID<=1, K<=1.2, Na<=0.7, Si<=0.9) [RHS<=1]` | #15697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15173 `Ca <- (ID<=10, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=1]` | #15186, #15226 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #15188, #15189, #15558 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15200 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #15218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15202 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.1, Si<=0.1) [RHS<=1]` | #15215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15224 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #15206, #15211 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15214 `Ca <- (ID<=4, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #15909 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15844 `Ca <- (Al<=0.4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #15234 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15241 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #15248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15243 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #15686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15256 `Ca <- (Ba<=0, ID<=2, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #15577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15264 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #15685, #15724, #15726 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15343 `Ca <- (ID<=3, K<=1.2, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15270, #15670, #15672, #15755 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15447 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #15277, #15882 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #15389, #15541 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #15372, #15379, #15382, #15635 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15361 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #15360, #15385 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15365 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15366 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #15618 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15368 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #15400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15373 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #15376, #15645 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15381 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Na<=0.8, Si<=0.1) [RHS<=1]` | #15387, #15388, #15402, #15644 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15390 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.7, Si<=0.3) [RHS<=1]` | #15468, #15636 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15396 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #15398, #15399, #15640 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15409 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #15526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15414 `Ca <- (Al<=0.4, Ba<=0, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #15418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15431 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1]` | #15432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15464 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #15476, #15491 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15479 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #15480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15503 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #15520, #15769 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15752 `Ca <- (Ba<=0, ID<=12, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #15509 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15753 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #15510, #15511 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15515 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #15763, #15786 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15827 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #15528 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15534 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=1.2, Type<=0) [RHS<=1]` | #15535, #15536, #15540 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15538 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=1]` | #15633, #15649 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15539 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15634, #15646 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15583 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15586 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #15705, #15809, #15811 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15611 `Ca <- (Al<=0.5, Ba<=1, ID<=12, K<=0.2, Mg<=1, Si<=0.3) [RHS<=1]` | #15612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15630 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.7, Type<=0) [RHS<=1]` | #15631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15669 `Ca <- (ID<=1, K<=1.2, Na<=0.4, Si<=0.9) [RHS<=1]` | #15850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15674 `Ca <- (Ba<=1, ID<=12, K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=1]` | #15693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15688 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15689 `Ca <- (Ba<=0, ID<=8, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #15692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15793 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15701 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15799 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=1) [RHS<=1]` | #15703 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15815 `Ca <- (Al<=0.1, Ba<=1, K<=1.2, Mg<=0.2, Na<=0.3) [RHS<=1]` | #15706, #15816 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15723 `Ca <- (Al<=0.6, Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8) [RHS<=1]` | #15714, #15730 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15719 `Ca <- (Al<=1.2, Ba<=1, ID<=12, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15729 `Ca <- (Al<=0.5, Ba<=0, ID<=10, K<=0.2, Mg<=1, Na<=1.2, Si<=0.6) [RHS<=1]` | #15733, #15740, #15741 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15845 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #15817 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #15824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15884 `Ca <- (Al<=0.1, K<=0.4, Mg<=1.1, Si<=0.9, Type<=0) [RHS<=1]` | #15869, #15890 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15872 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15873, #15903 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16126 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #15920, #16051, #16060 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16106 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #15924, #15957, #15979, #15980, #16402, #16483 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #15930 `Ca <- (Al<=0.8, ID<=10, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0]` | #16413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16445 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #16150, #16155, #16222, #16223, #16225, #16228, #16236, #16237, #16239, #16246, #16450 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16153 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=0]` | #16160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16232 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #16154, #16238 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16162 `Ca <- (Al<=0.4, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #16163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16359 `Ca <- (Ba<=0, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16406 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #16412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16426 `Ca <- (ID<=1, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #16429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16498 `Ba <- (Ca<=12) [RHS<=3]` | #16496, #16500, #16501, #16502, #16504 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532, #16546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16619 `Ba <- (K<=0.9, Na<=0.9, Si<=0) [RHS<=2]` | #16507, #16545 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16528 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #16508, #16801 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16509 `Ba <- (Al<=0, Na<=1.2, Si<=0.7) [RHS<=2]` | #16657 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16534, #16568, #16604, #16773 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16834 `Ba <- (Ca<=4, Na<=0, Si<=1.2) [RHS<=2]` | #16511, #16669 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16798 `Ba <- (Al<=0.1, K<=0.7, Na<=1.2) [RHS<=2]` | #16515, #16520, #16521, #16523 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16519, #16636, #16662, #16684, #16764, #16769, #16790, #16792 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16573 `Ba <- (K<=1.1, Na<=0.2, Type<=4) [RHS<=2]` | #16522, #16571, #16747 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16643 `Ba <- (Al<=0.4, K<=1.2, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16525, #16583 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16679 `Ba <- (Al<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #16529, #16638, #16774 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16530, #16602, #16603, #16804, #16816 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16533 `Ba <- (Al<=0, Si<=1.2, Type<=1) [RHS<=2]` | #16599, #16826, #16829 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16535, #16538, #16541, #16575, #16627, #16642, #16646, #16647, #16749, #16754, #16782, #16807, #16808, #16811 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16755 `Ba <- (K<=1.2, Mg<=0.9, Na<=0.9, Si<=1.2) [RHS<=2]` | #16536, #16582, #16637, #16706, #16786 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16537, #16639, #16713 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16539 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #16671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609, #16694 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16542 `Ba <- (Ca<=1, K<=0.8, Na<=1, Si<=0.3) [RHS<=2]` | #16630, #16665 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16616 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #16543, #16544, #16614, #16618, #16715, #16751, #16840, #16841 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #16548 `Ba <- (Al<=0.5, K<=1.2, Na<=1, Si<=0.5, Type<=3) [RHS<=2]` | #16628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16557 `Ba <- (Al<=0.5, K<=0.8, Na<=1.2, Si<=1.2, Type<=3) [RHS<=2]` | #16549, #16560, #16561, #16721, #16724 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16710 `Ba <- (K<=1.2, Na<=0.6, Si<=1.2, Type<=4) [RHS<=2]` | #16550 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16563, #16576, #16607, #16623, #16750, #16785 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16553, #16565, #16653, #16664, #16707, #16709, #16813 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #16554 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.7, Type<=4) [RHS<=2]` | #16562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16654 `Ba <- (Al<=0.2, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #16555, #16632, #16685, #16689, #16722, #16762 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16723, #16725, #16726 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16558 `Ba <- (Al<=0.3, K<=1.2, Na<=0.8, Si<=1.2, Type<=4) [RHS<=2]` | #16559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16564, #16578, #16624, #16708, #16817 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16566 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16626, #16634 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16818 `Ba <- (K<=0.8, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16569, #16579, #16600, #16631, #16700, #16714, #16728 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16699 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #16570, #16660, #16661, #16698, #16702, #16772, #16776 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16849 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #16574, #16591, #16739, #16765, #16796, #16847 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16729 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #16577, #16730 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16716 `Ba <- (Ca<=4, Mg<=1.2, Na<=0.1) [RHS<=2]` | #16580, #16675 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16763 `Ba <- (Al<=0.2, Ca<=1, K<=0.7, Si<=1.2) [RHS<=2]` | #16581, #16658, #16778, #16805, #16825, #16831 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16610, #16629, #16686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16687 `Ba <- (Al<=0.2, K<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #16586, #16690 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16587 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #16611, #16701 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16588 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16696 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #16589, #16621, #16693, #16695 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16592 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #16771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16746 `Ba <- (Al<=0.1, Ca<=1, Mg<=1.2) [RHS<=2]` | #16593, #16598, #16644, #16645, #16659, #16678, #16719, #16720, #16756, #16767, #16791, #16809, #16810, #16830, #16851 | condizione ridondante × 10; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16820 `Ba <- (K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16594, #16601, #16606, #16608, #16617, #16620, #16731, #16777, #16781, #16788, #16814, #16819, #16839, #16852 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16595 `Ba <- (Ca<=2, ID<=12, Si<=0.7) [RHS<=2]` | #16597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16848 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #16605, #16672, #16733 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16612 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #16803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16712 `Ba <- (K<=1.1, Na<=0.8, Si<=1.2, Type<=4) [RHS<=2]` | #16633, #16656, #16705 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16635, #16651, #16752, #16753, #16784, #16787 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16824 `Ba <- (Al<=0.2, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=2]` | #16640, #16806 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16681 `Ba <- (ID<=12, K<=0.4, Si<=1.2) [RHS<=2]` | #16663 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16670 `Ba <- (Na<=1.2, Si<=0, Type<=4) [RHS<=2]` | #16815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16676 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #16677, #16683, #16691, #16692, #16761, #16799 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16797 `Ba <- (Al<=0.2, K<=0.9, Na<=0.4) [RHS<=2]` | #16703, #16760 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16735 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #16717, #16738 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16748 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16737 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16741 `Ba <- (Al<=1, ID<=12, Si<=1.2) [RHS<=2]` | #16837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16783 `Ba <- (Ca<=3, ID<=12, K<=0.1) [RHS<=2]` | #16745, #16758, #16821 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16780 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16802 `Ba <- (Al<=0.4, K<=0.1, Na<=1.2) [RHS<=2]` | #16794, #16795 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16853 `Ba <- (Al<=0.8, ID<=8, Na<=0) [RHS<=1]` | #16854, #17335, #17574 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16855 `Ba <- (Al<=0.8, ID<=4, Na<=0.1) [RHS<=1]` | #16965 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17409, #17427, #17486 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16939, #17045, #17051 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16860, #16883, #16899, #16940, #16974, #17265, #17328, #17330, #17412, #17416, #17417, #17464 | condizione ridondante × 12 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16909 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #16862, #16914, #16971, #17112, #17113, #17209, #17399, #17490 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #17065 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #16951, #17053, #17232, #17235, #17240, #17305, #17543 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16960 `Ba <- (Al<=0.4, ID<=11, Mg<=1, Na<=0.5) [RHS<=1]` | #16864, #16866, #16981, #17058, #17247, #17546 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16879 `Ba <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.1) [RHS<=1]` | #16865, #16934, #16963, #16968, #17060, #17073, #17250, #17252, #17395 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17352 `Ba <- (ID<=12, K<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16867, #16868, #16869 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #17153, #17422, #17565 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17156 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #16872, #17332, #17569 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17154 `Ba <- (K<=0.9, Na<=0.6, Si<=0) [RHS<=1]` | #16875, #17091, #17109, #17155, #17313, #17333, #17334, #17386, #17510 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16877 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #17309 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16880 `Ba <- (Ca<=2, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=1]` | #16956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16881 `Ba <- (Ca<=1, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #16882, #17284, #17396 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #16884, #16885, #16886, #16887, #16907, #16927, #16972, #17013, #17029, #17032, #17043, #17120, #17127, #17128, #17129, #17130, #17131, #17132, #17133, #17137, #17138, #17139, #17159, #17160, #17161, #17162, #17163, #17166, #17180, #17181, #17194, #17196, #17198, #17266, #17267, #17300, #17345, #17358, #17359, #17360, #17362, #17363, #17368, #17421, #17445, #17446, #17452, #17457, #17458, #17465, #17466, #17472, #17497, #17516 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17531 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #16888, #17273 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17323 `Ba <- (Al<=0.1, Ca<=0, Na<=1.2) [RHS<=1]` | #16891, #16892, #17024, #17078, #17117, #17201, #17202, #17355, #17356, #17415, #17436, #17474, #17498, #17518 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16893 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #17456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16895, #16896, #16938, #17495 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17014 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #16898, #16948, #17453, #17500, #17502 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16900 `Ba <- (ID<=10, K<=1.2, Mg<=0.3, Si<=0.2) [RHS<=1]` | #16987, #17389 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16901 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #17193, #17525 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16902 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17191, #17192, #17513 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17471 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #16903, #16920, #17271, #17552 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17110 `Ba <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=1]` | #16905, #17205 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #16915, #16944, #16973, #17004, #17213, #17317, #17462, #17589 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #16908 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #17010 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16911, #16913, #16975, #17079, #17082, #17084, #17085, #17090, #17098, #17114, #17218, #17331, #17580, #17582, #17583, #17584, #17591 | condizione ridondante × 17 |
| RHS=Ba, soglia 1 | #17506 `Ba <- (Al<=0.3, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #16912, #17046, #17212, #17507 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17044, #17314, #17320 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16921 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #16922, #17197, #17269, #17311, #17481 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16923 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #17435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17468 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #16924, #16941, #16943, #17135, #17136, #17140, #17185, #17270, #17315, #17381, #17469 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16925 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #17312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16926, #17143, #17572 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17394 `Ba <- (Al<=1.2, ID<=11, K<=0.6, Mg<=1.2, Na<=0.5) [RHS<=1]` | #16929, #17188, #17274, #17392 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #17538 `Ba <- (Al<=0.7, ID<=6, K<=0.6, Si<=1.2) [RHS<=1]` | #16930, #17255 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16931, #16932, #16933, #16976, #16982, #16993, #17535, #17539, #17540, #17541, #17542 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #17239 `Ba <- (Al<=0.7, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #16935, #17071, #17242 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16936, #16988, #17532 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17080 `Ba <- (K<=0.8, Mg<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16937, #17087, #17100, #17101, #17102, #17581, #17586, #17587, #17588 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16942, #16945, #17003, #17008, #17553, #17554 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17575 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #16950, #17064, #17231, #17253, #17401 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16952 `Ba <- (Al<=0.4, ID<=10, Mg<=1, Na<=0.6) [RHS<=1]` | #17237, #17544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17068 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=1.2) [RHS<=1]` | #16953, #17224, #17225, #17226, #17233 | sbilanciata × 5 |
| RHS=Ba, soglia 1 | #17487 `Ba <- (ID<=9, K<=1.2, Na<=0.4, Si<=1.2) [RHS<=1]` | #16954, #16955, #17052, #17069, #17229, #17234, #17303, #17454, #17545 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16957 `Ba <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17186, #17390, #17393 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17243 `Ba <- (Al<=0.2, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1]` | #16958, #17337 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16959 `Ba <- (Al<=0.4, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #17245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16961 `Ba <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.5) [RHS<=1]` | #16962, #17246, #17339 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16964, #17251, #17550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16967 `Ba <- (Al<=0.5, ID<=11, Mg<=1.2, Na<=0.2) [RHS<=1]` | #17059, #17072, #17230, #17455 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16969 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #17348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17279 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.2) [RHS<=1]` | #16970, #17519 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977, #17190 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17514 `Ba <- (Ca<=1, ID<=12, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16978, #16979, #16980, #16984, #16985, #16986, #17388 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #16989 `Ba <- (Al<=0.1, ID<=4, Na<=1.2, Type<=0) [RHS<=1]` | #17227, #17336 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17425 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #16990, #17228, #17578 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17254 `Ba <- (Al<=0.7, Ca<=1, ID<=12, Si<=0.4) [RHS<=1]` | #16991, #16995, #17067, #17262, #17479 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17095 `Ba <- (Ca<=0, ID<=12, Si<=0.5) [RHS<=1]` | #16992, #17056, #17057, #17074, #17075, #17076, #17096, #17259, #17260, #17261, #17477, #17579 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16994, #17275, #17536, #17537 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16996 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #16997, #17249 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #16998 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17408 `Ba <- (Al<=0.1, ID<=10, Si<=1.2) [RHS<=1]` | #16999 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17002 `Ba <- (Al<=1.2, K<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=1]` | #17009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17343 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #17005, #17222, #17287, #17418 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17006 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.4, Na<=0.4, Si<=0.5) [RHS<=1]` | #17011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17007 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17104 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17509, #17555, #17567 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17210, #17501 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #17017, #17019, #17316 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17018 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #17183 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17145 `Ba <- (Al<=0.4, K<=0.3, Mg<=1.2, Si<=0.1) [RHS<=1]` | #17021, #17184, #17215, #17318 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17023 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1]` | #17441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17561 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #17025, #17116, #17174 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17028 `Ba <- (Al<=0.2, Ca<=0, Na<=1.2, Si<=0.9) [RHS<=1]` | #17031, #17123, #17124, #17125, #17126, #17175, #17177, #17374, #17376, #17448 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17325 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #17030, #17134, #17165, #17199, #17361, #17447 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17562 `Ba <- (Ca<=0, Na<=0.8, Si<=0.3) [RHS<=1]` | #17033, #17035, #17171, #17370, #17470 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17520 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #17034, #17037, #17039, #17118, #17119, #17121, #17122, #17164, #17167, #17168, #17169, #17170, #17173, #17176, #17178, #17179, #17182, #17195, #17268, #17364, #17365, #17366, #17367, #17369, #17371, #17372, #17373, #17375, #17377, #17378, #17379, #17380, #17467 | condizione ridondante × 33 |
| RHS=Ba, soglia 1 | #17327 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #17038, #17040, #17041, #17302, #17420, #17449, #17451, #17459, #17560 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17324 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #17042, #17301, #17444, #17450 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17505 `Ba <- (Al<=0.6, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17049 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17050 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #17054, #17063, #17150, #17152, #17257, #17306, #17351, #17480 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #17055, #17062, #17264 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17248 `Ba <- (Al<=0.2, ID<=12, Na<=0.5, Si<=0.5) [RHS<=1]` | #17061, #17549 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17088 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17106, #17503 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17347 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=1]` | #17083, #17108, #17329, #17419, #17493 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17092 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #17111, #17141, #17144 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17157 `Ba <- (K<=0, Na<=1.2, Si<=0) [RHS<=1]` | #17093, #17293, #17387, #17571 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17295, #17400 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17115 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17147 `Ba <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #17206, #17508 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17383 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #17148, #17220, #17272, #17478, #17534 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17149 `Ba <- (Al<=0.1, ID<=10, Mg<=1.2) [RHS<=1]` | #17219, #17527 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17263 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #17151 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17563 `Ba <- (Ca<=0, Na<=1, Si<=0.1) [RHS<=1]` | #17172, #17200 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17429 `Ba <- (ID<=9, K<=0.1, Na<=1.2) [RHS<=1]` | #17187, #17211, #17221, #17282, #17342, #17530 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17431 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #17189, #17391, #17488, #17489 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17207, #17353, #17442, #17517 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17294 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #17214, #17440 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17216 `Ba <- (Al<=1.1, K<=0, Si<=0.1, Type<=4) [RHS<=1]` | #17217, #17310, #17434 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17256 `Ba <- (Al<=0.3, Ca<=3, ID<=10, Si<=1.2) [RHS<=1]` | #17524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #17357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17428 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #17280, #17299, #17576, #17577 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #17281, #17341 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17340 `Ba <- (Al<=1.2, ID<=11, K<=0.6, Na<=0.5) [RHS<=1]` | #17283, #17384 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17430 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #17285 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17286 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #17547, #17548 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #17485 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17298 `Ba <- (ID<=10, K<=1.2, Mg<=1.2, Na<=0.1) [RHS<=1]` | #17484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17344 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #17483 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #17398 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17410 `Ba <- (ID<=8, K<=0.1, Mg<=1.2) [RHS<=1]` | #17475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17511 `Ba <- (Ca<=2, ID<=2, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17512 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #17523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17533 `Ba <- (Al<=0.1, Ca<=1, ID<=12, K<=0.2) [RHS<=1]` | #17528, #17551 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17592 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #17760, #17833 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17596 `Ba <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #17597, #17612, #17805 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17598 `Ba <- (Al<=0.3, ID<=5, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17672, #17734 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17735 `Ba <- (Al<=0.2, Ca<=3, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0]` | #17599, #17670, #17731, #17856 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17601 `Ba <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0]` | #17842 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17602 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #17715, #17766, #17837 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17604 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #17729, #17818, #17840 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17608 `Ba <- (ID<=2, K<=1.2, Si<=0) [RHS<=0]` | #17752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17609 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #17632, #17633, #17644, #17656, #17761, #17783, #17852, #17858, #17859, #17874 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17610, #17639, #17658, #17669, #17679, #17682, #17683, #17702, #17713, #17778, #17808, #17890 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17704 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #17611, #17650, #17746, #17747, #17759 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17618 `Ba <- (Al<=0.2, K<=0.3, Na<=0.8, Si<=0) [RHS<=0]` | #17621, #17723, #17779, #17838 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #17619 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #17841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17620 `Ba <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #17705, #17709, #17728, #17762, #17822, #17823, #17832, #17836 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17624 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #17684, #17685, #17714, #17757, #17774, #17886 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17645 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #17879, #17888 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17857 `Ba <- (Al<=0.1, ID<=12, Na<=0.1, Si<=0.6) [RHS<=0]` | #17657, #17678, #17736, #17798 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #17662 `Ba <- (Al<=0, ID<=9, K<=1.2, Mg<=0.6, Na<=0.8) [RHS<=0]` | #17699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17665 `Ba <- (Al<=0.2, ID<=8, K<=1.2, Na<=0.8, Si<=0.1) [RHS<=0]` | #17666, #17694, #17730, #17786 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #17667 `Ba <- (Al<=0.3, ID<=6, K<=1.2, Na<=0.8, Si<=0.1) [RHS<=0]` | #17695, #17732, #17787 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17668 `Ba <- (Al<=0.3, ID<=9, K<=1.2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17733, #17855 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17806 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.8) [RHS<=0]` | #17671, #17697 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17686 `Ba <- (Al<=0.3, ID<=3, Mg<=1.2, Na<=0) [RHS<=0]` | #17864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17781 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #17687, #17707, #17834, #17853 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17689 `Ba <- (Al<=0.3, Ca<=1, ID<=6, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=0]` | #17692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17696 `Ba <- (Al<=0.5, ID<=2, K<=1.2, Mg<=0.2, Si<=0.1) [RHS<=0]` | #17690, #17693, #17788 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17750, #17873 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17881 `Ba <- (Al<=0.1, Ca<=1, ID<=12, Si<=0.1) [RHS<=0]` | #17795 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17810 `Ba <- (Al<=0.3, ID<=2, K<=1.2, Si<=0.1) [RHS<=0]` | #17883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17869 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #17870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #17894 `Fe <- (Ca<=12) [RHS<=1]` | #17892, #17895, #17896, #17897, #17898, #17900 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #18015 `Fe <- (Al<=0.2, ID<=11, K<=0.7) [RHS<=0]` | #17902, #17982, #18016, #18139 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18062 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #17903, #17952, #18017 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17904, #17953, #18018 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #18102, #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17906 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #18168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17908 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #17907, #18037 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17909 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #17913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17910 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #17962, #18107, #18147 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17911 `Fe <- (Al<=0.5, Na<=0.8, Si<=0.2) [RHS<=0]` | #17928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17999 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #17912, #18153 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17940 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #17914, #17927, #17945, #18043 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17996 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #17915, #18152 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17917 `Fe <- (Mg<=0.1, Na<=1.2) [RHS<=0]` | #18113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17980 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17947 `Fe <- (Al<=0.7, Mg<=1.2, Si<=0.1) [RHS<=0]` | #17919, #17930, #17942 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17920 `Fe <- (Mg<=1.2, Si<=0.4, Type<=0) [RHS<=0]` | #18132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17925 `Fe <- (Al<=0.2, Na<=1.2, Type<=2) [RHS<=0]` | #17921, #18005, #18020, #18021 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17922, #17950, #18047, #18093, #18095 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18084 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #17931, #17951 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18002 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #17932, #17933, #17937, #17955, #17977, #18116, #18151, #18155 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17934 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #17986 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17935 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #18087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17938 `Fe <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0]` | #18029, #18100, #18146 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17941 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #17946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18041 `Fe <- (Al<=0.2, Mg<=1.2, Na<=1.2) [RHS<=0]` | #17943, #18054, #18104 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18039 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #17948, #17988, #18059, #18069, #18138 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #17993 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #17949 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #17954, #18003, #18031, #18115 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #17956, #18051, #18103, #18122, #18124, #18126, #18128, #18143, #18173 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18086 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #17957, #17970, #18045, #18123 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18050 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #17958, #18057, #18127, #18172 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #17959, #17972, #18046 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17960 `Fe <- (Al<=0.5, ID<=9, Si<=0.7, Type<=0) [RHS<=0]` | #18024, #18144 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18023 `Fe <- (Al<=0.5, ID<=12, Na<=1.2, Si<=0.4) [RHS<=0]` | #17961, #18142 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18036 `Fe <- (Na<=0, Si<=1.2, Type<=1) [RHS<=0]` | #17966, #17967, #18004 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18025 `Fe <- (Al<=0.4, ID<=9, Na<=1.2, Si<=0.7) [RHS<=0]` | #17968 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17969 `Fe <- (Ca<=1, ID<=9, Na<=0.8, Si<=1.2) [RHS<=0]` | #17971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18171 `Fe <- (ID<=12, Na<=0.4, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18083 `Fe <- (ID<=12, Mg<=1.2, Si<=0.1) [RHS<=0]` | #17975, #18075 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18130 `Fe <- (Mg<=1.2, Na<=0.8, Si<=0.4) [RHS<=0]` | #17976, #17987, #18134, #18136, #18148 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17978 `Fe <- (Al<=0.5, Na<=1.2, Si<=0.4, Type<=2) [RHS<=0]` | #18022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17979, #18117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18013 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.2, Na<=1.2) [RHS<=0]` | #17989, #18097, #18108 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #18081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17992 `Fe <- (Al<=0.4, ID<=6, Mg<=1.2) [RHS<=0]` | #18030 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #18026, #18145 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17995 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #18014, #18112 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #17997, #18053 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #18101 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18055 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #18011, #18080 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18118 `Fe <- (Ca<=1, ID<=5, K<=0.7) [RHS<=0]` | #18027, #18120, #18163 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18091 `Fe <- (ID<=4, Mg<=0.7, Na<=1.2) [RHS<=0]` | #18028, #18165 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18082 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #18032, #18099 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18089 `Fe <- (Al<=0, Mg<=1.2) [RHS<=0]` | #18040, #18174 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18042 `Fe <- (Al<=0.4, K<=0, Si<=1.2) [RHS<=0]` | #18129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18044 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #18052, #18157 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18067, #18135 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18071 `Fe <- (Al<=0.2, ID<=12, Si<=0.5) [RHS<=0]` | #18141 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18090 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #18140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #18133, #18149 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18119 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #18121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18169 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #18125, #18166 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 6 | #18176 `Type <- (Mg<=1.2) [RHS<=6]` | #18178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #18182 `Type <- (RI<=1.2) [RHS<=6]` | #18177, #18179, #18180, #18181, #18183, #18184 | sbilanciata × 6 |
| RHS=Type, soglia 5 | #18197 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18186, #18188, #18195, #18200 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #18187 `Type <- (Al<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18193, #18196 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #18189 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #18194, #18201 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18350 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18332 `Type <- (ID<=3, K<=1, Na<=0.8) [RHS<=1]` | #18308, #18314, #18335, #18346, #18454 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18405 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #18309, #18324, #18327, #18357, #18434 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #18310 `Type <- (Al<=1.2, ID<=7, Na<=0.5) [RHS<=1]` | #18329, #18344, #18443, #18455 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18311 `Type <- (Al<=1.2, ID<=8, Na<=0.3) [RHS<=1]` | #18330, #18345, #18446 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #18312 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #18336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18404 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #18313, #18328, #18343, #18430 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18318, #18381, #18417, #18418, #18440 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18319 `Type <- (Al<=0.1, ID<=6, Na<=1.2) [RHS<=1]` | #18321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18365 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #18325, #18435 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18326 `Type <- (Al<=0.1, Ca<=1, ID<=12) [RHS<=1]` | #18416 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18334 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #18355, #18374, #18375, #18377, #18378 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18410 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #18337, #18360, #18366, #18368, #18415, #18426, #18437, #18439, #18449, #18450 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Type, soglia 1 | #18433 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #18339 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18421 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #18340, #18383, #18425 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18341 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #18364, #18385, #18406, #18420 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18348 `Type <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.5) [RHS<=1]` | #18349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18428 `Type <- (Al<=0.2, Ca<=2, ID<=12, Si<=0.6) [RHS<=1]` | #18351 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18352 `Type <- (ID<=3, K<=0.3, Si<=1.2) [RHS<=1]` | #18409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18353 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #18411, #18412 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18394, #18419 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18359 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #18438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18361 `Type <- (Ca<=1, ID<=9, Na<=0.5, Si<=1.2) [RHS<=1]` | #18444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18423, #18424 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18447 `Type <- (ID<=9, Na<=0.1, Si<=0.8) [RHS<=1]` | #18367 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18431 `Type <- (Ca<=2, ID<=7, Na<=0.5) [RHS<=1]` | #18371 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18373 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #18392, #18398 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18388 `Type <- (Al<=0.1, Ca<=2, ID<=12, K<=0) [RHS<=1]` | #18390, #18391, #18393, #18396 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #18451 `Type <- (ID<=9, Na<=0.6, Si<=0.2) [RHS<=1]` | #18389 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18399 `Type <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.5, Si<=0.8) [RHS<=1]` | #18400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18414 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #18441, #18442 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18429 `Type <- (Al<=0.5, Ca<=2, ID<=9, Si<=0.4) [RHS<=1]` | #18427, #18445 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18456 `Type <- (Ca<=1, ID<=12, Mg<=1.2) [RHS<=1]` | #18457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18460 `Type <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=0]` | #18501, #18533, #18610, #18638, #18712, #18732, #18738 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18629 `Type <- (ID<=1, K<=1.2, Na<=0.7) [RHS<=0]` | #18461, #18502, #18582, #18611, #18733 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Type, soglia 0 | #18463 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #18508, #18630, #18714 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18520 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #18464, #18631, #18718 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18466 `Type <- (Al<=1.2, ID<=2, Na<=0.2) [RHS<=0]` | #18503, #18583, #18613, #18639, #18717, #18743 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18490 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #18467, #18470, #18514, #18554, #18556, #18557, #18564, #18566, #18567, #18569, #18619, #18658, #18687 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18612 `Type <- (ID<=2, Mg<=0, Na<=0.7) [RHS<=0]` | #18471, #18476, #18477, #18484, #18485, #18491, #18492, #18504, #18594, #18595, #18602, #18729 | condizione ridondante × 12 |
| RHS=Type, soglia 0 | #18475 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18483, #18500, #18597, #18598, #18599 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #18478 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #18486, #18528, #18625, #18656 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18626 `Type <- (ID<=1, K<=0.4, Na<=0.9) [RHS<=0]` | #18496, #18579, #18648, #18704, #18723 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18647 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #18534, #18536, #18580, #18581, #18621, #18635, #18701, #18710, #18726, #18727, #18728, #18731 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18573 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #18663, #18713 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18633 `Type <- (ID<=2, K<=1.2, Na<=0.2) [RHS<=0]` | #18596, #18600, #18693, #18694 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18721 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #18615 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18628 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #18739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18740 `Type <- (Ca<=1, ID<=3, Na<=0.2) [RHS<=0]` | #18634 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18716 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #18650, #18736 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16497 | `Ba <- (Na<=1.2) [RHS<=3]` | 1718 |
| 16500 | `Ba <- (K<=1.2) [RHS<=3]` | 2108 |

Copertura: Cov(A→B) = 93.13%, Cov(B→A) = 76.82%; il minimo è 76.82%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 10495 regole riduce il termine quadratico di circa **3.2 volte** ((18747/10495)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6343 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_3/soglia_12/rfd_potate_glass_107_3_soglia_12.csv`
