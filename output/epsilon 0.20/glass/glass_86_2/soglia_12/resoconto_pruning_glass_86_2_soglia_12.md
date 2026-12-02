# Potatura semantica delle RFD — glass_86_2, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_86_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 9231 |
| RFD rimosse | 9516 |
| Riduzione | 50.8% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 9231 |
| Cluster con più di una RFD | 2535 |
| Cluster da una sola RFD | 6696 |
| RFD con donor set vuoto (non fuse) | 5391 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.12x |

## Lettura del risultato

La riduzione è 50.8% (9516 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2535 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 12 regole; rappresentante scelta: #11485 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.5, Type<=4) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11309 | `Ca <- (Ba<=2, K<=1.2, Mg<=1.2, Si<=0.5, Type<=4) [RHS<=4]` | 5 | 507 | 0.4050 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 11331 | `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | 4 | 526 | 1.3902 | 0.1056 | sbilanciata (somma distanze 1.3902 contro 0.3925) |
| 11485 | `Ca <- (K<=0.8, Mg<=1.2, Si<=0.5, Type<=4) [RHS<=4]` | 4 | 545 | 0.3925 | 0.0000 | **rappresentante** |

La regola #11309 ha 5 attributi LHS contro 4 di #11485, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.6. Cluster di 44 regole; rappresentante scelta: #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 8777 | `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | 3 | 4 | 0.0000 | 0.0000 | **rappresentante** |
| 9287 | `K <- (Ca<=1, Mg<=1.2, Si<=0) [RHS<=0.6]` | 3 | 7 | 0.5333 | 0.0000 | sbilanciata (somma distanze 0.5333 contro 0.0000) |
| 9655 | `K <- (Ca<=2, Na<=0.3, Si<=0) [RHS<=0.6]` | 3 | 5 | 3.4667 | 0.0000 | sbilanciata (somma distanze 3.4667 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #8777 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #9655 (3.4667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #12 `Na <- (Ca<=0, Mg<=1, Si<=0) [RHS<=1.2]` | #17, #18, #19, #20, #40, #44, #53, #54, #60, #68, #69, #72, #73, #74, #75, #76, #77, #88, #91, #98, #99, #101, #103, #136, #138, #143, #145, #149, #151, #154, #157, #160, #166, #171, #174, #181, #186, #188, #189, #191, #198, #205, #213, #222, #227, #228, #248, #250, #252, #255, #262, #264, #266, #271, #283, #292 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #231 `Na <- (Al<=0.1, ID<=3, K<=0.1, Si<=0.9) [RHS<=1.2]` | #13, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #14 `Na <- (Ba<=2, ID<=3, Mg<=0, Si<=0.3) [RHS<=1.2]` | #201, #217 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #49, #93 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #87 `Na <- (Al<=0, ID<=3, Si<=1.2) [RHS<=1.2]` | #21, #105, #124, #230, #233, #253 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #52 `Na <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1.2]` | #22, #112, #175 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #170 `Na <- (Ca<=1, ID<=3, Mg<=0, Si<=1) [RHS<=1.2]` | #24, #29, #32, #108, #120, #202, #207 | condizione ridondante × 7 |
| RHS=Na, soglia 1.2 | #95 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #25, #31 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #147 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #26, #27, #65, #78, #104, #155, #158 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #62 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1.2]` | #28, #58 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #30, #39, #132, #141, #206, #225, #243, #260, #281, #282 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #33, #46, #126, #200, #209, #210, #224, #234, #259, #277, #280 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Na, soglia 1.2 | #235 `Na <- (Al<=0.7, ID<=3, K<=0.1, Si<=0.3) [RHS<=1.2]` | #34, #114, #118, #130 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #236 `Na <- (Al<=0.8, ID<=3, K<=0, Si<=0.6) [RHS<=1.2]` | #35, #110, #121, #135 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #131 `Na <- (Ca<=2, ID<=3, K<=0.4, Si<=0.2) [RHS<=1.2]` | #36, #238 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #37 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #128 `Na <- (Ca<=1, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.2]` | #38, #55, #117, #245 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #122 `Na <- (ID<=12, K<=0.4, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.2]` | #41, #47, #113, #278 | sbilanciata × 4 |
| RHS=Na, soglia 1.2 | #42 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #232 `Na <- (Al<=0.1, ID<=3, K<=0, Si<=1.2) [RHS<=1.2]` | #45, #240, #256, #258 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #97 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #48 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #50 `Na <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #51 `Na <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1.2]` | #115, #127, #212 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #57 `Na <- (Ca<=0, ID<=3, K<=0.4, Mg<=1.2, Si<=1) [RHS<=1.2]` | #67, #81 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #59 `Na <- (Ca<=1, ID<=9, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #82 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #61, #214 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #63 `Na <- (Ca<=2, ID<=1, K<=0.5, Mg<=0.1, Si<=1) [RHS<=1.2]` | #261, #293 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #150 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #70, #161, #178 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #71 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #106 `Na <- (Al<=0.2, ID<=3, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #79, #80 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #84 `Na <- (Al<=0, ID<=12, Si<=0.3) [RHS<=1.2]` | #237, #267 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #216, #221 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #125 `Na <- (Al<=0, Ca<=0, ID<=5) [RHS<=1.2]` | #89, #96, #102, #137, #140, #144, #153, #156, #162, #169, #180, #184, #187, #190, #192, #204, #211, #215, #226, #239, #249, #251, #254, #257, #263, #265, #268, #279, #291 | condizione ridondante × 29 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #148, #197, #199, #276, #290 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #92 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.2) [RHS<=1.2]` | #119 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #94 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #246 `Na <- (Al<=0.8, ID<=5, K<=0.4, Si<=0.1) [RHS<=1.2]` | #116 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #139 `Na <- (Al<=0.1, Ca<=2, K<=0, Si<=0.1) [RHS<=1.2]` | #179, #274 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #142 `Na <- (Al<=0, Ca<=2, Si<=0.3, Type<=1) [RHS<=1.2]` | #165, #269 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #159 `Na <- (Ca<=1, K<=0, Mg<=0.1, Si<=0.1) [RHS<=1.2]` | #183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #168 `Na <- (Al<=0, Mg<=0.3, Si<=0.5, Type<=1) [RHS<=1.2]` | #285, #288, #289 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #185 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #196, #275 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #270 `Na <- (Al<=0, K<=0.3, Si<=0.5, Type<=0) [RHS<=1.2]` | #193, #273, #284, #286 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #272 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #194 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #218 `Na <- (Al<=0.2, ID<=12, Mg<=0, Si<=0.4) [RHS<=1.2]` | #203 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #241 `Na <- (Al<=0.7, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.2]` | #244, #247 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #294 `Na <- (ID<=12, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #297, #346 | sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #340 `Na <- (ID<=12, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #295, #299, #344, #354, #355, #356, #373, #379, #381, #399 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Na, soglia 1.1 | #296 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #380 `Na <- (Al<=0.1, ID<=1, K<=0, Si<=1.2) [RHS<=1.1]` | #298, #383 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #300, #341 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #310 `Na <- (ID<=5, Si<=0) [RHS<=1.1]` | #301, #302, #303, #306, #308, #312, #313, #319, #320, #323, #330, #333, #334, #338, #339, #348, #351, #352, #353, #369, #382, #387, #390, #392, #397, #407 | condizione ridondante × 26 |
| RHS=Na, soglia 1.1 | #359 `Na <- (Al<=0, Si<=0.1, Type<=1) [RHS<=1.1]` | #304, #311, #314, #315, #318, #322, #326, #336, #386, #396 | condizione ridondante × 10 |
| RHS=Na, soglia 1.1 | #343 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #305, #376, #377 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #307 `Na <- (Ca<=1, ID<=12, K<=0, Si<=0.1) [RHS<=1.1]` | #375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #316 `Na <- (ID<=12, K<=0.4, Si<=0) [RHS<=1.1]` | #332, #362, #402 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #321 `Na <- (Ca<=1, ID<=8, Si<=0) [RHS<=1.1]` | #324, #337, #347, #350, #357, #385, #389, #391, #394, #406, #408 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #327 `Na <- (Al<=0.3, Mg<=1.2, Si<=0, Type<=0) [RHS<=1.1]` | #329, #366, #398 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #328 `Na <- (Al<=0.1, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #365, #370 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #331 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #361, #400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #358 `Na <- (ID<=1, K<=0, Mg<=0, Si<=1.1) [RHS<=1.1]` | #393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #363 `Na <- (Al<=0.2, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.1]` | #372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #395 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #367, #368, #371, #403, #404, #405 | condizione ridondante × 6 |
| RHS=Na, soglia 1.1 | #374 `Na <- (Al<=0.8, ID<=1, K<=0, Si<=1.1) [RHS<=1.1]` | #384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #425 `Na <- (ID<=8, K<=0.2, Si<=0) [RHS<=1]` | #409, #423, #426, #429, #433, #436, #445, #455, #456, #457, #458 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #440 `Na <- (ID<=12, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #410, #412, #446 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #448 `Na <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434, #453 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1 | #450 `Na <- (Al<=0.6, ID<=12, K<=0, Si<=0.1) [RHS<=1]` | #415, #444 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #431 `Na <- (ID<=8, K<=0, Si<=0.1, Type<=0) [RHS<=1]` | #416, #441 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #417, #430, #435, #447 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Na, soglia 1 | #419 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #437, #451, #454 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1 | #422 `Na <- (Al<=0, Ba<=0, Si<=0.1, Type<=0) [RHS<=1]` | #428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #439 `Na <- (ID<=12, K<=0.2, Mg<=1.2, Si<=0) [RHS<=1]` | #443, #449, #452 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.9 | #471 `Na <- (ID<=4, K<=0.2, Si<=0) [RHS<=0.9]` | #459, #460, #461, #462, #467, #468, #473, #475, #476, #477, #479, #480, #481, #483, #486, #487, #488, #491, #492, #493, #499, #502, #503, #504, #505, #506, #507, #508, #509, #510, #511, #512, #513, #514 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #463 `Na <- (Al<=0.2, ID<=12, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #465, #470 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #464 `Na <- (Al<=0.7, ID<=7, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #466, #489, #490 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.9 | #474 `Na <- (ID<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #469, #494, #496, #497 | sbilanciata × 4 |
| RHS=Na, soglia 0.9 | #484 `Na <- (Al<=0.1, ID<=12, Mg<=1.2, Si<=0.1) [RHS<=0.9]` | #478, #495, #498 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #515 `Na <- (Al<=0.3, K<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.9]` | #516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #530 `Na <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.8]` | #517, #523, #525, #526, #527, #529, #531, #532, #533, #535, #536, #537, #538, #539, #540, #541, #542, #543, #545, #547, #548, #550, #553, #555, #557, #560, #563 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.8 | #520 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.2, Si<=0.1) [RHS<=0.8]` | #522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #551 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #524, #534, #549 | condizione ridondante × 3 |
| RHS=Na, soglia 0.8 | #528 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #558, #562 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #544 `Na <- (Al<=0.5, ID<=4, Mg<=0, Si<=0.1) [RHS<=0.8]` | #546, #554, #556, #559, #561 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #571 `Na <- (Al<=0, K<=0, Si<=0) [RHS<=0.7]` | #565, #566, #567, #568, #570, #572, #573, #574, #575, #576, #577, #581, #582, #584, #588, #590, #592, #594 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #569 `Na <- (Al<=0.1, ID<=5, Si<=0.1, Type<=0) [RHS<=0.7]` | #578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #585 `Na <- (Al<=0.1, ID<=8, Si<=0) [RHS<=0.7]` | #579, #580, #583, #589, #591, #593, #595 | condizione ridondante × 7 |
| RHS=Na, soglia 0.6 | #625 `Na <- (Al<=0, Ca<=0, Si<=0) [RHS<=0.6]` | #596, #597, #601, #604, #606, #608, #609, #610, #611, #612, #614, #616, #617, #619, #621, #624, #627, #629, #630, #634, #637 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.6 | #598 `Na <- (Al<=0.1, Mg<=0, Si<=0, Type<=0) [RHS<=0.6]` | #602, #605, #607, #623, #631, #633, #636, #639 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #599 `Na <- (Al<=0.3, ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #600, #603 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #618 `Na <- (ID<=7, K<=0, Si<=0) [RHS<=0.6]` | #613, #615, #620, #622, #626, #632, #635, #638 | condizione ridondante × 8 |
| RHS=Na, soglia 0.5 | #651 `Na <- (Al<=0, Ca<=0, K<=0, Si<=0) [RHS<=0.5]` | #640, #641, #642, #643, #644, #645, #646, #647, #648, #649, #650, #652, #653, #654, #655, #656, #658, #659, #660, #661, #662, #664, #665, #666, #668, #670, #672, #674, #675 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 0.5 | #663 `Na <- (Al<=0, ID<=9, K<=0, Si<=0) [RHS<=0.5]` | #657, #667, #669, #671, #673, #676 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.4 | #677 `Na <- (Al<=0, Mg<=0, Si<=0, Type<=0) [RHS<=0.4]` | #678, #679, #681, #682, #683 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 0.4 | #680 `Na <- (Al<=0.1, ID<=11, Mg<=0, Si<=0) [RHS<=0.4]` | #684 | condizione ridondante × 1 |
| RHS=Na, soglia 0.3 | #702 `Na <- (Al<=0, ID<=1, Si<=0.1) [RHS<=0.3]` | #685, #686, #687, #688, #689, #690, #691, #692, #693, #694, #695, #696, #697, #698, #699, #701 | condizione ridondante × 16 |
| RHS=Na, soglia 0.1 | #704 `Na <- (Al<=0, ID<=1, Si<=0) [RHS<=0.1]` | #703 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #739 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.2]` | #706, #755, #758, #759, #792, #797, #798, #799 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.2 | #724 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #745 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #732 `Mg <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1.2]` | #749, #787 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #750 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #766, #767, #768, #769, #778 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.2 | #753 `Mg <- (Al<=0, Ba<=0, Ca<=1, K<=0.3, Na<=1.2, Type<=0) [RHS<=1.2]` | #754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #813 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1.1]` | #814, #834, #835, #872, #895 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #823 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #824, #851 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #830 `Mg <- (Al<=0.9, Ca<=2, ID<=2, Na<=0.7, Si<=0.5) [RHS<=1.1]` | #891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #831 `Mg <- (Al<=0.3, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #833, #863, #867, #918 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #840 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #846, #876, #892 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.1 | #859 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #860, #906 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.1 | #916 `Mg <- (ID<=2, Na<=0.4, Si<=0.2) [RHS<=1.1]` | #894 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946, #1009 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #1015, #1098, #1112 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #921 `Mg <- (Al<=0.1, ID<=2, Na<=0.7) [RHS<=1]` | #999, #1067, #1111 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #922 `Mg <- (Al<=0.8, Ba<=0, Ca<=1, Na<=1, Si<=0, Type<=0) [RHS<=1]` | #923, #1072 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #954 `Mg <- (Al<=0.8, Ca<=0, ID<=12, Na<=0.6, Si<=0.6) [RHS<=1]` | #924, #925, #956, #958, #990, #1041, #1062, #1068, #1069, #1120 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #943, #1063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #952 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #963, #965, #969, #974, #985, #992, #1030, #1053 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #957, #998, #1014 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #967 `Mg <- (Al<=0.2, Ca<=0, K<=0.4, Na<=0.4, Si<=0.7) [RHS<=1]` | #975, #976, #981, #1044, #1045, #1046, #1047, #1048, #1052, #1055, #1060 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1 | #1104 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #986, #991 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #995 `Mg <- (Al<=0.5, ID<=1, K<=0) [RHS<=1]` | #1038, #1097 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #997, #1001, #1013, #1064 | condizione ridondante × 4 |
| RHS=Mg, soglia 1 | #1000 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1034 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2) [RHS<=1]` | #1036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1381 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1126, #1169, #1241 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #1128 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #1193, #1439 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1277 `Mg <- (Al<=0, ID<=9, Si<=0.2, Type<=0) [RHS<=0.9]` | #1132, #1393, #1394 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1134 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #1376, #1379 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1187 `Mg <- (Al<=0.5, Ca<=0, ID<=12, K<=0.1, Na<=0.5) [RHS<=0.9]` | #1141, #1142, #1143, #1144, #1159, #1170, #1171, #1172, #1173, #1225, #1226, #1227, #1228, #1229, #1230, #1291, #1292, #1293, #1294, #1295, #1299, #1327, #1328, #1329, #1435 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.9 | #1155 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #1192 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1178 `Mg <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1176, #1180 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1222 `Mg <- (Al<=0.3, ID<=11, K<=0, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1177, #1239, #1336, #1438, #1441 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1207 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #1179, #1188 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1203 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1205 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1209 `Mg <- (Al<=0.2, ID<=12, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1221, #1234 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1403 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #1215, #1311 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1216 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1218 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=0.9]` | #1312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1219 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #1220, #1317 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1223 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1245 `Mg <- (K<=0, Na<=0, Type<=0) [RHS<=0.9]` | #1236 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1270, #1300 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1308 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1271, #1313, #1314 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301, #1321 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #1397 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.5) [RHS<=0.9]` | #1316 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1318 `Mg <- (Al<=0.2, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1319 `Mg <- (Al<=0.3, Ca<=2, ID<=12, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1324 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1570 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1444, #1518, #1566, #1575, #1590, #1596, #1632, #1653, #1654, #1655 | sbilanciata × 7; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1445 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #1493, #1516, #1595, #1630, #1634 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1457 `Mg <- (K<=0, Na<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #1532, #1624 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1462 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #1484, #1492, #1495, #1511, #1512 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.8 | #1464 `Mg <- (Al<=0.6, ID<=8, K<=0.1, Na<=0) [RHS<=0.8]` | #1496 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1507 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #1467, #1623, #1649 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1576 `Mg <- (Ca<=0, ID<=7, Na<=0.6, Si<=0.2) [RHS<=0.8]` | #1468, #1469, #1471, #1472, #1473, #1475, #1476, #1477, #1478, #1481, #1486, #1497, #1523, #1524, #1525, #1526, #1528, #1529, #1556, #1563, #1564, #1578, #1579, #1580, #1581, #1582, #1584, #1585, #1586, #1588 | condizione ridondante × 30 |
| RHS=Mg, soglia 0.8 | #1489 `Mg <- (Al<=0.1, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.8]` | #1474 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1506 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #1656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1569 `Mg <- (Ca<=1, Na<=0.1, Si<=0, Type<=0) [RHS<=0.8]` | #1626, #1642, #1643 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1793 `Mg <- (Al<=0.5, Ca<=0, ID<=3, Na<=0.8) [RHS<=0.7]` | #1666, #1677, #1679, #1681, #1685, #1688, #1689, #1718, #1722, #1723, #1733, #1734, #1737, #1749, #1750, #1751, #1752, #1753, #1754 | condizione ridondante × 19 |
| RHS=Mg, soglia 0.7 | #1795 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #1668, #1771, #1790 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1717, #1748, #1758, #1787 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #1696 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0, Na<=0.3) [RHS<=0.7]` | #1703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1781 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #1698, #1783 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1710 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1772, #1782 | sbilanciata × 2 |
| RHS=Mg, soglia 0.7 | #1740 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1755, #1779 | sbilanciata × 2 |
| RHS=Mg, soglia 0.7 | #1744 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1747 `Mg <- (Ca<=1, ID<=3, Na<=0.4, Si<=0.1) [RHS<=0.7]` | #1785, #1788 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #1805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #1830 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.6 | #1887 `Mg <- (Ca<=0, ID<=7, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.6]` | #1806, #1810, #1831, #1832, #1834, #1835 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.5 | #2048 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #1894, #2043 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #1966 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #1895, #1936, #1944, #1945, #2015, #2023, #2026 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1896, #1997, #2003, #2017, #2044 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #2034 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #1900, #1950 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #1902 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #1915, #1941, #1948, #1949, #1951 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #1903 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1) [RHS<=0.5]` | #1905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2061 `Mg <- (Ca<=0, ID<=1, Na<=0.9) [RHS<=0.5]` | #1916, #1923, #1952, #1953, #1954, #1956, #1957, #1958, #1969, #1985, #1988, #1996, #1999, #2001, #2002, #2004, #2006, #2007, #2008, #2009, #2010, #2011, #2012, #2013, #2028, #2033, #2038, #2046, #2047, #2067 | condizione ridondante × 30 |
| RHS=Mg, soglia 0.5 | #1935 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #1946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1998 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2041 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #2052, #2056 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.4 | #2082 `Mg <- (Ca<=0, ID<=1, Na<=0.9, Si<=0.3) [RHS<=0.4]` | #2070, #2072, #2083, #2122 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2086 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2105, #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #2118 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #2107 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #2110 `Mg <- (Al<=0.7, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2148 `Mg <- (Ca<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #2131, #2138, #2150, #2175, #2176, #2226, #2228 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #2152 `Mg <- (ID<=2, K<=0, Si<=0.1) [RHS<=0.3]` | #2132, #2154, #2165, #2191, #2204 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #2151 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2196, #2197, #2215, #2216 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #2160 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2231 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2170, #2171 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2205 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #2183, #2219 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2212 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #2193, #2198, #2208 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.3 | #2194 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2199, #2200, #2201 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.3 | #2218 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2203 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2306 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2232, #2233, #2234, #2265 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.2 | #2300 `Mg <- (Ba<=0, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #2235, #2259, #2287, #2288, #2299, #2308 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2254 `Mg <- (Ca<=0, ID<=1, Na<=0.5, Si<=0.2) [RHS<=0.2]` | #2248 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2263 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #2297 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2264 `Mg <- (ID<=1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #2289 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #2291 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #2277, #2278, #2290, #2294, #2316 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #2358 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.4, Si<=0.1) [RHS<=0.1]` | #2366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.1 | #2381 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #2383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2409 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.6, Type<=3) [RHS<=1.2]` | #2415 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2511 `Al <- (Ba<=0, Ca<=0, Si<=0.4, Type<=1) [RHS<=1.2]` | #2410, #2461 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2429 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2411, #2414, #2425, #2446, #2458, #2492 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2432 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=1.1, Type<=4) [RHS<=1.2]` | #2413 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2417 `Al <- (Ca<=0, Mg<=1.2, Si<=0) [RHS<=1.2]` | #2500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2420 `Al <- (Ca<=1, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2504 `Al <- (Ca<=3, ID<=4, Na<=0.3, Type<=1) [RHS<=1.2]` | #2422, #2470 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #2423 `Al <- (Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.2]` | #2501 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2426, #2469, #2514 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #2515 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2427, #2471, #2473 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2441 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #2431, #2436, #2444, #2445, #2457, #2459, #2489 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #2496 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2433, #2466, #2493, #2527 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2434, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2533 `Al <- (Na<=0.1, Si<=1.2, Type<=0) [RHS<=1.2]` | #2437, #2468, #2480 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2438 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1) [RHS<=1.2]` | #2462, #2490 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2443 `Al <- (Ca<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #2460, #2463, #2488, #2516 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #2448 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #2447, #2531 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2451, #2485, #2518, #2524 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2452, #2474, #2506, #2532 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2519 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2464 `Al <- (ID<=12, K<=1.2, Na<=0.2, Type<=0) [RHS<=1.2]` | #2503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2465 `Al <- (Ca<=2, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2502 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2497 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #2507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2499 `Al <- (Ba<=2, ID<=12, K<=1.2, Na<=0.3, Type<=0) [RHS<=1.2]` | #2509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2512 `Al <- (Ba<=0, Ca<=6, Si<=0.5, Type<=0) [RHS<=1.2]` | #2508, #2510 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2698 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #2534, #2536, #2582, #2621, #2647, #2648 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2697 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2535, #2546, #2581, #2735 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2583 `Al <- (Ca<=0, Mg<=1.2, Na<=0.3, Type<=1) [RHS<=1.1]` | #2537, #2541, #2542, #2547, #2549, #2551, #2569 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #2538 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #2544, #2552 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2540 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #2711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2594 `Al <- (Ca<=0, Mg<=1.2, Si<=0.4, Type<=1) [RHS<=1.1]` | #2545, #2622, #2713 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2548, #2550, #2570, #2571, #2617, #2618, #2677, #2678, #2679 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #2553 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #2601 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2559, #2599, #2654, #2667, #2724 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #2556 `Al <- (Ca<=1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2668, #2669, #2690 | sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2710 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=1) [RHS<=1.1]` | #2557, #2628, #2673, #2703 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2726 `Al <- (ID<=9, Na<=0.2, Si<=1.2) [RHS<=1.1]` | #2561, #2649, #2651 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2671 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.6) [RHS<=1.1]` | #2562, #2579, #2588, #2607, #2653, #2655, #2657, #2670, #2719 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2627 `Al <- (K<=0.5, Mg<=0.7, Na<=0.3, Type<=0) [RHS<=1.1]` | #2564, #2574, #2585, #2590, #2663, #2666, #2694, #2696 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2565 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2616, #2630, #2645, #2708 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2566 `Al <- (Ba<=1, ID<=12, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2652 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2567, #2646, #2683, #2728 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2568 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2572, #2665, #2682, #2695, #2738 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2737 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2634, #2659, #2661 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2577 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #2578, #2613, #2681 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.1 | #2632 `Al <- (ID<=12, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #2580, #2631, #2699 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2589 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.1]` | #2597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2688 `Al <- (Ba<=1, Ca<=3, Na<=0, Si<=0.2) [RHS<=1.1]` | #2592, #2596, #2720 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2593 `Al <- (Ba<=0, Ca<=0, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2595 `Al <- (Ca<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1.1]` | #2702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2600 `Al <- (Ca<=0, Mg<=1.2, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2675 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2604 `Al <- (Ca<=1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #2684, #2686 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2606, #2712 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2612 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.7) [RHS<=1.1]` | #2640, #2729 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2615 `Al <- (Ba<=0, Ca<=0, K<=0.4, Si<=0.3) [RHS<=1.1]` | #2623, #2718 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2636 `Al <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #2730 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2674, #2676, #2714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2650 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2723, #2727 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2693 `Al <- (Ca<=0, Si<=0, Type<=1) [RHS<=1.1]` | #2664 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2689 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2692 `Al <- (Ca<=2, ID<=12, Na<=0.2, Type<=0) [RHS<=1.1]` | #2700 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3000 `Al <- (Ba<=1, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #2739, #2793, #2796, #2831, #2853, #2855, #2893, #2897, #2919, #2950, #2952, #2958, #2959, #2968, #2972, #2985 | condizione ridondante × 10; sbilanciata × 6 |
| RHS=Al, soglia 1 | #2794 `Al <- (Ca<=2, ID<=3, Na<=0.8, Si<=0.4) [RHS<=1]` | #2740, #2861, #2967, #2984, #3001 | sbilanciata × 5 |
| RHS=Al, soglia 1 | #2741 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2838 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2802 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2743, #2753, #2837, #2868, #2927, #2941, #3006 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2744 `Al <- (ID<=12, K<=0.5, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=1]` | #2859, #2997 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3021 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #2745, #2797, #2884, #2890 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2746 `Al <- (Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #2923, #2989, #2993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2858 `Al <- (Ca<=2, ID<=12, K<=0.7, Si<=0.3, Type<=0) [RHS<=1]` | #2747, #2805, #2845, #2852, #2857, #2866, #2922, #2947, #2949 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2748 `Al <- (Ba<=0, K<=0.4, Na<=0, Si<=1.2) [RHS<=1]` | #2752, #2803, #2809, #2810, #2978 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2749 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #2770, #2827 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2999 `Al <- (Ca<=2, Na<=0, Si<=0.2) [RHS<=1]` | #2750, #2751, #2771, #2781, #2826, #2862 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #2800 `Al <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.2) [RHS<=1]` | #2754, #2856, #2899, #2921, #2946, #2951 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3019 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #2756, #2758, #2760, #2883, #2885, #2937 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2936 `Al <- (ID<=8, Mg<=1.2, Si<=0.1) [RHS<=1]` | #2757, #2970, #3022 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2759, #2913, #2960 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2763 `Al <- (Ca<=1, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #2777, #2785, #2877 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2906 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #2764, #2787, #2878, #2904 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2766 `Al <- (Ca<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #2818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2811 `Al <- (Ca<=2, ID<=2, Si<=0.4) [RHS<=1]` | #2772, #2821 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2873 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #2775, #2815, #2816, #2975, #2990 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2778 `Al <- (Ba<=0, Ca<=0, Na<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #3014, #3015 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2779 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=1]` | #2911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2788, #2814, #2900 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2790 `Al <- (Ca<=1, ID<=12, K<=0.3, Si<=0.3) [RHS<=1]` | #2914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2887 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #2792, #2915 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #3010 `Al <- (Ba<=1, ID<=7, Na<=0.6, Si<=0.4) [RHS<=1]` | #2795, #2833, #2840, #2963, #3009 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2806, #2854 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2799 `Al <- (Ca<=1, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #2807, #2851, #2865, #2948 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2836, #2867, #2882 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2973 `Al <- (Ca<=2, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2804, #2974 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2812 `Al <- (Ca<=0, ID<=12, Si<=0.6) [RHS<=1]` | #2944, #2955, #2988, #3025 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2817 `Al <- (Ca<=0, K<=0.3, Mg<=0, Si<=0.6) [RHS<=1]` | #2918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3003 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2822, #2844 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2824 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #2872, #2929, #2983 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #2964 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #2834, #2961 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942, #2965 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2841 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #2843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3018 `Al <- (ID<=10, Na<=0.2, Si<=0.4) [RHS<=1]` | #2842 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2908 `Al <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=1]` | #2846, #2848, #2901, #2903, #2910, #2933, #2956, #2957, #2998, #3017 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2981 `Al <- (Ba<=1, Ca<=1, Na<=0, Si<=1) [RHS<=1]` | #2849, #2850, #2902 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2930 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #2863 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2935, #2954, #2992 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2889 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #2917 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2986 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2894 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2896 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=1]` | #2898, #2920 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2925, #2926, #2939, #2940 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #3024 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #2938, #3005 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #3023 `Al <- (Ca<=2, ID<=4, Na<=0.3) [RHS<=1]` | #2945, #3004 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2962 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #3007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2969 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #3026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2971 `Al <- (Ca<=1, ID<=12, Si<=0.1, Type<=1) [RHS<=1]` | #2987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3186, #3251, #3395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3396 `Al <- (Ca<=2, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3028, #3064, #3166, #3172, #3188, #3253 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3029, #3066, #3171, #3272, #3276, #3290, #3295, #3306, #3379, #3403 | condizione ridondante × 10 |
| RHS=Al, soglia 0.9 | #3031 `Al <- (ID<=2, Si<=0) [RHS<=0.9]` | #3056, #3057, #3132, #3162, #3234, #3329, #3330, #3376, #3377, #3402, #3405, #3425 | condizione ridondante × 12 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3032, #3176, #3182, #3340 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3334 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3033, #3189 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3035 `Al <- (ID<=12, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #3034, #3113, #3204, #3371 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3146 `Al <- (Ca<=0, ID<=7, Si<=0.3) [RHS<=0.9]` | #3036, #3037, #3127, #3128, #3158, #3163, #3177, #3206, #3224, #3254, #3255, #3256, #3257, #3258, #3259, #3285, #3301, #3313, #3318, #3353, #3375, #3384, #3385, #3397, #3398, #3399, #3400, #3401, #3441 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3038 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3243 `Al <- (ID<=10, K<=1.2, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #3039, #3237 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200, #3244 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3041 `Al <- (Ca<=2, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.9]` | #3232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3428 `Al <- (ID<=10, Na<=0, Si<=1.2) [RHS<=0.9]` | #3042, #3053, #3445 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3043 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3215, #3280, #3297, #3352, #3406, #3412 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3414, #3416 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3302 `Al <- (Ca<=1, ID<=10, K<=0.5, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3045, #3046, #3277, #3304, #3317 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3262 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3047, #3114, #3311 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3271 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3048, #3060, #3115, #3275 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3109 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3050 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3080, #3082, #3365 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3125 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #3051, #3074, #3108, #3220, #3369 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3052 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #3345, #3444 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3429 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #3055 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3314 `Al <- (Ca<=1, ID<=12, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3058, #3312 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3274 `Al <- (Ca<=1, ID<=9, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3059 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3264 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #3061, #3315 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3062 `Al <- (ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3063 `Al <- (ID<=2, K<=0.4, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3164 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070, #3120, #3123 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3068, #3236, #3238, #3431 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3392 `Al <- (Mg<=0.1, Na<=0.3, Si<=0) [RHS<=0.9]` | #3071, #3089 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3075 `Al <- (Ca<=1, Mg<=1.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3086, #3207, #3283 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3223 `Al <- (Ca<=0, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3076, #3079, #3363 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3081 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.9]` | #3090, #3439 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3160 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #3083, #3119, #3341, #3368, #3391 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3085 `Al <- (Ca<=2, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #3211, #3370 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3087 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3091 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3111, #3252 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3093 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3219, #3324 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3094 `Al <- (Ba<=1, Mg<=0, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #3261, #3273, #3303 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3098 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3099, #3136, #3137, #3138, #3229, #3386 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3296 `Al <- (Ca<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #3101, #3133 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3102 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #3383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3281 `Al <- (K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.9]` | #3105, #3106, #3107, #3366 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3292 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3112, #3130, #3141, #3144, #3212, #3214, #3289 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3216 `Al <- (Na<=0, Si<=1.1, Type<=0) [RHS<=0.9]` | #3116, #3279, #3286, #3320, #3350, #3351, #3411 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3307 `Al <- (Ca<=1, ID<=10, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=0.9]` | #3121, #3122, #3278 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3421 `Al <- (ID<=2, Na<=0.2, Si<=1.2) [RHS<=0.9]` | #3126, #3344, #3347, #3408 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #3423 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #3129, #3225, #3230, #3442 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3418 `Al <- (Ba<=1, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3131, #3358, #3360 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3134 `Al <- (K<=1.2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3135 `Al <- (K<=1.2, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #3382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3323 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3139, #3140, #3288, #3319, #3387 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3202 `Al <- (Ba<=1, ID<=12, Na<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #3142, #3203 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3293 `Al <- (ID<=12, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3143 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3145 `Al <- (Ca<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #3246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3156 `Al <- (Ca<=1, K<=0.3, Mg<=1.2, Si<=0) [RHS<=0.9]` | #3209 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3159 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #3378 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3161 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #3342 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3167 `Al <- (ID<=6, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3165, #3168, #3173 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3169 `Al <- (ID<=7, K<=1.2, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3175 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3170, #3270 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3268 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3174, #3267 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3178 `Al <- (Ca<=1, ID<=11, K<=0.7, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3179 `Al <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3183, #3185, #3191, #3263, #3265, #3337, #3339 | sbilanciata × 7 |
| RHS=Al, soglia 0.9 | #3184 `Al <- (Ca<=2, ID<=12, K<=0.7, Mg<=0, Na<=0.2) [RHS<=0.9]` | #3266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3190 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3192, #3335, #3336 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3193 `Al <- (Ba<=1, ID<=12, Mg<=0.1, Na<=0.1, Si<=1.2) [RHS<=0.9]` | #3338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3196 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3373 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3197 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3198 `Al <- (Ba<=0, ID<=8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3372, #3374 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3426 `Al <- (ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3213 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3221 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.2, Type<=4) [RHS<=0.9]` | #3438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3364 `Al <- (Ca<=1, K<=0.4, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3226, #3240, #3356 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3424 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3231, #3327, #3357, #3359 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3239, #3332 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3260 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #3308, #3447 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3282 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3321 `Al <- (K<=1.2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3287, #3409 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3299 `Al <- (Ca<=1, ID<=12, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3325 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3348 `Al <- (ID<=4, K<=1.2, Na<=0.1) [RHS<=0.9]` | #3422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3419 `Al <- (ID<=12, Mg<=0.3, Si<=0.1, Type<=0) [RHS<=0.9]` | #3420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3446 `Al <- (ID<=12, Mg<=0.1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #3448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3572 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #3451, #3588 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3597 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #3452, #3506, #3519, #3568, #3582, #3625, #3697, #3745 | condizione ridondante × 8 |
| RHS=Al, soglia 0.8 | #3534 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #3453, #3558, #3589 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3455 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #3543, #3622 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3456 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=0.8]` | #3484, #3575, #3679, #3681, #3689, #3692 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3471 `Al <- (ID<=9, K<=0.3, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #3457, #3655 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3458 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #3712, #3713 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3469 `Al <- (ID<=9, K<=0, Mg<=1.2, Na<=0.2) [RHS<=0.8]` | #3460, #3462, #3463, #3473, #3657, #3714 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3468 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3461, #3711 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3465 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3472, #3521 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3466 `Al <- (Ca<=0, ID<=12, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3481, #3483, #3523, #3578, #3626, #3676, #3677 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3616 `Al <- (ID<=7, K<=1.2, Na<=0) [RHS<=0.8]` | #3474, #3598, #3617, #3669, #3747 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3476 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #3524, #3563, #3684, #3700, #3722 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3478, #3699, #3748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3731 `Al <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3479, #3501 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3482 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3590 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705, #3725 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3486 `Al <- (Ca<=1, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3492, #3495, #3561 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3488, #3509, #3510, #3525, #3526, #3591, #3592 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3497 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #3489, #3490, #3513, #3515, #3531, #3560, #3593, #3595 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3496 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3491, #3514, #3516, #3530, #3532, #3533, #3562, #3594, #3596 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #3493 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #3599, #3726 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3583 `Al <- (K<=1.2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #3494 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3498 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #3499, #3512, #3528 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3500 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3704, #3707, #3709, #3730 | sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #3511 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #3527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3520 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3517, #3566, #3642, #3746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3536 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #3618, #3659, #3687, #3721 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3539 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3577, #3653, #3715 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3666 `Al <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3564, #3629, #3656, #3736 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3694 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #3569 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3571 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #3604, #3717, #3718 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3611 `Al <- (K<=0.2, Mg<=1.2, Na<=0.3, Si<=0) [RHS<=0.8]` | #3641 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3691 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #3613, #3702 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3621 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #3710 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3664 `Al <- (ID<=1, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #3627, #3658, #3701, #3720, #3734 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3663 `Al <- (ID<=3, K<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #3628, #3733 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3662 `Al <- (ID<=10, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3630, #3637, #3737 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3651 `Al <- (K<=0.3, Mg<=1.2, Na<=0.3, Si<=0, Type<=1) [RHS<=0.8]` | #3635, #3652, #3682 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3724 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.8]` | #3671 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3723 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3672, #3728 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3703 `Al <- (ID<=7, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3755 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #3756, #3770, #3821, #3902 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3757 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #3777, #3869, #3899, #4059, #4080 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3801 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3760, #3983, #4098 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3761 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3772, #3838, #3876, #3953, #3955, #3956, #4002, #4033 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #3766 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=0.7]` | #3774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3771 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #3957, #3992, #4060, #4077, #4099 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3986 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #3785, #3951 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3791 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3792, #3794 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3918 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3793, #3857 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3861 `Al <- (Ba<=0, Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.5) [RHS<=0.7]` | #3795, #3859 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3798 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #3839, #3900, #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3799 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #3855, #3946 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3806 `Al <- (Ba<=0, ID<=12, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.7]` | #3947, #4007 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3906 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #3807, #3808, #3820 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #4073 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #3809, #3856 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3813, #3882, #3895, #3908, #3941, #3988, #4034, #4071, #4075 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3893, #3989, #4050, #4074 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3822 `Al <- (Ca<=2, ID<=12, Na<=0, Si<=0.7) [RHS<=0.7]` | #3841, #4030 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3823 `Al <- (Ca<=0, ID<=12, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3831, #3898, #3942, #3954, #3962, #3966, #3968, #4005, #4065 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3824 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #4043, #4087 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #4049, #4090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4047 `Al <- (ID<=4, K<=1.2, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3826, #3911, #4029, #4086 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3827 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #4048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3832 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #3907, #3964, #4038, #4053, #4085 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4044 `Al <- (ID<=9, K<=1.2, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3833, #4040, #4088 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #3837 `Al <- (K<=0.2, Mg<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=0.7]` | #3888, #3976 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3849 `Al <- (Ba<=0, K<=0, Na<=0, Type<=0) [RHS<=0.7]` | #3840, #3948, #3949, #3981, #3987 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3883, #3938 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #4042 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3844, #3884 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3912 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3860, #3922, #4012, #4058 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3996 `Al <- (Ba<=0, ID<=12, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #3862 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3864 `Al <- (Ba<=0, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.7]` | #3865, #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3874 `Al <- (ID<=3, K<=1.2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #3959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3875 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #3889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4032 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #3880, #3897 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4037 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #3881 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3905 `Al <- (Ba<=1, ID<=7, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3885, #3971, #3975 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #4051 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #3890, #3970 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3892 `Al <- (ID<=10, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4036 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3894, #3903, #3923, #3925, #3974, #4078 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #3904 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #3993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3919 `Al <- (Ba<=1, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4091 `Al <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #3921 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3944 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.7]` | #3950 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4003 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #3952, #3990, #3994 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4046 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3997 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4015 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.2, Na<=0.3) [RHS<=0.7]` | #4057 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4020 `Al <- (ID<=1, K<=1.2, Na<=0.2) [RHS<=0.7]` | #4094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4161 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4101, #4102, #4107, #4109, #4110, #4163 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4111 `Al <- (Ba<=1, ID<=4, Mg<=0.1, Si<=0) [RHS<=0.6]` | #4112, #4114, #4167, #4170, #4218, #4226, #4266, #4329, #4394, #4395, #4396, #4397, #4400, #4411, #4412, #4414, #4423, #4424, #4425, #4438, #4440, #4441 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4115 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #4312, #4313, #4407, #4430, #4442 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #4125 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #4130, #4157 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4261 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #4127, #4129 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4133 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #4169, #4190, #4317, #4322, #4427, #4473 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4289 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4138, #4139, #4291, #4381, #4405, #4406 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4383, #4413 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4158 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #4146, #4147, #4149, #4182, #4207, #4229, #4332, #4360, #4364, #4379 | condizione ridondante × 10 |
| RHS=Al, soglia 0.6 | #4151 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #4391, #4408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4155 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4198, #4199, #4202, #4213, #4244, #4247, #4306, #4429 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #4196 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #4180, #4307, #4309, #4342 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #4310 `Al <- (Ba<=0, ID<=10, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4181, #4303, #4316, #4352 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4304 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4183 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4305 `Al <- (Ba<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4184, #4187 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4230 `Al <- (Ba<=0, ID<=12, Mg<=0, Na<=0.5, Si<=0.5, Type<=0) [RHS<=0.6]` | #4185, #4336 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4367 `Al <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.1, Na<=0.7, Si<=0.1) [RHS<=0.6]` | #4186 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4197 `Al <- (Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.4) [RHS<=0.6]` | #4399, #4469 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4410 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4232, #4238, #4362, #4370 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #4233 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4268 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4437 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #4234, #4240 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4235 `Al <- (Ba<=0, ID<=12, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.6]` | #4358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4326 `Al <- (Ca<=2, ID<=4, Mg<=0.1, Si<=0) [RHS<=0.6]` | #4237, #4366 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4239 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #4267, #4363 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4315, #4458 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4259 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4297, #4439 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4294, #4448 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4460 `Al <- (Ba<=0, ID<=12, K<=0.1, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.6]` | #4335, #4338, #4339 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4337 `Al <- (Ba<=0, ID<=12, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4355 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4415 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4416 `Al <- (Ba<=0, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4417 `Al <- (Ba<=0, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #4418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4503 `Al <- (Ca<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #4613 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4528, #4719, #4736 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4650 `Al <- (ID<=2, K<=1.2, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4527 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4531 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #4708, #4729 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4538 `Al <- (Ca<=2, ID<=10, Mg<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #4542, #4546, #4609, #4693, #4730, #4734, #4739, #4740, #4741, #4742, #4755, #4759, #4760 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4541 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.5]` | #4703, #4752 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4728 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #4680, #4684, #4786 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4683 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0, Si<=0.6) [RHS<=0.5]` | #4758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4705 `Al <- (ID<=5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #4754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #4798 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #4905, #4929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #4799 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #4906, #4920, #4930 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #4808 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=1, Si<=0) [RHS<=0.4]` | #4813, #4841, #4935, #4937, #4943 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.3 | #4976 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5158 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #5122, #5232, #5423, #5501, #5539 | condizione ridondante × 5 |
| RHS=Si, soglia 1.2 | #5123 `Si <- (Al<=0, ID<=5, Na<=0.3) [RHS<=1.2]` | #5124, #5203, #5278, #5329, #5466, #5512, #5515 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5126, #5227 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5127 `Si <- (Al<=0.1, Ca<=0, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.2]` | #5432, #5433 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5129, #5335, #5381 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5133 `Si <- (Ca<=3, ID<=12, Mg<=1.2, Na<=0) [RHS<=1.2]` | #5196, #5300 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5134 `Si <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5201, #5304 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5135 `Si <- (Ca<=2, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5136 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5524 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5425 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #5137 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5165 `Si <- (Al<=0, Na<=0.2, Type<=0) [RHS<=1.2]` | #5141, #5145, #5167 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5144 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5402, #5414 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5148 `Si <- (Al<=0.1, Ca<=4, ID<=11, K<=0, Mg<=0.4) [RHS<=1.2]` | #5324, #5359, #5363, #5366 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5154 `Si <- (Al<=0.3, Ca<=1, ID<=10, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=1.2]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5531 `Si <- (Al<=0.1, Ca<=1, ID<=12, Mg<=0.7, Na<=0.6) [RHS<=1.2]` | #5155, #5533 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5162 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5156, #5334, #5374 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5157, #5189 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5160, #5426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5499 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5163, #5267, #5336 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5212 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #5174, #5371 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5272 `Si <- (Al<=0, K<=0, Mg<=0.2, Na<=0.8) [RHS<=1.2]` | #5176, #5177, #5406 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180, #5228 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5193 `Si <- (Ca<=0, ID<=2, K<=0.1, Mg<=0.1) [RHS<=1.2]` | #5243 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5197 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5301, #5360, #5391, #5397, #5526 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5317, #5318, #5437 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5370 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5298, #5369, #5400 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5211 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5270, #5386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5291 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5221, #5268 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5313 `Si <- (Al<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=1.2]` | #5222, #5223, #5224 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5469 `Si <- (Ca<=1, ID<=12, K<=0.1, Mg<=0.1, Na<=0.6, Type<=0) [RHS<=1.2]` | #5236, #5468 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5399 `Si <- (Ba<=0, Ca<=1, ID<=5, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #5238, #5417 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5251 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5239, #5246, #5440 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5385, #5411, #5520 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5247 `Si <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5249 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5461 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5509 `Si <- (Fe<=0, ID<=9, K<=0.5, Na<=0) [RHS<=1.2]` | #5255, #5256, #5350, #5442, #5443, #5444, #5541, #5542, #5543 | condizione ridondante × 9 |
| RHS=Si, soglia 1.2 | #5257 `Si <- (Al<=0.4, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5258 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5339, #5416 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5508 `Si <- (Al<=0.1, Ba<=1, Ca<=1, ID<=2) [RHS<=1.2]` | #5280, #5510, #5516 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5446 `Si <- (Al<=0.3, Ba<=2, ID<=2, K<=0.5, Mg<=0.1, Na<=1.1) [RHS<=1.2]` | #5287, #5448, #5463 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5474 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5307 `Si <- (ID<=4, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5393 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5319 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5362 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5323 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5344 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5348 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.7, Na<=0.2) [RHS<=1.2]` | #5419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5356 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5384 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5388 `Si <- (Al<=0.7, Ba<=0, Ca<=2, Fe<=0, Na<=0, Type<=0) [RHS<=1.2]` | #5450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5398 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #5438 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5407 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=1.2]` | #5477 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5412 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5544 `Si <- (Al<=0, ID<=3, Na<=1.2) [RHS<=1.1]` | #5628, #5689, #5738, #5765 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5645 `Si <- (Al<=0, K<=0.3, Na<=0.3, Type<=0) [RHS<=1.1]` | #5546, #5608, #5728, #5763, #5806 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5637 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #5554 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5725, #5761 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5760 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5807, #5851 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5562 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5706, #5816, #5846 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5563 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5850 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5574 `Si <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5590, #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5600, #5737 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5582 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5782 `Si <- (Ba<=0, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1.1]` | #5587 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5593 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5595, #5743 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5601 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5599, #5742 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5705 `Si <- (Ca<=1, K<=0, Na<=0.2, Type<=0) [RHS<=1.1]` | #5603, #5609, #5671, #5672, #5673, #5714, #5769 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5605 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.2, Type<=1) [RHS<=1.1]` | #5759 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5650 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.3, Na<=0.7) [RHS<=1.1]` | #5615, #5830 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5627 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5639 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5634, #5638, #5696, #5703, #5749 | condizione ridondante × 5 |
| RHS=Si, soglia 1.1 | #5848 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=0.8) [RHS<=1.1]` | #5642, #5829 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5818 `Si <- (Ba<=0, K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5643, #5644 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5855 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #5657 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5658 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.4, Na<=0.4) [RHS<=1.1]` | #5764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5659 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5682 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #5716 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5730 `Si <- (Al<=0, ID<=12, Mg<=0.4, Na<=0.8) [RHS<=1.1]` | #5684 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5692 `Si <- (Ca<=1, K<=0.1, Mg<=1.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5758 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5698 `Si <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5799 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5847 `Si <- (Al<=0.6, K<=0.3, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5715 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5845 `Si <- (Al<=0, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5722 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5762 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5724 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #5723, #5757 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5753 `Si <- (Al<=0.2, Ca<=1, K<=0.2, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5815 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5801 `Si <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5857 `Si <- (Al<=0, ID<=3, Na<=1.1) [RHS<=1]` | #5992, #6012, #6015, #6067, #6107, #6116, #6117, #6121, #6124, #6263, #6268, #6269 | condizione ridondante × 12 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5923, #5987, #6119, #6167, #6168, #6169 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5860, #6130, #6135 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5891 `Si <- (Ca<=1, ID<=12, Mg<=1.2, Na<=0) [RHS<=1]` | #5866 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5867 `Si <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.1, Type<=0) [RHS<=1]` | #6146 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913, #6112 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6164 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5897, #5922, #6118 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5900 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5914, #6122 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5933 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #5904, #6159 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6086, #6238, #6246 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5947, #6092 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6009 `Si <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #5928, #5939, #6010, #6128, #6138, #6160, #6219, #6222 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #6174 `Si <- (Al<=0, Ca<=2, K<=0, Na<=0.3) [RHS<=1]` | #5932, #6131, #6132, #6133, #6274, #6275 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6011 `Si <- (Al<=0, K<=0.3, Na<=0.1, Type<=2) [RHS<=1]` | #5934, #6218 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5945 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #6053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5948 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #6080, #6090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6113 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5952 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6129 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6064 `Si <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1]` | #6057, #6189 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6236 `Si <- (Ca<=1, ID<=12, K<=0.2, Mg<=1.2, Na<=0.3) [RHS<=1]` | #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6300 `Si <- (Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.9]` | #6302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6303 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6312, #6474 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6313 `Si <- (ID<=2, K<=0.5, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6509 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #6317 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6371 `Si <- (Al<=0, K<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6324, #6406, #6463, #6467, #6557, #6558 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6416 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6337 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6373 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6472 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #6381, #6387, #6421, #6422, #6439, #6479, #6480, #6541, #6562 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #6415 `Si <- (Al<=0.2, ID<=2, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #6417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6471 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #6483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6575 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.8]` | #6595, #6694 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6576 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #6669 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6773 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6626, #6721 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6629 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #6708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6630 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #6634, #6796, #6797 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6771 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6637 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6772 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6638, #6729, #6884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6738 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.8]` | #6658, #6665, #6666, #6695, #6697, #6704, #6710, #6739, #6740, #6743, #6746, #6747, #6749, #6750, #6866, #6875, #6876, #6880 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Si, soglia 0.8 | #6879 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.3) [RHS<=0.8]` | #6667 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6691 `Si <- (Ba<=0, Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.8]` | #6835 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6692 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #6836 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6707 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6727 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #6798 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6728 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #6789 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6790 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6852 `Si <- (Ca<=1, ID<=8, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=0.8]` | #6855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7303 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7251 `K <- (Al<=0.8, ID<=5, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7270, #7276 | sbilanciata × 2 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7256 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7255 `K <- (Al<=0.5, Na<=1.2, Si<=0) [RHS<=1.2]` | #7262, #7263, #7264, #7275, #7290, #7293, #7294, #7296, #7297 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 1.2 | #7259 `K <- (Al<=0.5, Ca<=5, Si<=0) [RHS<=1.2]` | #7260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7261, #7273, #7286, #7288, #7299, #7300 | condizione ridondante × 6 |
| RHS=K, soglia 1.2 | #7277 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7265 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7267 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=1.2) [RHS<=1.2]` | #7268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7269 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7282 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7305 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #7343 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7382 `K <- (Al<=0.4, Ba<=2, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1.1]` | #7306 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7308 `K <- (Al<=0.2, Na<=1.2, Si<=0) [RHS<=1.1]` | #7315, #7327 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7314, #7334, #7336, #7404, #7425, #7429 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #7416 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #7311, #7380, #7387 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #7413 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7312, #7392 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7313, #7322, #7323, #7324, #7325, #7342, #7366, #7369, #7370, #7376, #7384, #7389 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7424 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #7317, #7318, #7319, #7337, #7338, #7354, #7419 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #7414 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.1]` | #7320 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7321, #7326, #7345, #7363, #7372, #7390, #7391, #7410 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7365 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Si<=1) [RHS<=1.1]` | #7328, #7344, #7364, #7377, #7379, #7385 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7329 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7330, #7420, #7423 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7331 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7426, #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7347, #7421 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7333 `K <- (Al<=0.4, Ca<=1, Na<=1.2, Si<=0.9) [RHS<=1.1]` | #7335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7362 `K <- (Al<=0, Mg<=1.2, Na<=0.5) [RHS<=1.1]` | #7341 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7348 `K <- (Al<=0.5, Ca<=3, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7399 `K <- (Al<=0.4, Ba<=2, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7349, #7350, #7400 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #7355 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #7352, #7381 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7353 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #7383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356, #7395 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7411 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7406 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7361 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.2) [RHS<=1.1]` | #7408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7402 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.5) [RHS<=1.1]` | #7371 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409, #7415 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7433 `K <- (Ba<=0, ID<=12, Mg<=0.7, Si<=1.2) [RHS<=1]` | #7434, #7474, #7498, #7515, #7516, #7548, #7565, #7568, #7578, #7583 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7489 `K <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=1]` | #7435, #7488, #7490, #7529, #7540, #7550, #7551, #7552, #7553, #7554, #7569 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 1 | #7586 `K <- (Ba<=0, Ca<=2, Si<=1.2, Type<=0) [RHS<=1]` | #7436, #7463, #7528, #7560, #7587 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #7437 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Type<=1) [RHS<=1]` | #7464, #7483, #7484 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7471, #7475, #7584 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7439, #7456, #7466, #7527, #7536, #7556 | condizione ridondante × 6 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7440, #7443, #7444, #7470, #7482, #7494, #7537, #7547, #7561, #7563, #7575 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 1 | #7491 `K <- (Al<=1.1, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=1]` | #7441, #7465 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442, #7447, #7497 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #7445 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #7453, #7504, #7519 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7446 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #7454, #7520, #7530, #7532, #7535, #7542, #7546 | condizione ridondante × 7 |
| RHS=K, soglia 1 | #7448 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.2) [RHS<=1]` | #7472, #7473, #7476, #7499, #7501, #7514, #7566, #7567 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 1 | #7449 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #7564, #7571 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7591 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #7452, #7579 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7455, #7461, #7487, #7507, #7509, #7531, #7534, #7557 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7538, #7545 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7585 `K <- (Ba<=1, Ca<=1, Si<=1.2, Type<=0) [RHS<=1]` | #7462 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7523 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #7477, #7521, #7524, #7541 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1 | #7588 `K <- (Ca<=1, Na<=0.9, Si<=0.6) [RHS<=1]` | #7479, #7480, #7580 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1 | #7570 `K <- (Al<=0.1, Ba<=1, Ca<=1, Si<=1.2) [RHS<=1]` | #7481 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7485 `K <- (Ca<=0, ID<=12, Si<=1.2) [RHS<=1]` | #7595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7486 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.6, Type<=3) [RHS<=1]` | #7555 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7495 `K <- (Ba<=0, Na<=0.1, Si<=0.7, Type<=3) [RHS<=1]` | #7503, #7518, #7576 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7500 `K <- (Ba<=0, Ca<=2, ID<=12, Na<=1.2, Type<=0) [RHS<=1]` | #7517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502, #7510 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7522 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7558 `K <- (Ca<=0, Na<=1.2, Type<=2) [RHS<=1]` | #7526, #7559, #7573, #7581, #7592 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7582 `K <- (Al<=0.6, Ba<=1, Ca<=1, ID<=10) [RHS<=1]` | #7577 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7596, #7630, #7635, #7643, #7645, #7646, #7648, #7668, #7672, #7680, #7696, #7726 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7597, #7628, #7671, #7673, #7678, #7682, #7697, #7698, #7699, #7702 | condizione ridondante × 10 |
| RHS=K, soglia 0.9 | #7642 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #7598, #7639, #7679, #7694 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7751 `K <- (Ba<=0, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7600, #7619, #7620, #7625, #7626, #7627, #7676, #7709, #7710, #7747 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601, #7689, #7748, #7752 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7602, #7607, #7608, #7609, #7610, #7612, #7614, #7615, #7617, #7624, #7636, #7637, #7638, #7654, #7655, #7686, #7687, #7688, #7713, #7714, #7715, #7717, #7736, #7737, #7739, #7743, #7744, #7755, #7756 | condizione ridondante × 28; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611, #7663, #7664, #7690, #7691, #7720, #7750 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #7613 `K <- (Ca<=1, Mg<=1.2, Na<=1.2, Si<=0.5) [RHS<=0.9]` | #7657, #7712, #7718, #7723, #7724 | sbilanciata × 5 |
| RHS=K, soglia 0.9 | #7661 `K <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=0.9]` | #7618, #7662, #7685, #7700, #7706, #7735, #7754 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7707 `K <- (Ca<=0, Na<=1.2, Type<=0) [RHS<=0.9]` | #7623, #7692, #7746 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7632 `K <- (Al<=0.5, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #7641, #7721 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7742 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Na<=1.2) [RHS<=0.9]` | #7634, #7652, #7653 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #7741 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #7640, #7727, #7738 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7644 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7701 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7647, #7670, #7681, #7729 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7650 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #7649, #7703, #7704, #7705 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7719 `K <- (Al<=0.3, Ca<=1, Si<=1, Type<=4) [RHS<=0.9]` | #7656, #7722, #7730, #7731 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #7669 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #7711 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7716 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #7740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7725 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #7749, #7753 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #7732 `K <- (Al<=0.7, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7759 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7935 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #7760, #7761, #7762, #7784, #7787, #7800, #7829, #7888, #7893, #7957, #7958, #7969, #7971, #7996 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7763, #7981, #8030, #8099 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7891 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #7764, #7970, #8005 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #7765, #7947, #7980, #8078, #8103 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7934 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=0.8]` | #7766, #7798, #7880, #7881, #7894, #7933, #7960, #7966, #7999, #8000, #8003, #8013, #8072, #8073 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7767, #7789, #7869, #7870, #7871, #7874, #7890, #8004, #8026, #8027, #8033 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #7768 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.1) [RHS<=0.8]` | #7873 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7769 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #7972 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7770 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #7868 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7771 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #7790, #7830, #7889, #7900, #7931 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7840 `K <- (Ba<=0, Ca<=2, ID<=7, Si<=1.2) [RHS<=0.8]` | #7772, #7841, #7843, #7847, #7912, #7918, #7985, #8045, #8091, #8096 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #7844 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.8]` | #7773, #7987, #7989, #8044, #8115, #8116 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7774 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0.9) [RHS<=0.8]` | #7838, #7914, #7919, #7920, #7986, #8046, #8049, #8051, #8062, #8063, #8092, #8093, #8097, #8098 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8135 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7776, #7825, #7827, #7992 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7777 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #8038, #8137 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7876 `K <- (Ca<=0, ID<=12, Si<=1) [RHS<=0.8]` | #7778, #7877, #7927, #7940, #7941, #8054, #8057, #8117, #8127, #8130, #8132, #8154 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #8118 `K <- (Ca<=1, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.8]` | #7779, #8134 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7780, #7837, #7865, #7904, #7929, #8119 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7781 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Type<=0) [RHS<=0.8]` | #7990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7906 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #7782, #7836, #7908, #8028, #8039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7783 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #8041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8100 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.2) [RHS<=0.8]` | #7785, #7792 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7786 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=2) [RHS<=0.8]` | #7974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7998 `K <- (Al<=0.8, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #7788, #8074 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7791, #7794, #7795, #8080, #8109, #8111, #8141 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7824 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #7885, #7964, #7978, #7979, #7994, #8001, #8002, #8016, #8017, #8067 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7815 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #7802, #8037, #8150 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7803 `K <- (Al<=1.2, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7804 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7856 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7805, #7860, #7905, #8035 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #7807, #7810, #8021, #8104, #8105, #8121, #8143, #8144 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #8022 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7808, #8106, #8122, #8145 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8120 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #7809 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7845 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #7811, #7988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8065 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #7812, #7915, #8131 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7817 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #8082, #8086, #8087 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7818 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #7953, #8084, #8102 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7819 `K <- (Al<=0, Ca<=1, Si<=1.2) [RHS<=0.8]` | #7956 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7820 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=1, Type<=0) [RHS<=0.8]` | #7821, #7835, #7995 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #7822, #8139 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7898 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7826, #7886, #7963, #7993, #8015, #8069, #8070 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7950 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #7828, #7854, #7965, #7967, #7968, #7975, #8007, #8009, #8040 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #8138 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #7831, #7832, #7833, #7875 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7839 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #7853, #8095 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7944, #8050, #8061 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7849 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #7991 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7850 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=1.2) [RHS<=0.8]` | #8128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8157 `K <- (Ca<=1, ID<=7, Na<=1.2) [RHS<=0.8]` | #7852, #7879, #8158 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7911 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8079 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #7859, #8110 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7937 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.2) [RHS<=0.8]` | #7861 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7939 `K <- (Al<=0.4, Ca<=1, ID<=12, Si<=1.1) [RHS<=0.8]` | #7862, #7928, #8043, #8133 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7864 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #7922, #8094 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7959 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.5, Si<=1.2) [RHS<=0.8]` | #7872, #7892, #8006 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7882, #7887, #7895, #7961, #8014 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7896, #8008, #8010 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7899 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #7897, #7962, #7977, #8068, #8071 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7901 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7909, #8081 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7902 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #7910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7907 `K <- (Ba<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #8032 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7923 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #8153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8124 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #7943, #8085 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7945 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #7976, #7984 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7946 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=0.8]` | #8077 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8083 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=4) [RHS<=0.8]` | #7954, #7955 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8147 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7973, #8146 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7982 `K <- (Ba<=0, Ca<=6, Mg<=0.4, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #7983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8042, #8108 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8023 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Type<=0) [RHS<=0.8]` | #8024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #8047 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8055 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #8114 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8064 `K <- (Ba<=0, Ca<=0, ID<=8) [RHS<=0.8]` | #8112 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8076 `K <- (Ca<=0, Na<=0.5, Type<=3) [RHS<=0.8]` | #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8159 `K <- (Al<=1.1, Ca<=1, Fe<=0, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8391 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #8160, #8162, #8234, #8236, #8301, #8303, #8304, #8310, #8382, #8383, #8385, #8396, #8472, #8556, #8655 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8161 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=6, Si<=0.8) [RHS<=0.7]` | #8235, #8381, #8557 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8163 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8165, #8167, #8574 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8200 `K <- (Ca<=1, Fe<=0, ID<=4, Si<=1.2) [RHS<=0.7]` | #8166 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8198 `K <- (Ca<=0, Fe<=0, ID<=6, Si<=1.2) [RHS<=0.7]` | #8168, #8171, #8172, #8173, #8201, #8202, #8218, #8262, #8305, #8306, #8390, #8412, #8437, #8441, #8443, #8519, #8571, #8575, #8576, #8760 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8176, #8346, #8452, #8469, #8476, #8659 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8453 `K <- (Al<=0.8, ID<=8, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #8177, #8345 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8357 `K <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8178, #8347, #8451, #8561 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8468 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8179, #8348, #8477, #8660 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8180, #8370 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8406 `K <- (Al<=0.8, Ba<=0, ID<=3, Type<=0) [RHS<=0.7]` | #8182, #8263, #8294, #8439, #8479 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8190, #8362, #8459, #8460, #8566, #8658, #8668, #8734 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8184 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #8192, #8212, #8239, #8290, #8360, #8667, #8733 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8185 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8211, #8225, #8240, #8264, #8296, #8407, #8431, #8438, #8455, #8475, #8495, #8520, #8564, #8612, #8669, #8713, #8735 | condizione ridondante × 13; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8186, #8593 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8187 `K <- (Al<=1, Ba<=0, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.7]` | #8189, #8213, #8461 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8188 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=0.7]` | #8624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8191 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8197, #8238, #8367, #8467, #8661 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8217, #8281, #8282, #8597, #8600, #8604 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8229, #8636 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8196 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #8372, #8398, #8401, #8539, #8547, #8572, #8598, #8767, #8768 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #8696 `K <- (Ca<=1, ID<=4, Si<=1.2, Type<=0) [RHS<=0.7]` | #8203, #8416, #8664, #8719 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8620 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #8204, #8205, #8206, #8207, #8208, #8288, #8300, #8334, #8341, #8342, #8343, #8351, #8352, #8413, #8414, #8489, #8490, #8491, #8504, #8506, #8516, #8521, #8577, #8611, #8622, #8666, #8693, #8695, #8714, #8717, #8727, #8730, #8731, #8732, #8750, #8759 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8209 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8518, #8563, #8567 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8210, #8562 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8499 `K <- (Ba<=0, ID<=2, Si<=1.2, Type<=0) [RHS<=0.7]` | #8214, #8223, #8265, #8297, #8298, #8458, #8494, #8565, #8728, #8751 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #8220 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #8215, #8483, #8536, #8606, #8676, #8677, #8691, #8711 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8221 `K <- (Al<=0.4, Ba<=0, Si<=0.1) [RHS<=0.7]` | #8216, #8277, #8285, #8349, #8601, #8634, #8737, #8766 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8269 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #8219, #8312, #8581 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8753 `K <- (Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8222, #8492 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8299 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #8224, #8500, #8617 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8226 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8369 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=1.2, Si<=0.5) [RHS<=0.7]` | #8230, #8633, #8765 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8689 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.5) [RHS<=0.7]` | #8231 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8578 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #8241, #8701 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8702 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #8242, #8243, #8707 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8245 `K <- (Al<=0.1, Si<=0, Type<=4) [RHS<=0.7]` | #8271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8246 `K <- (Al<=0.8, Si<=0, Type<=0) [RHS<=0.7]` | #8501 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8509 `K <- (Ca<=0, Si<=0.1) [RHS<=0.7]` | #8247, #8270, #8313, #8742 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8639 `K <- (Ca<=1, Na<=1.1, Si<=0.3, Type<=4) [RHS<=0.7]` | #8248, #8254, #8422, #8709 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8449 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8249, #8250, #8255, #8256, #8748, #8749 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8744 `K <- (Ca<=0, Na<=0.5, Si<=1.1) [RHS<=0.7]` | #8251, #8317, #8322, #8638, #8721 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8258, #8697, #8698, #8746, #8747 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8253, #8315, #8325, #8640, #8710 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8745 `K <- (Ca<=2, Na<=0.4, Si<=0) [RHS<=0.7]` | #8259, #8321, #8404, #8428, #8512, #8635, #8637, #8642, #8650, #8653, #8712, #8715, #8724, #8740, #8764 | condizione ridondante × 12; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8260 `K <- (Ba<=0, ID<=1, Si<=1.2) [RHS<=0.7]` | #8408, #8626 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8266 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #8318, #8319, #8610, #8643, #8688 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8608 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #8268, #8320, #8323, #8448, #8510, #8527, #8722 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8272 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.8, Type<=2) [RHS<=0.7]` | #8302, #8523, #8543, #8544, #8550, #8573, #8602, #8607 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8531 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8273, #8522, #8524, #8541, #8552, #8553 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8286 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8274, #8596, #8632 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8275 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #8276, #8284, #8599 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8641 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8278, #8409, #8421, #8426, #8427, #8675, #8699, #8700 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #8619 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #8279, #8513, #8630, #8631 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8580 `K <- (Ca<=0, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=0.7]` | #8283, #8583, #8761 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8293 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8292, #8618, #8623 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8363, #8365, #8517, #8616 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8384, #8394, #8395 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8309 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=1.2) [RHS<=0.7]` | #8389, #8393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8314 `K <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.6) [RHS<=0.7]` | #8374, #8644, #8684 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8741 `K <- (Ca<=0, Na<=0.4, Si<=1.2) [RHS<=0.7]` | #8316 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8324 `K <- (Al<=0.4, Ca<=1, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #8445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8739 `K <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8328, #8379, #8405, #8591 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8403 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8354 `K <- (Ca<=1, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8335, #8356, #8415, #8663 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8355 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8336, #8665, #8694, #8718 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8337 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8614 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8729 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8338, #8340, #8505, #8514 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8339 `K <- (Al<=0.1, Ca<=1, ID<=12, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8515, #8615 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8464 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8361, #8465, #8657 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8368, #8371, #8423, #8425, #8444, #8720 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8373 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8375 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8535 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8376, #8540, #8548 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8621 `K <- (Al<=1, Ca<=1, ID<=1) [RHS<=0.7]` | #8387, #8758 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8388 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #8392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8402 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #8436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8417 `K <- (Al<=1, Ca<=1, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.7]` | #8418, #8560 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8419 `K <- (Al<=0, Ba<=0, Mg<=1.2) [RHS<=0.7]` | #8683 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8430 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8674 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8446 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.7]` | #8646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8447 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8456 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8656 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8462 `K <- (Ba<=0, ID<=7, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8457, #8585 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8463 `K <- (Ba<=0, ID<=5, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8474, #8493 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8755 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #8478 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8480 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #8526, #8538 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8485 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8481, #8546, #8551, #8673, #8769 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8482 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8486, #8525, #8542, #8586, #8588 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8484, #8488, #8533, #8662 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8762 `K <- (Al<=0.2, Na<=0.8, Si<=0) [RHS<=0.7]` | #8487, #8652 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8725 `K <- (Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #8511, #8648, #8687 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8528 `K <- (Al<=0.6, Ca<=0, Na<=0.5, Type<=0) [RHS<=0.7]` | #8579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8532 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8587, #8590, #8679, #8686 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8534 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8537 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #8670, #8671, #8672 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8627 `K <- (Ca<=0, Na<=0.4, Type<=0) [RHS<=0.7]` | #8559 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8752 `K <- (Ba<=0, ID<=4, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8569 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8570 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2, Na<=0.4) [RHS<=0.7]` | #8625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8584 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8685 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #8595 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8703 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=1) [RHS<=0.7]` | #8628, #8629 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8809 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8770, #8877, #8881, #9104 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9275 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9318, #9319, #9320, #9324, #9529 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #8911, #8912, #8915, #8923, #8937, #8961, #8964, #8970, #8976, #8981, #9033, #9039, #9043, #9136, #9173, #9277, #9287, #9290, #9413, #9491, #9497, #9498, #9499, #9501, #9502, #9558, #9567, #9569, #9571, #9572, #9573, #9574, #9598, #9617, #9618, #9619, #9623, #9655, #9656, #9670, #9671, #9677, #9682 | condizione ridondante × 37; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8778 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9352, #9537 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8779 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #8811, #8882, #8885, #8887, #8920, #8969, #9035, #9037, #9099, #9128, #9189, #9269, #9334, #9395, #9507, #9511, #9535, #9536, #9657, #9659, #9669 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9045, #9108, #9429, #9665 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8781 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9040, #9683 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8785 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9264 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9094 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8786, #8788, #9065, #9245 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8790 `K <- (Al<=0.5, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8792 `K <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8791, #9472 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9088 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8793, #9056, #9364 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9057 `K <- (Al<=0.2, Ca<=2, ID<=12, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8794, #8900, #9055, #9471 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8795, #8862, #8901, #9012, #9058, #9517 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8796 `K <- (Al<=0.7, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8798, #9223, #9365, #9366 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #8799 `K <- (Al<=0.8, ID<=12, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9218, #9369 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9096 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8800, #8902, #9063, #9367 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8801, #8903, #9064, #9164 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9086 `K <- (Ca<=2, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8802 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8804, #8928, #9544, #9546 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8927 `K <- (Al<=1.1, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #8805, #8933, #9545 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8910 `K <- (Ca<=0, Mg<=0.4, Na<=0.5, Si<=1.2) [RHS<=0.6]` | #8806, #8974 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9165 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #8807, #8837, #8874, #9493 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8808 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313, #9594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9397 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #8813, #8886, #9273 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8814 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #8820, #8824, #8938, #9559 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8815 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8835, #9214 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8947 `K <- (Ba<=0, ID<=11, Si<=0) [RHS<=0.6]` | #8816, #9182, #9684 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #8861, #9213, #9519, #9522, #9621 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8948 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #8818 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8819 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #8898, #8940, #8994, #9007, #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8907 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #8822, #8950, #8954, #9127, #9188, #9234, #9495, #9568, #9570, #9615, #9624 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8823 `K <- (Ba<=1, ID<=1, Mg<=0.4, Si<=0.2) [RHS<=0.6]` | #9699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9206 `K <- (Ba<=0, ID<=12, Mg<=0.2, Na<=1.1, Si<=0.7) [RHS<=0.6]` | #8825, #8827, #8860, #9204 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8826 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8999 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #8828, #9203, #9371, #9372, #9374, #9560 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8829 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.1, Si<=1.2) [RHS<=0.6]` | #9205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8830 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #9212, #9379 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9002 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #8831, #8832, #9378, #9380, #9562 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8998 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #8833, #8836, #9209, #9210, #9296, #9370, #9373, #9381, #9384, #9465, #9466, #9467, #9514, #9520 | condizione ridondante × 14 |
| RHS=K, soglia 0.6 | #8834 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #9202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8955, #8957, #9119, #9120, #9122, #9434, #9437, #9481, #9485, #9523, #9525, #9527 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #9124, #9125, #9310, #9393, #9442 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8841 `K <- (Ca<=0, Fe<=0, ID<=5, Si<=1.2) [RHS<=0.6]` | #8868, #8869, #8941, #8942, #8943, #8993, #9021, #9022, #9116, #9190, #9706 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9476 `K <- (Al<=0.4, Ca<=0, ID<=5) [RHS<=0.6]` | #8843, #8844, #8848, #8851, #8852, #8855, #9077, #9151, #9238, #9242, #9294, #9295, #9403, #9461, #9463, #9480, #9541, #9564, #9565, #9575, #9576, #9584, #9603, #9604, #9606, #9611, #9701 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9477 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #8845, #9577, #9605 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8849 `K <- (Ca<=1, ID<=4, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #8846, #9084 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9578 `K <- (Ca<=1, ID<=4, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8847, #9161, #9566 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8850 `K <- (Ca<=1, ID<=3, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9080, #9614 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8853 `K <- (Ca<=1, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8856 `K <- (Ca<=2, ID<=3, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #8987, #9091, #9250 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9383 `K <- (Al<=1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=0.6]` | #8857, #8859, #9398, #9400 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8858 `K <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.2) [RHS<=0.6]` | #9399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8863 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #9300, #9337, #9427, #9526 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9405 `K <- (Ba<=0, Mg<=0.5, Si<=0) [RHS<=0.6]` | #8864, #8865, #8960, #8980, #9184, #9186, #9267, #9280, #9339, #9417, #9418, #9419, #9420, #9421, #9426, #9443, #9488, #9490 | condizione ridondante × 18 |
| RHS=K, soglia 0.6 | #8958 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #9435 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9232 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #8871, #9689 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9032 `K <- (Al<=0, Ca<=1, Na<=0.5, Si<=1.2) [RHS<=0.6]` | #8873, #9543, #9588 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8876, #9069 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8879 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #9102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8880 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.3, Type<=4) [RHS<=0.6]` | #9103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9049 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #8883, #9707 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9137 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #8888, #9003 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9004 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #8889, #8890, #8939, #8995, #9207, #9208, #9222, #9389, #9454, #9455, #9458, #9474, #9563, #9687 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #8891, #9200, #9385 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8893 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #9006, #9386, #9690 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9026 `K <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.6]` | #8895, #9692 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8896 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #8990, #9020, #9059, #9243, #9257 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8897 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #9459 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8899 `K <- (Al<=1.2, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8908 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9288 `K <- (Ca<=0, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #8909, #8936, #9408, #9412, #9452, #9587 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8913 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #9266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8914 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #8917, #8935, #9196, #9547, #9548, #9638, #9639 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #8916, #9307, #9316, #9394 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #8918 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9038 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8919, #9131, #9177, #9503 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9281 `K <- (Ba<=1, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #8921, #9333, #9650, #9664, #9666 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9147, #9555 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8924 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8971, #9142, #9145, #9550, #9557 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #8926, #9193, #9630, #9637 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8929 `K <- (Al<=0.8, Ca<=1, Mg<=0.1, Si<=1, Type<=1) [RHS<=0.6]` | #9633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9635 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=0.6]` | #8930, #8934, #9632, #9634, #9636 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #8932 `K <- (Al<=1.1, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #8931, #9556 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #9433 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317, #9323 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9118 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #8956, #8973, #9117, #9438, #9482, #9483, #9484, #9524 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8962 `K <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #9150, #9534, #9551 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8963 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #8983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8965 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #9645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9268 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #8967, #9019, #9311, #9312, #9314, #9347, #9348, #9349, #9350, #9450 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8968, #9072, #9552 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8977 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #9195, #9282, #9406, #9496, #9662, #9676 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9415, #9422, #9423 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9183 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9134, #9424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8985 `K <- (Ba<=0, Ca<=5, ID<=12, Si<=0) [RHS<=0.6]` | #9048, #9622 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9112 `K <- (Ca<=2, ID<=12, Si<=0) [RHS<=0.6]` | #8986, #9024, #9230, #9231, #9425, #9445, #9446, #9521, #9599, #9620 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #8988 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.2) [RHS<=0.6]` | #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8991 `K <- (Al<=0, ID<=12, Mg<=1.2, Na<=0.5) [RHS<=0.6]` | #9227, #9241, #9244, #9462, #9602, #9610 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #9000 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.2) [RHS<=0.6]` | #9600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9152 `K <- (Al<=1.1, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #9009, #9011, #9285, #9355, #9629 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9010 `K <- (Al<=0.7, Ca<=1, ID<=9, Mg<=0.1, Na<=1.1, Si<=1.2) [RHS<=0.6]` | #9286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9014 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #9023, #9109, #9110, #9508 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9015 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9441 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=0.6]` | #9016, #9018, #9301, #9303, #9304, #9305, #9306 | sbilanciata × 7 |
| RHS=K, soglia 0.6 | #9439 `K <- (Al<=0.7, Ba<=0, Mg<=0.1, Si<=1, Type<=3) [RHS<=0.6]` | #9017, #9302 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9029 `K <- (Al<=0, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=0.6]` | #9139, #9191, #9192, #9631 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9392 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #9031, #9083, #9236, #9341, #9363, #9464, #9486, #9613, #9702, #9704 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #9036 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #9101, #9168, #9590 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132, #9675 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9047 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9668 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9579 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9050, #9075, #9159, #9359, #9625 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9052, #9054, #9079, #9360, #9361, #9362, #9626 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9076 `K <- (Ca<=1, ID<=5, Na<=1.1, Si<=0.3) [RHS<=0.6]` | #9053, #9542, #9581 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9060 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9061, #9247 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9062 `K <- (Al<=0.8, Ca<=3, ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9414 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #9067 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9667 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9068, #9640 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9073 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9263 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9089, #9700 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9259 `K <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9093, #9685 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9115 `K <- (Ca<=2, ID<=1, Si<=0.2) [RHS<=0.6]` | #9095, #9447 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9376 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9097, #9215, #9377, #9469 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9105 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9106 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9510 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #9107, #9416 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9309 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9123, #9440 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9172 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #9140, #9146, #9170, #9171, #9528 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9141, #9143, #9169, #9178, #9530, #9549, #9553 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #9651 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9144, #9148, #9531, #9532 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9149 `K <- (Al<=0.3, Ca<=3, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #9533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9153 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #9162, #9357 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9155 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #9154, #9356, #9358 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9582 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #9156, #9160, #9561, #9608, #9627 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9580 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #9157 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9158 `K <- (Al<=0.7, Ca<=1, ID<=6, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9506 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #9176, #9554 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9179 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #9265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9468 `K <- (Al<=1, Ba<=0, Ca<=2, ID<=6, Na<=0.2) [RHS<=0.6]` | #9211, #9375, #9382, #9515, #9516 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9216 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9219 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9225 `K <- (Ba<=1, ID<=5, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9235, #9518 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9233 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #9688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9703 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #9237 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9479 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #9240 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9254 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #9255, #9693 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9260 `K <- (Al<=0.1, ID<=5, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9460 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9694 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9261, #9697 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9276 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=0.6]` | #9492, #9663, #9672 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9325, #9327, #9332, #9641, #9643 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9678 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9284, #9681 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9340 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #9299, #9444 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9648 `K <- (Al<=0.4, Ca<=3, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9326, #9329, #9330, #9644, #9647 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #9335 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9338 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #9436 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9396 `K <- (Ca<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9346, #9654 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9390 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9391 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #9473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9402 `K <- (Ca<=0, Mg<=0.4, Na<=1.2, Type<=0) [RHS<=0.6]` | #9409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9407 `K <- (Al<=0, Ca<=1, Mg<=1.2, Type<=3) [RHS<=0.6]` | #9494, #9589 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9453 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #9411, #9593 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9448 `K <- (Ba<=0, Na<=0.3, Si<=0) [RHS<=0.6]` | #9489 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9538 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9478 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #9601, #9607 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9595 `K <- (Ba<=0, Ca<=0, Si<=0) [RHS<=0.6]` | #9596, #9653 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9679 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9649 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9709 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #9943 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9710 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #9770, #9803, #9820, #9944, #9963 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #9717 `K <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #9718, #9815, #9838, #9842, #9909 | sbilanciata × 5 |
| RHS=K, soglia 0.5 | #9960 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9719, #9758 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9959 `K <- (Al<=0.5, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #9721, #9843, #9858, #9924, #9935 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9850 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9722, #9844, #9925, #9936, #9955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9723 `K <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9724 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #9782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9727 `K <- (Ba<=1, ID<=12, Mg<=0, Si<=0) [RHS<=0.5]` | #9774, #9873, #9875, #9885, #9898, #9957 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #9728 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #9766, #9805, #9836, #9862, #9884, #9908, #9915, #9958, #9973 | condizione ridondante × 9 |
| RHS=K, soglia 0.5 | #9730 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #9827, #9895, #9921, #9923 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9731 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #9792, #9868, #9888, #9918, #9922, #9940 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9801 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #9733, #9751, #9808, #9832, #9848, #9849, #9927, #9953, #9954 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9742 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #9786, #9864 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9744 `K <- (Al<=1.1, Ba<=0, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9807, #9899 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9745 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #9900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9754 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9856 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9755, #9834, #9912 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9777 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #9763, #9879 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9768 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #9811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9772 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #9902, #9930 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9917, #9941 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9779 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #9919, #9939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9950 `K <- (Al<=0, Ca<=1, ID<=5, Na<=1.1) [RHS<=0.5]` | #9787, #9906, #9974 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9804 `K <- (Al<=0, ID<=8, Mg<=1.2, Na<=0.5) [RHS<=0.5]` | #9788, #9837, #9839, #9907, #9949, #9951, #9975 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9819 `K <- (Al<=0.9, Ca<=0, ID<=1) [RHS<=0.5]` | #9822, #9829, #9841, #9853, #9861, #9971, #9972 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9828 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #9860, #9866, #9903, #9933 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9962 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9840, #9913 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9851 `K <- (Ca<=2, ID<=12, Na<=0.3, Si<=0) [RHS<=0.5]` | #9887, #9904, #9937, #9967, #9968 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9916 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #9886 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9928 `K <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #9976 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #10167 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #9977 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #10052, #10071, #10091, #10159 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #10079 `K <- (Al<=0.1, Mg<=0, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.4]` | #9981, #9986, #9987 | sbilanciata × 3 |
| RHS=K, soglia 0.4 | #9984 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #10102, #10103, #10106, #10107, #10108 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #10059 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #9985, #9990, #10034, #10165 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #10099 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0) [RHS<=0.4]` | #9988, #9989, #10014, #10015, #10065, #10078, #10125, #10126, #10152, #10153, #10166, #10170 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10069 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #9991, #10168 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #9994 `K <- (Al<=0, Mg<=0, Na<=0.3) [RHS<=0.4]` | #10075, #10082, #10111, #10117, #10121, #10150, #10169 | condizione ridondante × 7 |
| RHS=K, soglia 0.4 | #10016 `K <- (Ca<=2, ID<=10, Mg<=0, Na<=0.7, Si<=0) [RHS<=0.4]` | #10017, #10053, #10077, #10083, #10113, #10154, #10155 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.4 | #10023 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #10164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10063 `K <- (Al<=0.1, Ca<=0, ID<=1, Type<=0) [RHS<=0.4]` | #10160, #10161 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10085 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6, Type<=1) [RHS<=0.4]` | #10088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10094 `K <- (Al<=0.1, Ca<=1, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #10100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10116 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #10122, #10142 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10118 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Si<=0.7, Type<=0) [RHS<=0.4]` | #10120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10141 `K <- (Al<=0.4, Mg<=0.2, Na<=0, Si<=0.1) [RHS<=0.4]` | #10145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10180 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #10201, #10241 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #10196 `K <- (Ba<=1, ID<=6, Mg<=0, Si<=0) [RHS<=0.3]` | #10184, #10191, #10212, #10287, #10292, #10301, #10317 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10185 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #10186, #10187, #10223, #10225 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #10188 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0.3]` | #10221, #10290, #10313 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10189 `K <- (Al<=0.6, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.3]` | #10190, #10192, #10209, #10222, #10299 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10275 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10193, #10210, #10211, #10298, #10300, #10306, #10319 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10320 `K <- (Al<=0, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.3]` | #10194, #10218, #10220, #10224, #10231, #10249, #10254, #10255, #10264, #10266, #10277, #10295, #10315, #10322 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10285 `K <- (Al<=0.5, Mg<=0, Si<=0, Type<=0) [RHS<=0.3]` | #10207, #10291, #10312 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10232 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #10267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10236 `K <- (Al<=0.1, Ba<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #10278 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10240 `K <- (Al<=0, ID<=4, Mg<=1.2, Na<=0.5) [RHS<=0.3]` | #10248, #10253, #10321 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10251 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #10310, #10318 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10283 `K <- (Al<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.3]` | #10268, #10269, #10270, #10304 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10473 `K <- (Ca<=2, ID<=4, Na<=0.2, Si<=0) [RHS<=0.2]` | #10331, #10332, #10341, #10351, #10373, #10374, #10375, #10380, #10407, #10415, #10437, #10452, #10453, #10484, #10493, #10502, #10515, #10549 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #10426 `K <- (Al<=0, ID<=8, Mg<=0.1, Na<=0.4) [RHS<=0.2]` | #10334, #10352, #10429, #10458, #10509, #10511, #10546 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.2 | #10394 `K <- (Ba<=1, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10336, #10344, #10346, #10408, #10516 | condizione ridondante × 5 |
| RHS=K, soglia 0.2 | #10510 `K <- (Al<=0.1, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0.2]` | #10338, #10379, #10405, #10532 | condizione ridondante × 4 |
| RHS=K, soglia 0.2 | #10339 `K <- (Al<=0.8, ID<=10, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10398, #10517, #10534 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #10470 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10340, #10384, #10518, #10525, #10537, #10550 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10431 `K <- (Al<=0, ID<=6, Mg<=0.8, Na<=0.4) [RHS<=0.2]` | #10347, #10432, #10460, #10556 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10348 `K <- (Al<=0, ID<=8, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=0.2]` | #10461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10361 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #10505 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #10449, #10451 | condizione ridondante × 2 |
| RHS=K, soglia 0.2 | #10501 `K <- (Al<=0.5, ID<=4, Mg<=0, Si<=0) [RHS<=0.2]` | #10514, #10539, #10551, #10558 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #10611 `K <- (Ca<=1, ID<=4, Na<=0.2, Si<=0) [RHS<=0.1]` | #10573, #10574, #10576, #10578, #10579, #10582, #10583, #10587, #10588, #10590, #10599, #10602, #10617, #10619, #10621, #10636, #10646, #10655, #10657, #10659, #10674, #10690 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #10581 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4, Si<=0.1) [RHS<=0.1]` | #10585, #10589, #10643 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.1 | #10594 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #10684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.1 | #10645 `K <- (Al<=0.3, ID<=4, Mg<=0, Si<=0) [RHS<=0.1]` | #10623, #10663, #10675 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.1 | #10627 `K <- (Ba<=1, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #10686, #10688 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #10742 `K <- (Al<=0.2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0]` | #10692, #10703, #10723 | condizione ridondante × 3 |
| RHS=Ca, soglia 11 | #10752 `Ca <- (Type<=12) [RHS<=11]` | #10748, #10749, #10750, #10751 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10754 `Ca <- (Al<=0.7) [RHS<=10]` | #10755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 10 | #10758 `Ca <- (Type<=4) [RHS<=10]` | #10756, #10757 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10762, #10763, #10767, #10770 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 9 | #10760 `Ca <- (Al<=0.6) [RHS<=9]` | #10769 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10761 `Ca <- (Ba<=0, Si<=1.2) [RHS<=9]` | #10764 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10766 `Ca <- (Mg<=1.2, Si<=1.2) [RHS<=9]` | #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10771 `Ca <- (Al<=0.4) [RHS<=8]` | #10791, #10792 | condizione ridondante × 2 |
| RHS=Ca, soglia 8 | #10773 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10778 `Ca <- (K<=1.2, Na<=1.2) [RHS<=8]` | #10774, #10781, #10787, #10788 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10789 `Ca <- (K<=1.2, Si<=1.2) [RHS<=8]` | #10776, #10783 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10780 `Ca <- (Si<=1.2, Type<=2) [RHS<=8]` | #10782, #10785, #10786 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10821 `Ca <- (ID<=12, K<=0.3) [RHS<=7]` | #10793, #10837, #10840 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10863 `Ca <- (Na<=1.2, Si<=1.2, Type<=2) [RHS<=7]` | #10795, #10796, #10800, #10803, #10806, #10808, #10824, #10830, #10842, #10843, #10844, #10851, #10852 | sbilanciata × 9; condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #10836 `Ca <- (Al<=0.2, Mg<=1.2) [RHS<=7]` | #10797 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10798 `Ca <- (Mg<=1.2, Na<=0.6) [RHS<=7]` | #10828, #10829, #10864 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10799 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #10825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10819 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #10801, #10820, #10822 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #10802 `Ca <- (Ba<=1, K<=1.2, Si<=0.5) [RHS<=7]` | #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10804, #10823, #10845 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10856 `Ca <- (Al<=0.2, ID<=12, K<=0.4) [RHS<=7]` | #10809 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10846 `Ca <- (ID<=5) [RHS<=7]` | #10811 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10812 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #10838, #10839 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10814 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #10817 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10858 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #10818 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10827 `Ca <- (K<=0.2, Na<=0.7) [RHS<=7]` | #10848, #10849 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #10861 `Ca <- (K<=1.2, Si<=0.2) [RHS<=7]` | #10831, #10850, #10855 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10905, #10958 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10867 `Ca <- (Al<=0.8, Na<=1.2, Si<=0.5) [RHS<=6]` | #10932, #10956, #10965, #11004 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10922, #10975 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10894, #10910, #10962, #10967 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10871 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #10876, #10895 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #10872 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #10896, #10942, #10968, #10991 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10913 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #10873, #10959 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10875 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #10874, #10880, #10931 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10877 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #10878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #10881, #11001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10882, #10897, #10900, #10923, #10940, #10982, #10984, #11000 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10883, #10884, #10916, #10934, #10935, #10938, #10941, #10943, #10950, #10964, #10966, #10979, #10981, #10986 | condizione ridondante × 14 |
| RHS=Ca, soglia 6 | #10914 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #10885, #10903, #10960 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10977 `Ca <- (K<=0.5, Na<=0.8, Si<=1.2) [RHS<=6]` | #10886, #10887, #10889, #10892, #10936, #10947, #10948 | condizione ridondante × 7 |
| RHS=Ca, soglia 6 | #10972 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #10888, #10890, #10973 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10891 `Ca <- (Al<=0.8, K<=1.2, Na<=0.5, Si<=1.2) [RHS<=6]` | #10946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10992 `Ca <- (Al<=0.7, K<=0.3, Si<=1.2, Type<=0) [RHS<=6]` | #10898, #10994 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10909 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #10899, #10988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10921 `Ca <- (Ba<=1, Na<=1, Si<=0.2) [RHS<=6]` | #10901, #10933, #11008 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10915 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.6) [RHS<=6]` | #10920, #10963, #10976 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10944 `Ca <- (Al<=1.2, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #10945, #10980 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10951, #10954, #10955 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #11007 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #10952, #10953 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10974 `Ca <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=6]` | #10969, #10970, #10987, #10997, #10998 | condizione ridondante × 5 |
| RHS=Ca, soglia 6 | #10971 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #10996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10983 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #10989 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11010 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #11098, #11102, #11251 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11011 `Ca <- (Al<=1.2, ID<=4, Na<=0.4) [RHS<=5]` | #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11012, #11157, #11258, #11259, #11260 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11013, #11141, #11158, #11283 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11261 `Ca <- (Al<=0.1, ID<=12, K<=0.3) [RHS<=5]` | #11014, #11016, #11086 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11015 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #11160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11166 `Ca <- (Mg<=1.2, Na<=0.3, Type<=2) [RHS<=5]` | #11018, #11031, #11167, #11170 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11021, #11028, #11029, #11056, #11130, #11133, #11184, #11195, #11227, #11228, #11289 | condizione ridondante × 11 |
| RHS=Ca, soglia 5 | #11022 `Ca <- (Al<=0.7, Na<=1.2, Si<=0) [RHS<=5]` | #11026, #11040, #11042, #11043, #11054, #11104, #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11115 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #11024 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11025 `Ca <- (Al<=0.4, Na<=0, Si<=1.2) [RHS<=5]` | #11078, #11097, #11203 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #11149 `Ca <- (Al<=0, Mg<=1.2) [RHS<=5]` | #11027, #11204 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11177 `Ca <- (Al<=0.1, Mg<=1.2, Type<=4) [RHS<=5]` | #11032, #11208, #11239 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11033, #11034, #11036, #11051, #11052, #11053, #11094, #11095, #11144, #11146, #11147, #11150, #11152, #11171, #11178, #11202, #11219, #11223, #11240, #11263, #11266, #11267, #11285, #11286, #11287 | condizione ridondante × 25 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11109, #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11044 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #11076, #11154 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11045 `Ca <- (Mg<=1.2, Si<=1.2, Type<=1) [RHS<=5]` | #11145, #11175, #11220, #11222 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11046 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #11143, #11151, #11179, #11212, #11215, #11216, #11264 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11224 `Ca <- (K<=1.2, Na<=0.6, Si<=0.2) [RHS<=5]` | #11047, #11067, #11069, #11211 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11279 `Ca <- (ID<=12, Na<=1, Si<=0.2) [RHS<=5]` | #11048, #11275 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11049 `Ca <- (ID<=12, K<=0.4, Si<=0.3) [RHS<=5]` | #11127, #11282 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11108 `Ca <- (ID<=12, K<=0.1) [RHS<=5]` | #11050, #11080, #11119, #11120, #11137, #11174, #11271 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11065 `Ca <- (Al<=0.7, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #11057, #11058, #11181, #11191 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #11230 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #11059, #11062, #11068, #11182 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11060 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #11180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11236 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #11063, #11071, #11072, #11075, #11077, #11161, #11233, #11235 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11064 `Ca <- (Al<=0.4, K<=1.2, Na<=0.3, Si<=1.2) [RHS<=5]` | #11186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11232 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #11066, #11187 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11070, #11073, #11074, #11234 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11081 `Ca <- (K<=0.5, Na<=1.2, Si<=0, Type<=0) [RHS<=5]` | #11196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082, #11093 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11085 `Ca <- (K<=0.2, Na<=1.1, Si<=1.1, Type<=0) [RHS<=5]` | #11084, #11122 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11172, #11173, #11262, #11274 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11092, #11246 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11139, #11255 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11111 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #11213 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11126 `Ca <- (Al<=0.4, ID<=12, Si<=0.5) [RHS<=5]` | #11112, #11165, #11253 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11201, #11221, #11268, #11284 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11118 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #11132, #11225, #11291 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11244 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11121, #11247, #11248 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11124 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #11129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11125 `Ca <- (Al<=0.2, ID<=12, Si<=0.6) [RHS<=5]` | #11277 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11131 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #11188, #11189 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11231 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #11134, #11292 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11217 `Ca <- (Al<=1.2, ID<=10, Mg<=1.2) [RHS<=5]` | #11136, #11138, #11140, #11168, #11218, #11265, #11270 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11159 `Ca <- (ID<=12, K<=0.4, Na<=0.2) [RHS<=5]` | #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11162 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #11163, #11164, #11169, #11176 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11190 `Ca <- (Al<=0.4, Na<=0.5, Si<=0.9, Type<=1) [RHS<=5]` | #11192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11194 `Ca <- (Al<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=5]` | #11249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11290 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #11199, #11200 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11214 `Ca <- (Mg<=0.4, Na<=0.4, Si<=1.2) [RHS<=5]` | #11238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11250 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #11243 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11273 `Ca <- (Al<=0.3, ID<=12, Na<=0.6, Si<=1.2) [RHS<=5]` | #11276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11447 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=4]` | #11293, #11308, #11310, #11323, #11324, #11332, #11334, #11352, #11373, #11380, #11383, #11385, #11386, #11402, #11413, #11414, #11433, #11434, #11443, #11444, #11446, #11449, #11468, #11473, #11474, #11481, #11483, #11484, #11496, #11514, #11544, #11557, #11594, #11595, #11597 | condizione ridondante × 22; sbilanciata × 13 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295, #11348 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11472 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #11296, #11321, #11518 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11298, #11407, #11412, #11509, #11523, #11602 | condizione ridondante × 6 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340, #11487 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11300 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #11409, #11519, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #11301 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #11489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11605 `Ca <- (Na<=0.1, Si<=0.2, Type<=4) [RHS<=4]` | #11302, #11410, #11520 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11303 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #11367 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11318, #11325, #11586, #11589 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11307 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0) [RHS<=4]` | #11363, #11506 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11485 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.5, Type<=4) [RHS<=4]` | #11309, #11331, #11333, #11338, #11381, #11451, #11469, #11528, #11530, #11552, #11596 | sbilanciata × 7; condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11450 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.9, Si<=0.6) [RHS<=4]` | #11311, #11379, #11382, #11401, #11513, #11555, #11588 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11313 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #11542 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11314 `Ca <- (ID<=2, K<=0.3, Si<=1.2) [RHS<=4]` | #11539 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11317 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #11339, #11411, #11445, #11517, #11522, #11529, #11553, #11554 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470, #11497 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11590 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #11326, #11329, #11400, #11593 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11390 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=4]` | #11327 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11587 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #11328, #11336, #11398 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11335 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #11330, #11337, #11384, #11387 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11341 `Ca <- (Al<=0.1, K<=0.2, Na<=1.2, Si<=0.2) [RHS<=4]` | #11346, #11369, #11416 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11344, #11393 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11345 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #11366, #11415, #11423 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349, #11368 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11350, #11515, #11599 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11477 `Ca <- (ID<=12, K<=0.5, Na<=1.2, Si<=0.2) [RHS<=4]` | #11351, #11370, #11551, #11559 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11357 `Ca <- (K<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11353, #11426, #11427, #11428, #11429, #11430 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11359 `Ca <- (K<=0.2, Na<=1, Si<=1.1, Type<=0) [RHS<=4]` | #11354, #11527 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11521 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #11355 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11378, #11422 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11362, #11424 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11376 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #11364, #11365, #11464, #11575 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11371 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #11490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11437 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Type<=2) [RHS<=4]` | #11374, #11438 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11375 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.1) [RHS<=4]` | #11408, #11486, #11508 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11388 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #11573, #11608 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11562 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11535 `Ca <- (Al<=0.1, ID<=7, K<=1.2, Si<=1) [RHS<=4]` | #11395, #11465 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11568 `Ca <- (Al<=0.5, K<=1, Mg<=1.2, Na<=0.6) [RHS<=4]` | #11399, #11448, #11493, #11533, #11550, #11556, #11565, #11566, #11584 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11404 `Ca <- (Al<=0.8, ID<=12, Si<=0) [RHS<=4]` | #11406, #11580, #11582 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11405 `Ca <- (Al<=0, ID<=10, Si<=1.2) [RHS<=4]` | #11538 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11500 `Ca <- (Al<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11419, #11431 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11510 `Ca <- (Al<=1.2, Mg<=1.2, Si<=1.2, Type<=1) [RHS<=4]` | #11435, #11482, #11492, #11512 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11436, #11479, #11494, #11532, #11534, #11546, #11569 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11564 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Na<=1.1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11558, #11560, #11567 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #11453 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11455, #11600 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11516 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.4) [RHS<=4]` | #11454 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11457 `Ca <- (ID<=12, K<=0.1, Na<=1.1) [RHS<=4]` | #11475, #11476 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11488 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #11598 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11498, #11504, #11505 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11531 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #11545, #11583, #11585 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11578 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=1) [RHS<=4]` | #11536, #11540 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11576 `Ca <- (Al<=0.2, ID<=12, Na<=1.2, Si<=0.5) [RHS<=4]` | #11537, #11541 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11561 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.2, Na<=1.2) [RHS<=4]` | #11549 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11577 `Ca <- (Al<=0.1, ID<=12, Na<=0.4, Si<=1.1) [RHS<=4]` | #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11612 `Ca <- (Al<=0, ID<=10, Na<=0.9) [RHS<=3]` | #11628, #11796, #11799, #12013, #12160, #12212 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11976 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #11613, #11616, #11622, #11833, #11840, #11858, #11870, #11909, #12017, #12099, #12107, #12246, #12256, #12288, #12340, #12346 | condizione ridondante × 11; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11618, #11675, #11681, #11905, #11937, #11967, #11982, #12073, #12199, #12359, #12433 | condizione ridondante × 12 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #12026, #12360, #12399, #12459 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11619, #11624, #11908, #12097, #12103, #12253, #12281 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12222 `Ca <- (K<=0.8, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #11620, #11914, #11962, #11984, #12022, #12096, #12102, #12217, #12248 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12040 `Ca <- (Al<=0.6, Mg<=1.2, Na<=0) [RHS<=3]` | #11621, #11729, #12207, #12366, #12457 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11623 `Ca <- (Al<=1.2, Ba<=2, Mg<=0.3, Na<=0) [RHS<=3]` | #12098, #12361, #12362, #12396 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12227 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=3]` | #11625, #11989, #12018, #12276 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11626 `Ca <- (Al<=1, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #11640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11783 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=3]` | #11629, #12010, #12161, #12408, #12411, #12412 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #11782, #12108, #12231 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11631 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.1) [RHS<=3]` | #12110, #12113, #12115, #12168, #12238 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11635 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #11726, #11727, #11737, #11742, #12138, #12142, #12380, #12393 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #11758, #11920, #11942, #11944, #12129, #12381, #12383, #12386, #12395, #12400, #12451, #12463, #12464 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11686, #11845, #11881, #11888, #12189, #12239, #12240, #12351, #12353, #12379, #12387, #12392, #12482 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11673 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #11639, #11994 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11762 `Ca <- (Al<=0, Mg<=1.2, Si<=0.8) [RHS<=3]` | #11641, #11948, #12039, #12385, #12496, #12497 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12315 `Ca <- (ID<=12, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=3]` | #11643, #12012, #12159, #12311, #12322 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11644, #11707, #11708, #11709, #11874, #12005, #12326 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11654 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11645, #11646, #11873, #12002, #12007, #12228, #12467 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12401 `Ca <- (Al<=0.5, ID<=12, Mg<=0.9, Si<=0.3) [RHS<=3]` | #11647, #11649, #11711, #12004, #12312 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11710 `Ca <- (Al<=0.5, ID<=10, K<=1.2, Na<=1.2, Si<=0.3) [RHS<=3]` | #11648, #12003 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12065 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #11650, #11653, #11712, #12008, #12309, #12318, #12470 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12316 `Ca <- (ID<=10, K<=0.5, Na<=1.2, Si<=0.2) [RHS<=3]` | #11651, #11655, #12006, #12471 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12317 `Ca <- (ID<=12, K<=1.2, Na<=0.8, Si<=0.2) [RHS<=3]` | #11656, #12472 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12324 `Ca <- (ID<=12, K<=1.2, Na<=0.5, Si<=0.3) [RHS<=3]` | #11657, #12469 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12070 `Ca <- (ID<=3, K<=1.2, Si<=0.3) [RHS<=3]` | #11658, #11685, #11954, #12323, #12473 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11752 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11660 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #11733 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12139 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #11662, #11755 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11663 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #11998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11674 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #11664, #11931, #11934 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11667 `Ca <- (Al<=0.5, K<=0, Na<=1.1, Type<=0) [RHS<=3]` | #11665, #11728, #11753, #12128 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11930 `Ca <- (Al<=0.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11666, #11717, #11718, #11743, #11744, #12000 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11669, #11671, #11786, #11792, #11793, #11964, #12049, #12054, #12055, #12057, #12058, #12235, #12237 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #12479 `Ca <- (ID<=12, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #11670, #11791, #11794, #12304, #12480 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11672 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #11926 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12074 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #11676, #11680, #11936, #12080, #12352, #12382, #12487, #12488 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #11938 `Ca <- (Al<=0.9, K<=0, Mg<=1.2, Si<=0.3) [RHS<=3]` | #11677, #11682, #12489 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11939 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #11678, #12077 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11882 `Ca <- (K<=0.4, Mg<=1.2, Si<=0.2, Type<=4) [RHS<=3]` | #11679, #11702, #11941, #12016, #12078 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12062 `Ca <- (ID<=4, K<=1.2, Si<=0.2) [RHS<=3]` | #11684, #11953 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12279 `Ca <- (K<=1.1, Mg<=0.3, Na<=0.9, Si<=1) [RHS<=3]` | #11687, #11689, #11705, #11764, #11768, #11778, #11860, #11861, #11915, #12219, #12252, #12261, #12274 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12266 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #11688, #11695, #11763, #11769, #11770, #11771, #11772, #11777, #11826, #11835, #11836, #11847, #11849, #11850, #11852, #11853, #12033, #12091, #12095, #12268, #12272, #12290, #12330, #12333, #12337, #12431 | condizione ridondante × 22; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11691, #11692, #11834, #11890, #11892 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12295 `Ca <- (K<=0.2, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=3]` | #11693, #11810, #11812, #11813, #11817, #11822, #11823, #11841, #11848, #11856, #11865, #11866, #11878, #11886, #11887, #12225, #12243, #12251, #12267, #12271, #12273, #12284, #12327, #12328, #12329, #12331, #12339, #12372, #12485 | condizione ridondante × 23; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11694, #11765, #11857, #11940, #12034, #12046, #12076, #12190, #12432 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12427 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #11696, #11854, #11855, #11872, #11876, #11879, #11880, #11896, #11899, #12194, #12244, #12254, #12255, #12263, #12334, #12338, #12486 | condizione ridondante × 14; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11698, #11830, #11859, #11867, #11869, #12045, #12343, #12348, #12429 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12021 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=3]` | #11699, #11773 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12014 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11700 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11885 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=3]` | #11701, #11704, #11811, #11871, #11943, #11945, #12291 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12285 `Ca <- (K<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=3]` | #11706, #11828, #11829, #11843, #11862, #11863, #11864, #11877, #12200, #12282, #12341, #12342, #12344, #12484, #12492, #12495 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11713 `Ca <- (Al<=0.5, ID<=12, K<=0.2, Na<=0.8, Si<=1.2) [RHS<=3]` | #11875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734, #12172 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12173, #12174 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11925 `Ca <- (Al<=0.2, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11719, #11720 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11933 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11721 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11722 `Ca <- (Al<=0.3, K<=0.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12032 `Ca <- (Na<=0.4, Si<=0.2, Type<=0) [RHS<=3]` | #11724, #12141 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11725, #11747, #11749, #11751, #12135, #12136, #12397 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11883 `Ca <- (K<=0, Mg<=1.2, Si<=1.1, Type<=3) [RHS<=3]` | #11732, #12216, #12280, #12491 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11735 `Ca <- (Al<=0.6, K<=0.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11736 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12131 `Ca <- (K<=1.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #11738, #11957 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12137 `Ca <- (K<=0.3, Na<=1.2, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #11921, #11928, #12140, #12147 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11745 `Ca <- (Al<=0.2, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11746 `Ca <- (Al<=0.2, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11932 `Ca <- (Al<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #11748, #12149 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12148 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #11750 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12143 `Ca <- (K<=0.1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11756 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11757 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #12389, #12452 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11759 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #12376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11761 `Ca <- (Al<=0.5, Mg<=0.3, Si<=0) [RHS<=3]` | #12462 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12428 `Ca <- (Ba<=0, Mg<=1.2, Si<=0.8, Type<=2) [RHS<=3]` | #11766, #11818, #11827, #11851, #12043, #12044, #12151, #12153, #12154, #12156, #12193, #12195, #12196, #12204, #12430 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12277 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #11767, #12019, #12083, #12085, #12086, #12087, #12215, #12292 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11774 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=3]` | #11832, #12345, #12349 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12023 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=3]` | #11775, #12100 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12293 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #12025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12028, #12127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12063 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #11780, #12052, #12229, #12478 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12474 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #11781, #12048 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12300 `Ca <- (ID<=2, K<=0.3, Na<=1.2) [RHS<=3]` | #11784, #12056, #12059, #12109, #12236, #12409 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11785, #11790, #12402, #12404, #12481 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11789 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #11787, #12111 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12405 `Ca <- (Al<=0.3, ID<=11, K<=1.2, Si<=0.3) [RHS<=3]` | #11797, #12180 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12066 `Ca <- (ID<=12, K<=0.5, Si<=0) [RHS<=3]` | #11798, #11806, #12181, #12188, #12406, #12425, #12426 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12415 `Ca <- (Al<=0.1, ID<=7, K<=1.2, Si<=0.7) [RHS<=3]` | #11800, #12182 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12416 `Ca <- (Al<=0.2, ID<=11, K<=1.2, Si<=0.5) [RHS<=3]` | #11801, #12183, #12413, #12417 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #11802, #12184 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #11803, #12185, #12418, #12421, #12423 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12069 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #11804, #12186 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12213 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #11805, #12187, #12410, #12420, #12424 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #12042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #11807, #12305 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12466 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.2) [RHS<=3]` | #11809, #11819, #11844, #11901, #11970, #11977, #12093, #12150, #12197, #12363, #12364, #12365, #12439 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #11814, #11815, #11821, #11894, #11898, #11903, #11907, #11975, #12152, #12155, #12198, #12205, #12242, #12332, #12335, #12437, #12446 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11816, #11897, #11902, #11906, #11978, #11981, #11992, #12245, #12247, #12262, #12336, #12373, #12436, #12440 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12493 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Si<=0.6, Type<=3) [RHS<=3]` | #11820, #11824, #11831, #12094, #12192, #12201, #12494 | sbilanciata × 7 |
| RHS=Ca, soglia 3 | #12283 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.4, Si<=1) [RHS<=3]` | #11825, #11842, #12265 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12105 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #11837, #12347 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #11838, #12084, #12088, #12089, #12092, #12264, #12448 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12287 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #11839, #11868, #12106 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11846, #11988, #12101, #12206, #12294, #12354, #12394, #12458, #12460, #12461 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11884, #11973, #12047, #12441, #12442, #12443, #12490 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12388 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #11889, #12203 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #11910, #11911, #12249, #12257, #12258, #12259 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #11893 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.7, Type<=2) [RHS<=3]` | #11895, #12241 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11969 `Ca <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.9) [RHS<=3]` | #11900, #12090, #12438 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11968 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11904, #11912, #11966, #11980, #11985, #11987, #12226, #12434, #12444, #12445 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #11913, #12169, #12202, #12218, #12260, #12435, #12447 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11916 `Ca <- (Al<=0.8, Na<=1, Si<=0, Type<=0) [RHS<=3]` | #11923, #11955, #12126 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #12029 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #11917 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11918 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #11958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11922 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #12175 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11927 `Ca <- (Al<=0, Na<=1, Si<=0.4, Type<=2) [RHS<=3]` | #12176 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11935 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #11946, #12403 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11947 `Ca <- (Al<=0.9, K<=1.2, Mg<=0.2, Si<=0.1) [RHS<=3]` | #12269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12075 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #11949, #12455 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11950 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #12116, #12118 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #12124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11956 `Ca <- (Ba<=0, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #12145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #11959, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12221 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.2, Type<=4) [RHS<=3]` | #11960, #11979 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11990 `Ca <- (Al<=1.1, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11961, #11965 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11991 `Ca <- (Al<=1.1, K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11963, #11983 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11995 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #12117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11997 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #11999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #12011 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12024, #12104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12030 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #12031, #12377 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #12035 `Ca <- (Al<=0.3, Mg<=1, Na<=0.1) [RHS<=3]` | #12449 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #12356, #12453 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12053 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12303 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12060 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #12061, #12164 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12064 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #12214, #12325 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #12419, #12422 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12072 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #12079, #12082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12112 `Ca <- (Al<=1.2, Ba<=0, ID<=9, Mg<=1.2, Na<=1.2) [RHS<=3]` | #12114, #12167 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12122 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #12125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12307 `Ca <- (Ba<=2, Mg<=0.2, Na<=0) [RHS<=3]` | #12134 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12157 `Ca <- (Al<=0.9, ID<=12, K<=0, Na<=1.1) [RHS<=3]` | #12163, #12308, #12320, #12414 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 3 | #12162 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.2) [RHS<=3]` | #12319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12321 `Ca <- (ID<=12, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #12165, #12313 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12191 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #12483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12224 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #12250 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12301 `Ca <- (ID<=12, K<=0.2, Na<=0.1) [RHS<=3]` | #12468 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12350 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.4, Type<=0) [RHS<=3]` | #12391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12355 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.2, Type<=1) [RHS<=3]` | #12384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12367 `Ca <- (Al<=1.2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #12368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12370 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=3]` | #12371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #12948, #13801 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12503 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #13362 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13639 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #12505, #12853, #13102, #13876, #13961 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13968 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.7) [RHS<=2]` | #12506, #12510, #12642, #14017 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13640 `Ca <- (ID<=12, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #12507, #12514, #12630, #13649, #13869 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13605 `Ca <- (Al<=0.4, ID<=12, K<=0, Na<=1.1) [RHS<=2]` | #12508, #12628, #12629, #12638, #12646, #12840, #12841, #13108, #13110, #13648, #13650, #13654, #13659, #13690, #13973 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12852 `Ca <- (Al<=0, ID<=9, Si<=0.2, Type<=0) [RHS<=2]` | #12509, #12512, #12513, #13962 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13970 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #12511 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12795 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=1) [RHS<=2]` | #12515, #12516, #12793, #13295, #13681, #13740 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12517 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #12527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13943 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=2]` | #12518, #12546, #12818, #12831, #12834, #13296, #13888, #13983, #14065 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #13297 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #12519, #12585, #12587, #12589, #12592, #12593, #12825, #12827, #12828, #13300, #13889 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #12521, #13559 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #12811, #13560 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12524 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=2]` | #12523, #13303 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12548, #12835, #13304, #13942, #13982, #14062 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12526, #13696, #13945 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13314 `Ca <- (Al<=0.8, K<=1.2, Mg<=0, Na<=0.2) [RHS<=2]` | #12528, #12529, #13389 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13412 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #12530, #13460 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12531 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #13335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #12532, #13148, #13214, #13387, #13518, #13635, #13756, #13783 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13416 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #12533, #13317, #13898 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13417 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #12534, #12726, #12746, #12904, #13004, #13213, #13277, #13379, #13401, #13421, #13903, #14038, #14043, #14046 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #13201, #13925, #14003 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13326 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12536, #12752, #12961, #12992, #12993, #12994, #13211, #13276, #13330, #13331, #13380, #13381, #13391, #13900, #14004 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12537, #12690, #13219, #13392 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12538 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.3, Na<=0) [RHS<=2]` | #12710, #12745, #12898, #12930, #13320, #13511, #13520 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12539, #12689, #12727, #13006, #13212, #13221, #13222, #13270, #13325, #13397, #13472, #13637, #13785, #13792, #13907, #13908, #14013, #14026 | condizione ridondante × 18 |
| RHS=Ca, soglia 2 | #12540 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0) [RHS<=2]` | #12545, #12607, #13224, #13227, #13266, #13458, #13793, #14025 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12541 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #13946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12542 `Ca <- (Ba<=1, ID<=12, Mg<=0, Si<=0.3) [RHS<=2]` | #12605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13947 `Ca <- (Al<=0.5, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #12547, #12832, #13981, #14095 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12549, #12836 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14064 `Ca <- (Al<=0.8, ID<=9, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12550, #12837 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13953 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=2]` | #12551, #12845 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13944 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Si<=0.1) [RHS<=2]` | #12552, #12839, #13287, #13950 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13442 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #12553, #12555, #12560, #13428, #13540, #13543, #13682, #13691, #13692, #13741, #13742, #13747 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13436 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #12554, #13437, #13446, #13448, #13556, #13687, #13744 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12814 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.2) [RHS<=2]` | #12556, #12644, #12798, #13301, #13536, #13548, #13625, #13657, #13684, #13739, #13815 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13699 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12557, #12558, #12647, #13299, #13545, #13557, #13658, #13694, #13749, #13750, #13807 | sbilanciata × 11 |
| RHS=Ca, soglia 2 | #13555 `Ca <- (Al<=0.3, Ba<=0, ID<=10, Mg<=0.8, Na<=1) [RHS<=2]` | #12559, #12565 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #12561, #12591, #12807, #13441, #13693, #13698, #13705, #13708, #13711, #13810 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13433 `Ca <- (ID<=9, K<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12562, #12652, #12819, #13109, #13615, #13660, #13686, #13713, #13743, #13754, #13872, #13972 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #12563, #12588, #12590, #12823, #12824, #13688, #13746, #13890, #13891 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #12564, #13549, #13550, #13701, #13702, #13703, #13704, #13706, #13753, #13812 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #12566, #12654, #13546, #13695, #13697, #13700, #13808 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12790 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12567, #12601, #12782, #13388, #13930 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12760 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #12570, #12571, #12863 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12780 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.6, Type<=2) [RHS<=2]` | #12572 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12573 `Ca <- (Ba<=0, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #12574, #13236 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13254 `Ca <- (Fe<=0, ID<=9, K<=1.2, Na<=0.5, Si<=0.2) [RHS<=2]` | #12575, #13066 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13877 `Ca <- (ID<=9, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=2]` | #12577, #12578, #12632, #12633, #13342, #13875, #14054 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #12581, #13363, #13887, #14057 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12583 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #13561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13288 `Ca <- (ID<=9, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #12586, #12826, #13278, #13280, #13281, #13290, #13298 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12597 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #12769, #13524, #13764 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12599 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #13583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12603 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #13313 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12609 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #12610, #12842, #12843, #12844, #13534 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #12612, #12668, #12669, #12867, #12869, #12893, #12894, #12918, #13022, #13139, #13140, #13141, #13463, #13473, #13512, #13521, #13591, #13837 | condizione ridondante × 17; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13242 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.2, Si<=0) [RHS<=2]` | #12613, #12615, #12868, #12929, #12931, #12963, #12968, #12969, #13005, #13079, #13143, #13180, #13230, #13594, #13596, #13667, #13668, #13672, #13795, #14041 | condizione ridondante × 17; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13933 `Ca <- (Al<=0, Mg<=1.2, Si<=1, Type<=1) [RHS<=2]` | #12614, #12617, #12621, #12622, #12917, #12957, #13247, #13250, #13517, #13528, #13666, #14040, #14090 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #12680, #12712, #12887, #14070 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12618, #12619, #12911, #12960, #12984, #13156, #13485, #13588, #13662, #13822 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #13245 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #12620, #12701, #12927, #12928, #12970, #13096, #13165, #13374, #13661, #13677, #13799, #13800, #14045, #14088 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #13385 `Ca <- (Ba<=0, Mg<=1.2, Na<=1.1, Si<=0) [RHS<=2]` | #12623, #12750, #13422, #13505, #13527, #13669, #13956 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13249 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #12624, #13989, #14091 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13370 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=0.2) [RHS<=2]` | #12625, #13423, #13531 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13356 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #12631 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13652 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #12634, #12635, #12636, #12637, #13653, #13656 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #12639, #13651, #13885 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12640, #12803, #13966 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12796 `Ca <- (Al<=0, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12641, #13265, #13608, #14019, #14022 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12648 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #12645, #12650, #13103, #13107, #13260, #13410, #13655, #14020 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13964 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #12649 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #12651, #13105 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13616 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=1) [RHS<=2]` | #12653, #13883 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12747 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655, #12714, #12728, #12912, #12913, #13037, #13051, #13052, #13053, #13127 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13456 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=2]` | #12656, #12658, #12732, #13031, #13038, #13490, #13817, #13853 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12739 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #12657, #12666, #12675, #12731, #12733, #12743, #12749, #13034, #13043, #13050, #13055, #13056, #13495, #13500, #13501, #13503, #13504, #13508, #13819, #13856, #13857 | condizione ridondante × 11; sbilanciata × 10 |
| RHS=Ca, soglia 2 | #13454 `Ca <- (Al<=0.8, Ba<=1, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=2]` | #12659, #13047, #13197, #13204, #13823, #13824, #13826, #13827, #13828, #13829, #13830 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13338 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.6) [RHS<=2]` | #12660, #12716, #12717, #12857, #13019, #13020, #13216, #13452, #13471, #13825, #14011 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #13377 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #12661, #12662, #12663, #12664, #12703, #12725, #12755, #12910, #12935, #13125, #13126, #13133, #13159, #13402, #13462, #13818 | condizione ridondante × 16 |
| RHS=Ca, soglia 2 | #13399 `Ca <- (Ba<=0, K<=0.9, Mg<=0.3, Na<=1, Si<=1.2, Type<=1) [RHS<=2]` | #12665, #13128, #13398, #13403 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13997 `Ca <- (Al<=0.4, Ba<=0, K<=1.2, Mg<=0.3, Na<=1) [RHS<=2]` | #12667, #13200, #13202, #13509, #13514, #13923, #13924, #13927, #14002 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13845 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=1.2, Si<=0.2, Type<=4) [RHS<=2]` | #12670, #13136, #13138 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13239 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #12671, #13243, #13848 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12860 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12672, #13046 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13041 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #12673, #13025, #13168, #13854 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12900 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #12674, #12902, #12903, #13121, #13123, #13157, #13171, #13172, #13174, #13175, #13488 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13728 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #12676, #12707, #12954, #12977, #12978, #13077, #13198, #13787, #13895 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13727 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #12677, #13074 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13073 `Ca <- (K<=0.9, Mg<=0.7, Na<=0.8, Si<=1.1, Type<=0) [RHS<=2]` | #12678, #12975, #12991, #13075, #13076, #13085, #13088, #13089, #13092, #13093, #13098, #13114, #13116, #13117, #13118, #13149, #13151, #13152, #13154, #13158, #13160, #13161, #13162, #13163, #13177, #13191, #13192, #13390, #13400, #13763, #13779, #13782, #13849, #13855, #13862, #13867 | condizione ridondante × 22; sbilanciata × 14 |
| RHS=Ca, soglia 2 | #12724 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=2]` | #12679, #13396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13196 `Ca <- (K<=1.2, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12685, #12693, #12700, #12971, #12972, #12989, #13932, #13987, #14082 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #12682, #13061, #13063, #13220, #13519, #13630, #13831, #13832, #13916, #13917, #13920, #13921, #13922, #13996, #13998, #14009 | condizione ridondante × 16 |
| RHS=Ca, soglia 2 | #12683 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #12684, #12730, #13513, #13833, #13834 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13732 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #12686, #13099, #13190, #13733, #13778, #13790 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12687, #12856, #13479 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12874 `Ca <- (Al<=1.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=2]` | #12688, #12718 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12691, #12711, #12751, #12942, #13394, #13859, #13860 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #14042 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.8, Si<=0) [RHS<=2]` | #12692, #12891, #12932, #12967, #13181, #13671 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13193 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12974, #13083, #13931, #13985 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13737 `Ca <- (K<=1.2, Mg<=1.2, Na<=0, Type<=0) [RHS<=2]` | #12695, #13206 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13095 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=2]` | #12696, #12697, #13090 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12702, #12742, #12748, #13033, #13040, #13122, #13173, #13487, #13507 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #12699, #13780, #13906 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13491 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Na<=0.3, Si<=1) [RHS<=2]` | #12705, #12734, #12735, #12736, #12737, #12753, #12757, #12905, #12906, #12907, #12908, #12909, #13013, #13035, #13036, #13124, #13189, #13492, #13493, #13863 | sbilanciata × 14; condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #12706, #12722, #12754, #13273, #13629, #13633, #13765, #13767, #13858, #14006 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13467 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1) [RHS<=2]` | #12708, #13028, #13058, #13062, #13404, #13820, #13839, #13861 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13097 `Ca <- (K<=1.1, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12709, #12990, #13091 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12713 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13054, #13064 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12738 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.2) [RHS<=2]` | #12715, #13017, #13018, #13059, #13510, #13842 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12921 `Ca <- (Al<=1.2, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12719, #12723, #12877, #12926, #12933, #13169, #13395, #13475 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12880 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #12720, #13478 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14047 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #12995, #14039 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13376 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #12729, #12756, #13484 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12740, #12896, #13016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741, #12744, #12923, #12940, #12941, #12943, #13057, #13170, #13176, #13187, #13499, #13502 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #13241 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #12758 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12864 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #12761, #12866, #14071, #14077 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13646 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #12763, #12764, #12768, #13233, #13579 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13904 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0, Type<=0) [RHS<=2]` | #12766 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13371 `Ca <- (Ba<=0, Mg<=0.5, Na<=1.2, Si<=0) [RHS<=2]` | #12770, #13427, #13506, #13568, #13986 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12771 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #12774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13569 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #12772, #13570, #13624 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12781 `Ca <- (Al<=1.2, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #12779, #12784, #13620 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13315 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12783, #12785, #12945, #13572, #13786 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13586 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #12787, #12788, #13309, #14079, #14080 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13645 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #12789, #13587 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13577 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.1) [RHS<=2]` | #12791, #13307, #13603 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12792 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=1) [RHS<=2]` | #13279, #13432 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12794 `Ca <- (Al<=0.7, ID<=12, Mg<=0, Na<=0.4) [RHS<=2]` | #13284, #13910 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12797, #12821, #12848, #12849, #12850, #13282, #13294, #13364, #13367, #13429, #13430, #13535, #13641, #13683, #13726, #13738, #13886, #13955, #13974, #13979, #13980, #14058, #14092, #14093, #14094 | condizione ridondante × 24; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12804 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=2]` | #14018 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12805 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #13552, #13707, #13809 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #12808, #13710, #13715, #13716, #13811, #13814 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12812 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13305 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13447 `Ca <- (ID<=9, K<=1.1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12815, #13748 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12854 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #12820 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13642 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #12822, #13643, #13976, #13978 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13563 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #12829, #13574 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13575 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #12830 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13969 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #12838 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13361 `Ca <- (Al<=0.1, ID<=4, Na<=1.2, Si<=0.5) [RHS<=2]` | #12851, #13647, #13960, #13977 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12858 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #12859, #13007, #13008, #13009, #13027, #13844 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13990 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #12862, #13010, #13011, #13592, #13599, #13912, #13913, #13991 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12872 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #12870, #12897, #12915, #12916, #12924, #12925, #13012, #13023, #13042, #13129, #13131, #13146, #13182, #13593, #13598, #13675, #13676, #13835, #13838 | condizione ridondante × 11; sbilanciata × 8 |
| RHS=Ca, soglia 2 | #12871 `Ca <- (Al<=0.2, K<=0.8, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #13021, #13130, #13836, #14075, #14084 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #12873, #13142, #13144, #13496, #13665 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #14033 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #12875, #12985, #13024, #13048, #13840, #13866 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13474 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #12876, #13497 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12889 `Ca <- (Al<=1.2, K<=1.1, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #12878, #12888, #13135, #13457, #13476 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12879 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13039 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13238 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12881, #12883, #13147, #13530 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13368 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #12882, #12937, #13480, #13482 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #12886, #13847 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12885 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #13481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #12890, #13324, #13334, #13758, #13760, #13761, #13762, #13772 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12944 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #12892, #13014, #13015, #13188 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12899 `Ca <- (Al<=1.2, K<=1, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=2]` | #13134, #13393, #13843 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #12901, #13030, #13851 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #13137, #13164, #13166, #13846, #13852 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12919 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #13044, #13167 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13045 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #13244, #13522 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12938 `Ca <- (Al<=0.9, K<=1, Mg<=1.2, Na<=0.3, Si<=0.6) [RHS<=2]` | #13120, #13865 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #12939, #13271, #13993 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13414 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12946, #14031, #14044 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13805 `Ca <- (Fe<=0, K<=0.5, Na<=1, Si<=0, Type<=0) [RHS<=2]` | #12951 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13226 `Ca <- (Al<=0.4, Na<=0, Si<=0.3, Type<=1) [RHS<=2]` | #12952 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13893 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #12953, #13115 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13081 `Ca <- (K<=0.5, Mg<=1.2, Na<=1, Si<=0.6, Type<=0) [RHS<=2]` | #12955, #12959, #13082, #13084, #13087, #13119, #13153, #13178, #13179, #13850 | condizione ridondante × 5; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13897 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #12956, #12983 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13237 `Ca <- (Al<=0.1, K<=0.2, Mg<=1, Si<=0.3) [RHS<=2]` | #12958, #12966, #13029, #13248 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13902 `Ca <- (Al<=0.1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=2]` | #12964 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13939 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13078, #13194, #13195, #13425, #13426, #13937, #13988, #14076, #14081, #14083, #14086 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #12980 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12976, #12981, #13150, #13821 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12979 `Ca <- (Al<=0.3, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12987 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #12986, #12988 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12999 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=2]` | #13000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13794 `Ca <- (K<=1.2, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080, #13372, #13798, #14027 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13026, #13595, #13674 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13384 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13631 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #13049, #13060, #13914, #13918, #13995, #14007 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13065 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #13071, #13255, #13256, #13406, #14051 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #13291 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #13067, #13253 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13293 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #13069, #13533 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13094 `Ca <- (K<=0, Mg<=1.2, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #13086, #13770, #14078 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13868 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #13100, #13341, #13343, #13882, #13963 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13348 `Ca <- (Ba<=1, ID<=12, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #13101, #13340, #13344, #13349 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13106 `Ca <- (ID<=12, K<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #13347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13494 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=2]` | #13132, #13841 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13899 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #13155, #13769 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14072 `Ca <- (Al<=0.8, K<=1.2, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #13183, #13184, #13185, #13186, #13663, #14067 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13199, #13755, #13773, #13774, #13791 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13203 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.3, Type<=2) [RHS<=2]` | #13464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13378 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #13205 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13632 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #13207, #13208, #13771, #13919 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13734 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #13209, #13218, #13628, #13729, #13775, #13789 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13210, #13776, #13788 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #14032 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=2]` | #13217, #13318, #13459, #13461, #13901, #14012 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13229 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #13267, #13580, #13584 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #13231 `Ca <- (Al<=0.5, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #13578, #13670, #13936 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13420 `Ca <- (Al<=0, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13234 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13246 `Ca <- (Al<=0.8, K<=0, Mg<=1.2, Si<=0.1) [RHS<=2]` | #13619 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13263 `Ca <- (Al<=0.1, ID<=10, K<=1.2, Na<=0.4, Si<=0.5, Type<=1) [RHS<=2]` | #13264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13766, #13915, #13999, #14000 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13316 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13274, #13329 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13275 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.2) [RHS<=2]` | #14001 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13285 `Ca <- (ID<=10, K<=1.2, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #14063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13871 `Ca <- (ID<=10, K<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #13286 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13438 `Ca <- (ID<=7, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13289, #13714, #13813 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13951 `Ca <- (Al<=0.8, ID<=5, Mg<=1.2, Si<=0.3) [RHS<=2]` | #13302 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13311 `Ca <- (Al<=0, K<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #13905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13312 `Ca <- (Al<=0.1, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #13967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13319 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #13926, #14008, #14010 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13323 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13759 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14060 `Ca <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=2]` | #13339, #13365 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13450 `Ca <- (ID<=12, K<=0.3, Si<=0) [RHS<=2]` | #13350, #13526, #13722, #13878, #14055 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13352 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #14052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13353 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #14053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13721 `Ca <- (Al<=0.1, ID<=4, Si<=0.2) [RHS<=2]` | #13354 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #13355, #13874, #13959 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13357 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #14059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13375 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #14034 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13418 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0) [RHS<=2]` | #13638 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440, #13541, #13614, #13873 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13435 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #13443, #13542 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #13439 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13445, #13551, #13751 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13465 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.4, Si<=1.2) [RHS<=2]` | #13451, #13466 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13453 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #13468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469, #13498, #14028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13483 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #13470, #13477, #13516 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13678 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #13486, #14087 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13532 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #14050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13537 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13554 `Ca <- (Al<=0.7, Ba<=0, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #13547, #13553, #13709 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13558 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13712, #13752 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13567 `Ca <- (Al<=0, K<=0.1, Na<=1.2, Si<=0.2) [RHS<=2]` | #13894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13590 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #13589, #13597 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13664 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=2]` | #13600, #13673 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #13601, #13680, #14073 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13725 `Ca <- (Al<=0.1, ID<=3, Si<=1.2) [RHS<=2]` | #13611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #13870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13636 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=2]` | #13634, #13777 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13679 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Si<=0.1, Type<=1) [RHS<=2]` | #14074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13689 `Ca <- (Al<=1.2, ID<=12, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #13745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13731 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=0) [RHS<=2]` | #13736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13757 `Ca <- (Al<=1.1, K<=0.2, Mg<=0.3, Na<=0.6, Type<=1) [RHS<=2]` | #13911 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13768 `Ca <- (Al<=1.2, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #13992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13797 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2, Si<=0) [RHS<=2]` | #14035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13940 `Ca <- (Al<=0.5, Mg<=1.2, Si<=0, Type<=1) [RHS<=2]` | #14066, #14089 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14523 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14099, #14112, #14125, #14375, #15766 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14654 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=1.2, Si<=0.6) [RHS<=1]` | #14100, #14191, #14202, #14203, #14281, #14378, #14394, #14554, #14555, #14647, #14672, #15229, #15548, #15551, #15574, #15602, #15604, #15614, #15615, #15616, #15687, #15738, #15739 | condizione ridondante × 13; sbilanciata × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15129 `Ca <- (K<=1.2, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #14101, #14164, #14381, #14382, #14383, #14455, #14658, #14678, #14707, #14869, #14870, #15007, #15008, #15009, #15130, #15502, #15659, #15711, #15744, #15745, #15746, #15760, #15764, #15789, #15842, #15856, #15857, #15887 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 1 | #15774 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #14102, #14710, #15581 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15288 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #14103, #14104, #14366, #14367, #14708, #15761 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15771 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #14105, #14267, #14365, #14399, #15274, #15298 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15776 `Ca <- (Al<=0, ID<=12, K<=0.1, Si<=0.2) [RHS<=1]` | #14107, #15275, #15784 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14108 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #14278, #14308, #14508, #15749 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15542 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #14109, #14309, #14628, #14635 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14110 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #14310, #15677 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14535 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #14111, #15435, #15564, #15565 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15781 `Ca <- (Al<=0.2, ID<=2, K<=1.2, Si<=0.2) [RHS<=1]` | #14114, #14269, #14397, #15239, #15297, #15520 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14116 `Ca <- (Al<=0.4, ID<=12, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #14115, #14501 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14117 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #14312 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14118 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14136, #14139, #14313, #14521, #14579, #14592, #15273, #15678 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14119 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14205, #14314, #14503, #14644 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14137 `Ca <- (Al<=0.6, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14120, #14129, #14188, #14665, #15191, #15250 | sbilanciata × 6 |
| RHS=Ca, soglia 1 | #14121 `Ca <- (Al<=0.1, ID<=11, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #14145, #14260 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14524 `Ca <- (Al<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=1]` | #14123, #14126, #14215, #14557, #14569, #14667, #14668, #15425, #15544, #15546 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #14124 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14290, #14315, #14625 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14323 `Ca <- (ID<=8, K<=1.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14130, #14141, #14198, #14643, #15193, #15232, #15559 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14132 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=0.2, Si<=0.4) [RHS<=1]` | #14302, #14497, #14578, #14587, #14595, #14623, #14636, #14679, #14687, #14803, #14807, #14812, #14814, #14831, #15608 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #14531 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #14133, #15187, #15254, #15343, #15434 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14530 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #14134, #14192, #15600 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14135 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #14316, #14317, #15240 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14138 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14318, #14596, #15241, #15248, #15249 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14147 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #14140, #14149, #14150, #15269, #15271 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #14142 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #15246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15190 `Ca <- (ID<=12, K<=1.2, Mg<=1, Na<=0.2, Si<=0.1) [RHS<=1]` | #14143, #15174 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14146 `Ca <- (Al<=0.2, ID<=5, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14319 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14151 `Ca <- (Al<=0.2, ID<=8, Mg<=1.2, Na<=0.3, Si<=0.5) [RHS<=1]` | #14645 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #14898, #14921, #15377, #15393, #15706, #15816 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #14154 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=0) [RHS<=1]` | #14493, #14734, #15136, #15283, #15287, #15513, #15580, #15588, #15818 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15371, #15392, #15415, #15620, #15814, #15836 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14156 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #15135 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14157 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #14992, #15170, #15422 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14163 `Ca <- (Ba<=0, ID<=1, Mg<=0, Si<=1.1) [RHS<=1]` | #14193, #14518, #15221, #15235, #15351 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14701 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14165, #14609, #14613, #14702 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14166 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=1]` | #15611, #15612 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14681 `Ca <- (Al<=0.3, ID<=12, K<=1.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14168, #14646, #14674 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14675 `Ca <- (Al<=0.1, ID<=7, K<=1.2, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14169, #14177, #14659 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14660 `Ca <- (Al<=0.1, ID<=10, K<=1.2, Mg<=0.6, Si<=1.2) [RHS<=1]` | #14170, #14171, #14174, #14175, #14657, #14661, #14662, #14713, #14714, #14715, #14721, #15507, #15508, #15605, #15607, #15610 | condizione ridondante × 9; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14663 `Ca <- (Al<=0.4, ID<=11, K<=1.2, Mg<=1, Si<=0.1) [RHS<=1]` | #14172, #14173, #14217, #14245, #14568, #14664, #14666, #14696 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14677 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14179, #14243, #14247, #14541, #14542, #14545, #14614 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15317 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #14181, #14221, #14246, #14251, #14520, #14963, #15407, #15679, #15715, #15717, #15727, #15731 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #15335 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #14182, #14222, #14540, #14698, #14699, #14725, #14726, #15176, #15220, #15256, #15336, #15431, #15432, #15433, #15577, #15757, #15915 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15505 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14183, #14190, #14271, #14408, #14409, #14411, #15253, #15270, #15428, #15518, #15663, #15754, #15755, #15772, #15782, #15787 | condizione ridondante × 11; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14184 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14241, #14244, #14611, #14684, #15212, #15265 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15775 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #14185, #14685, #14693 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14186 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14240, #14242, #14249, #14608, #14612, #14689 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14187 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #14700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14189 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=1]` | #14259, #15606 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15547 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14194, #14218, #14224, #14286, #14287, #14292, #14300, #14498, #14559, #14585, #14586, #14624, #14627, #14639, #14641, #15674, #15693 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195, #14499, #15347, #15560 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15340 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #14196, #14197, #15182, #15341, #15342 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14199 `Ca <- (ID<=3, K<=0.5, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #14297, #14517 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14534 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14200, #15345, #15601 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14525 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14201, #15437, #15500, #15599 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14993 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14204, #15030, #15168, #15171, #15322, #15423 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #14208, #14210, #14211, #14213, #14214, #14216, #15329, #15454, #15617, #15722, #15732 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #14253 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14212, #14252, #14255, #14563, #14630, #14631, #14633 | sbilanciata × 7 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #14223, #14238, #14257, #14606, #14637, #15188, #15189, #15257, #15558, #15561 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #14230 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14225, #14231, #14239, #14552, #14607 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15333 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14226, #14250, #14289, #14514, #14583, #14593, #14598, #14622, #15177, #15192, #15197, #15204 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #15261 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #14227, #14232, #14234, #14235, #14589, #14597, #14602, #15195, #15205, #15258, #15263 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15259 `Ca <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.1, Si<=0.7) [RHS<=1]` | #14228, #15233 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15436 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14229, #15199, #15501 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15262 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14233, #15223 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14640 `Ca <- (Al<=0.5, ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14248, #14301, #14616 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14254 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #14632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14256 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.2, Si<=1.1) [RHS<=1]` | #14634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15206 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #14258, #14599, #14600, #15211, #15225 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14475 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #14262 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14477 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #14263, #14478, #14482, #14769 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15790 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.3, Na<=0.1) [RHS<=1]` | #14264, #14266, #14933, #14955, #14964, #14971, #15803, #15807 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14272 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #14527, #15338, #15666 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14275 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14403, #15314, #15350 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14295 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.2, Si<=1, Type<=0) [RHS<=1]` | #14277, #14299, #14507, #14511, #14516, #15163, #15330, #15748 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15217 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14279, #14280, #14294, #14509, #14515, #15325, #15750 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14285 `Ca <- (ID<=12, K<=0.4, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #14282, #14283, #14284, #14510, #14519, #14620, #15719, #15720 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14570 `Ca <- (Al<=0.5, ID<=8, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #14291, #14619, #14626, #15327, #15328, #15725, #15736, #15737 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14293 `Ca <- (ID<=12, K<=0.3, Mg<=1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #14305, #14574, #14617, #15718, #15723, #15724, #15729, #15730, #15733, #15734, #15740 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14704 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0, Si<=0.4) [RHS<=1]` | #14296, #14572, #15716 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15181 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14298, #14576, #14591, #14618, #14638, #15183, #15219, #15326 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14324 `Ca <- (ID<=7, K<=1.2, Mg<=0, Si<=0.2) [RHS<=1]` | #15228, #15234 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14328 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #14692 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14329 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=1.1) [RHS<=1]` | #14703, #15349 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14330 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #14532, #14697, #15554, #15556, #15563 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14332 `Ca <- (Al<=0, Ba<=1, K<=1.2, Mg<=0.2, Si<=0.7) [RHS<=1]` | #14852, #14857, #15043, #15047, #15051, #15132, #15578, #15628 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15367 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #14334, #14356, #14358, #14895, #14919, #14980, #14985, #15372, #15379, #15382, #15475, #15635 | condizione ridondante × 6; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14335 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #14338, #14802, #15406 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15160 `Ca <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1]` | #14336, #14355, #14746, #14748, #14767, #15466, #15467, #15876 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14339 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #14735, #14743, #14892, #14893, #15465 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14340 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #14349, #15462, #15794 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15161 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0) [RHS<=1]` | #14341, #14359, #14765, #14773, #14797, #14827, #14833, #14846, #14863, #14872, #15533, #15592, #15831 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14343 `Ca <- (Al<=0, Ba<=1, K<=1, Mg<=0.4, Si<=0.7) [RHS<=1]` | #15419, #15471 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #14344, #14346, #14363, #15472, #15473 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15821 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14345, #14361, #14766, #14774, #14775, #14776, #14777, #14786, #14791, #14839, #14979, #15033, #15060, #15061, #15062, #15148, #15354, #15487, #15488, #15527, #15866 | condizione ridondante × 19; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15360 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #14347 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14899, #14900 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15362 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0) [RHS<=1]` | #14350, #15375, #15589 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14351 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14352 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14443, #14794 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14758 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #14353, #14763, #14906, #15038 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14760 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #14354, #14442, #14907, #15040 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15358 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14360, #14772, #15117, #15389, #15541 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15293 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #14368, #14642, #14656, #15216, #15762 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15332 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14369, #14406, #14549, #14671, #14686, #14695, #14709, #15180, #15545, #15550, #15552, #15613, #15767, #15773 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14370 `Ca <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=1.2) [RHS<=1]` | #14371, #14711, #15231, #15549 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14379 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #14374, #14380, #14558, #15175, #15230 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15785 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #14377, #14392, #14407, #15214 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14384 `Ca <- (Al<=0.3, ID<=6, K<=0, Na<=0.4, Si<=1.2) [RHS<=1]` | #15172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14386 `Ca <- (Al<=0.2, ID<=11, K<=0, Na<=0.4, Si<=0.7) [RHS<=1]` | #14553, #14556, #14655, #14712, #15603, #15713 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14388 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #15277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14389 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #14505 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14393 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=1]` | #15279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15758 `Ca <- (Al<=0.1, ID<=3, K<=1.2, Si<=0.9) [RHS<=1]` | #14398, #15301, #15515 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15295 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #14405 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15521 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #14410, #15788 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14476 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.2, Type<=1) [RHS<=1]` | #14412 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15366 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14414, #14939, #15384, #15416, #15618 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15701 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.4, Type<=1) [RHS<=1]` | #14415, #15699 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14972 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416, #14915, #14924, #14958 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14925 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14417, #14441, #14970, #15480 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14835 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #14418, #14912, #14931, #14942 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14795 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #14419, #14932, #15479 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14420 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.2, Type<=1) [RHS<=1]` | #14421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14423 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.7, Si<=0.9, Type<=1) [RHS<=1]` | #14422, #14435 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14949 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #14424, #14425, #14945, #14968 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15702 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.4, Na<=1.2, Type<=1) [RHS<=1]` | #14426, #14436, #14440, #15700 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14962 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.5) [RHS<=1]` | #14427, #14429, #14956, #14960 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14941 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14428 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15809 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #14437, #15622 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15380 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2, Si<=1.1) [RHS<=1]` | #14438, #14439, #14910, #15378, #15481, #15705 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15162 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14444, #14753, #14847, #14848, #14991, #15114, #15123, #15125, #15861 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #14782 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14445, #14446, #14982, #15066, #15390 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15373 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14447, #14967, #14988, #14990, #15376, #15385, #15469, #15478, #15486, #15645 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14448 `Ca <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #14877, #15014, #15017, #15089, #15097 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14449 `Ca <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15650, #15652 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14450 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14856, #14878 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15011 `Ca <- (K<=1.2, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14451, #15057, #15059, #15086, #15087, #15538, #15633, #15648, #15649, #15875, #15886 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14454 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14876, #15024 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15441 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #14459, #15320 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15285 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #14462, #14727, #14742, #14820, #14821, #14822, #14943, #15083, #15084, #15383 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #14463 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #14464, #15412, #15808 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14465 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #14824, #14957, #14978 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14522 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #14467, #14744, #14916, #15021, #15085, #15092, #15096, #15098, #15164, #15284, #15286, #15572, #15704, #15801, #15812 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #14468 `Ca <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #15410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14479 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #14480, #14488 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14483, #14737, #14745, #14828, #15862 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15837 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #14486, #14778 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14487 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.5, Type<=3) [RHS<=1]` | #14733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15138 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #14494, #15290, #15446, #15695 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15141 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #14495 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15780 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.2) [RHS<=1]` | #14500, #14680 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15242 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #14502 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15194 `Ca <- (ID<=10, K<=0.3, Mg<=1.2, Na<=0.1, Si<=0.6) [RHS<=1]` | #14506, #14590, #15196 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14513 `Ca <- (Ba<=0, ID<=12, Mg<=0.2, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15714, #15741 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15334 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.2) [RHS<=1]` | #14533, #14537, #14539, #14669, #14706, #14722, #14723, #14724, #15222, #15309, #15348, #15438, #15562, #15576, #15669, #15853, #15910, #15911, #15912, #15913 | condizione ridondante × 15; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14716, #14717, #14718, #14719, #14720, #15509, #15512, #15609, #15752, #15907, #15908, #15914 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14544 `Ca <- (ID<=10, K<=1.2, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15503 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #14551, #15504, #15661, #15763, #15768 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14580 `Ca <- (Al<=0.3, ID<=12, K<=0.3, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14560, #14581, #14582 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15543 `Ca <- (Al<=0.2, ID<=11, K<=1.2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14561 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14673 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14562, #14682 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15555 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14564, #14565, #14566, #14567, #14648 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14571 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Mg<=1, Na<=0.5, Si<=0.9) [RHS<=1]` | #15721 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14575 `Ca <- (Al<=0.6, ID<=10, K<=0.1, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #14573, #15726, #15728 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15207 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=1]` | #14601, #15685 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14610 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #14615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15178 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14621, #15218, #15689, #15692 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15680 `Ca <- (Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #14629, #15676, #15684 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14651 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #14683, #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15753 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #14690, #14691, #15510, #15511 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15778 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #14694 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14728 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14793, #15409 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15421 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14729, #14843 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #14788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15152 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #14736, #14750 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14738 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14887, #14889, #14894 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14739 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #14890 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14740 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14974 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14781 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14741, #14867, #14884, #14976, #15031, #15065 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15150 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #14747, #15364, #15843, #15863 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14752, #14764, #14770, #14771, #14790, #14798, #14832, #14834, #15075, #15118, #15119, #15896 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #14780 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #14754, #14783, #14913, #14920, #15064, #15067, #15468, #15470, #15636 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14756 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #14755, #14928, #15039 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14757 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #14844, #14904 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15900 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #14761, #14815, #14908, #14927, #15905 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14762 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #14911 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14768 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #14905, #14929, #14973 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14779 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #14817, #15063, #15386, #15632 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15832 `Ca <- (Al<=0.2, Mg<=1.1, Na<=0.3, Si<=0) [RHS<=1]` | #14785, #14837, #14841, #14862, #14871, #15833, #15834 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15403, #15643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14842 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #14792, #15399 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14796, #14946, #15404 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14800 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14902, #14903 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14801 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14806, #15405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15401, #15642 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14805 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14809 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #14813, #15408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14811, #14987 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14816, #15640 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14823 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14826 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #15656, #15657 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15157 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #14840, #15116 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14845 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #15418, #15655 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15397 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #14851, #14866, #14937, #15639 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15131 `Ca <- (K<=0.4, Mg<=1, Si<=0, Type<=0) [RHS<=1]` | #14861, #15010, #15289, #15710, #15874, #15888, #15898 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14865 `Ca <- (Al<=0.2, Mg<=1.2, Na<=1.2, Si<=0, Type<=2) [RHS<=1]` | #15901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14868, #14874, #14885 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15827 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #14873, #15124, #15528 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14888 `Ca <- (Al<=0.3, Ba<=1, K<=0, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #15463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14891 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.6) [RHS<=1]` | #14901, #15464, #15491 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14896 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=1]` | #14975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15795 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14897, #14918, #14935, #15474, #15476, #15477, #15482 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14909 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14961 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15388 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.7, Si<=0.1) [RHS<=1]` | #14914, #15381, #15387, #15402, #15644 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14936 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.2, Si<=0.8) [RHS<=1]` | #14923, #14934, #14944, #14951 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15396 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #14938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14947 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=1]` | #15484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14950 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #14954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14952 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #14953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14959 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=1]` | #14965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15793 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14966 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15526 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #14981, #15483 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14984 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #15489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14986 `Ca <- (Al<=0.2, Ba<=1, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #15490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15361 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #14989, #15532, #15811 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14994 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15166, #15167, #15321, #15848 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14995 `Ca <- (K<=0, Mg<=1.1, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #14998, #15006, #15027, #15122, #15881, #15882 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14997 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #14996, #15002, #15005, #15026, #15080, #15100, #15101, #15102, #15105, #15106, #15110, #15120, #15121 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14999 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15069, #15094, #15621 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15000, #15001, #15583 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15023 `Ca <- (K<=0.2, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15003, #15013, #15109 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15012, #15088, #15112, #15897, #15899 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15025, #15099, #15103 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15022 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #15077, #15095, #15104, #15111 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15664 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #15028, #15506, #15665, #15779 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15076 `Ca <- (Al<=0.3, K<=0.3, Mg<=1, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #15034, #15081, #15641 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15035 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15584 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #15036, #15052, #15068, #15078, #15091, #15113, #15647 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15858 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15037, #15523 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15889 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #15041, #15044, #15045, #15046, #15048, #15049, #15073, #15529, #15535, #15536, #15537, #15540, #15623, #15626, #15627, #15629, #15869, #15870, #15879, #15880, #15883, #15884, #15890 | sbilanciata × 12; condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #15133 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15042, #15134, #15534, #15585, #15586, #15587, #15624, #15877 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15885 `Ca <- (Al<=0.1, K<=0.1, Mg<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #15050 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15053 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #15630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15054 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.1, Na<=0.4, Si<=0.9, Type<=0) [RHS<=1]` | #15055, #15056, #15631 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15646 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15058, #15082, #15634 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15072, #15637 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15071 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15093 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15414 `Ca <- (Al<=0.4, Ba<=0, Mg<=1, Na<=0.4, Si<=0.1) [RHS<=1]` | #15115, #15654 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15571, #15904 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15128 `Ca <- (K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15873, #15903 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15139 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #15145, #15838 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15149 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #15682 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15159 `Ca <- (Al<=0.2, K<=0, Mg<=1.2, Si<=0.1) [RHS<=1]` | #15444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15226 `Ca <- (ID<=10, K<=0.4, Mg<=0.4, Na<=0.2, Si<=0.4) [RHS<=1]` | #15173, #15185, #15186 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15203 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #15179, #15201, #15686, #15688, #15691 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15200 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #15210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15202 `Ca <- (ID<=8, K<=0.3, Mg<=1, Na<=1.1, Si<=0.1) [RHS<=1]` | #15215, #15245 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15213 `Ca <- (ID<=7, K<=1.2, Mg<=0.2, Na<=1.1, Si<=0.2) [RHS<=1]` | #15267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15224 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #15266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15227 `Ca <- (ID<=9, K<=0, Mg<=1.2, Na<=0.2, Si<=1.2) [RHS<=1]` | #15575, #15675 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15236 `Ca <- (Ba<=1, ID<=3, Mg<=0, Na<=0.4, Si<=1) [RHS<=1]` | #15690 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #15244, #15742, #15747, #15751 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15346 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15264 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15304 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #15670, #15672, #15850 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15310 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #15312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15365 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15417 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0, Si<=0.9) [RHS<=1]` | #15802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15426 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15443 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #15447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15694 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #15530, #15531, #15625, #15871, #15878 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15539 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15570 `Ca <- (K<=0, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=1]` | #15579, #15902 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15798 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #15703, #15799 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15709 `Ca <- (Al<=0.4, Mg<=1, Si<=0, Type<=1) [RHS<=1]` | #15893 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15756 `Ca <- (Ba<=0, ID<=5, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15909 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15769 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #15786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15804 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #15817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #15824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15828 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #15844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16012 `Ca <- (Ba<=1, ID<=2, Mg<=0, Na<=0.1) [RHS<=0]` | #15920 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16106 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #15921, #15956, #15969, #16015, #16124, #16125, #16126, #16402 | condizione ridondante × 8 |
| RHS=Ca, soglia 0 | #15923 `Ca <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #16307, #16329, #16341, #16358, #16385, #16390, #16394 | condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #15926 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #15978, #15986, #16233 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #15930 `Ca <- (Al<=0.8, ID<=10, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0]` | #16139, #16172, #16407, #16413, #16454 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #15952 `Ca <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #16030, #16189, #16387 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #15979 `Ca <- (Al<=0.1, Ba<=0, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=0]` | #15957, #16148, #16228, #16330 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #15967 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #16441, #16468 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #15976 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0, Si<=0.7) [RHS<=0]` | #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16480 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #15985, #16090, #16458 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #15997 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #16035, #16036, #16039, #16041, #16042, #16048, #16049, #16052, #16058, #16081, #16082, #16083, #16084, #16085, #16094, #16100, #16103, #16116, #16117, #16119, #16120, #16164, #16216, #16217, #16226, #16229, #16280, #16289, #16336, #16362, #16443, #16448, #16492 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #16191 `Ca <- (Al<=0.4, ID<=11, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16002, #16188, #16360 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16029 `Ca <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0]` | #16192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16050 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16062, #16121 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16092 `Ca <- (Al<=0.4, ID<=1, K<=0.5, Na<=0.2, Si<=0.2) [RHS<=0]` | #16093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16477 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #16098 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16133 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #16426 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16140 `Ca <- (Al<=0.4, ID<=12, K<=0.4, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0]` | #16187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16235 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16143, #16145, #16173, #16175, #16177, #16185, #16320, #16382 | condizione ridondante × 8 |
| RHS=Ca, soglia 0 | #16223 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16149, #16150, #16155, #16237, #16279, #16338, #16494 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16232 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #16153, #16154, #16160, #16331, #16332, #16349 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #16417 `Ca <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0) [RHS<=0]` | #16158, #16159, #16316, #16322, #16342 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #16238 `Ca <- (Al<=0.2, ID<=2, K<=0.5, Mg<=0, Si<=0.4) [RHS<=0]` | #16161 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16163 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #16162, #16352 | sbilanciata × 2 |
| RHS=Ca, soglia 0 | #16207 `Ca <- (Al<=0.3, ID<=12, K<=0.4, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #16168, #16300, #16314 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16225 `Ca <- (Al<=0.2, ID<=4, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16170, #16171 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16209 `Ca <- (Al<=0.2, ID<=9, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16190, #16395 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16450 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #16246 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16249 `Ca <- (Al<=0.3, Ba<=0, ID<=4, K<=0, Na<=0.2, Si<=0.5) [RHS<=0]` | #16250, #16251, #16333, #16334, #16343, #16344, #16365, #16366, #16376, #16378, #16384 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16345 `Ca <- (Ba<=0, ID<=10, K<=0, Mg<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #16357, #16377, #16380 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16406 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #16350, #16429 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16414 `Ca <- (ID<=3, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #16359, #16364 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16383 `Ca <- (Al<=0.3, Ba<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #16388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16483 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #16486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16504 `Ba <- (Type<=12) [RHS<=3]` | #16496, #16498, #16499, #16500, #16501, #16502 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #16505 `Ba <- (Al<=1.2, ID<=12, Na<=0.6) [RHS<=2]` | #16759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532, #16546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16737 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #16507, #16779 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16528 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #16508, #16801 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16845 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #16509, #16547 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16568, #16604, #16773 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16734 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #16511, #16669, #16834 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16798 `Ba <- (Al<=0.1, K<=0.7, Na<=1.2) [RHS<=2]` | #16515, #16520, #16521, #16523, #16636, #16662, #16764, #16769, #16792 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16598 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #16519, #16659, #16790, #16851 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16735 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #16522, #16571, #16573, #16717, #16738, #16747 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16718 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #16524, #16748 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16803 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #16525, #16612, #16643 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16526 `Ba <- (Al<=1.2, Na<=0.4, Type<=0) [RHS<=2]` | #16766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16826 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #16529, #16599, #16679, #16793, #16829 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16530, #16602, #16603, #16682, #16789, #16804, #16816 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16533 `Ba <- (Al<=0, Si<=1.2, Type<=1) [RHS<=2]` | #16638 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16535, #16538, #16541, #16575, #16627, #16642, #16646, #16647, #16749, #16754, #16782, #16807, #16808, #16811 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16814 `Ba <- (Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16536, #16637, #16755, #16781, #16786 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16537, #16542, #16630, #16639, #16665, #16713 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609, #16694 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16544 `Ba <- (Ca<=1, K<=0.7, Na<=1, Si<=0.5) [RHS<=2]` | #16543, #16548, #16628, #16751 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16777 `Ba <- (Al<=0.5, Ca<=2, Si<=1.2, Type<=3) [RHS<=2]` | #16549, #16557, #16560, #16561, #16582, #16583, #16620, #16721, #16724 | condizione ridondante × 9 |
| RHS=Ba, soglia 2 | #16608 `Ba <- (Al<=1, K<=0.5, Mg<=1.2, Si<=0.9) [RHS<=2]` | #16550, #16576, #16710, #16788, #16852 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16554, #16563, #16607, #16623, #16750, #16785 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16813 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #16553, #16565, #16566, #16625, #16664, #16707, #16709 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #16696 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #16555, #16589, #16621, #16693, #16695, #16722 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16558, #16559, #16562, #16723, #16725, #16726 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16842 `Ba <- (Ca<=1, K<=0.7, Si<=0.1) [RHS<=2]` | #16564, #16708 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16587, #16611, #16626, #16634, #16701 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16818 `Ba <- (K<=0.8, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16569, #16579, #16605, #16631, #16672, #16700, #16714 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16817 `Ba <- (K<=1.2, Mg<=1.2, Si<=0.1) [RHS<=2]` | #16570, #16624, #16698, #16699, #16702, #16772, #16776 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #16580 `Ba <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=2]` | #16572, #16675, #16716 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16849 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #16574, #16591, #16739, #16765, #16795, #16796, #16802 | condizione ridondante × 7 |
| RHS=Ba, soglia 2 | #16729 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #16577, #16730 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16578, #16660, #16661 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16778 `Ba <- (Al<=0.2, Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16581, #16763, #16825, #16831 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16610, #16629, #16686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16690 `Ba <- (Al<=0.2, K<=0.7, Na<=1.2, Si<=0.2) [RHS<=2]` | #16586, #16687 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16588 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16704 `Ba <- (K<=0, Mg<=1.2) [RHS<=2]` | #16592, #16771 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16593, #16644, #16645, #16678, #16684, #16719, #16720, #16746, #16756, #16767, #16791, #16809, #16810, #16830 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16820 `Ba <- (K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16594, #16601, #16606, #16731, #16819 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16595 `Ba <- (Ca<=2, ID<=12, Si<=0.7) [RHS<=2]` | #16597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16728 `Ba <- (K<=1.2, Si<=0.2, Type<=1) [RHS<=2]` | #16600 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16613 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16616 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #16614, #16618, #16715, #16840, #16841 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16617 `Ba <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #16839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16670 `Ba <- (Na<=1.2, Si<=0, Type<=4) [RHS<=2]` | #16619, #16815 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16762 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=1.2) [RHS<=2]` | #16632, #16654, #16658, #16685, #16689 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16656 `Ba <- (Al<=1, K<=0.5, Si<=0.9, Type<=4) [RHS<=2]` | #16633 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16635, #16705, #16706, #16712, #16752, #16753, #16784, #16787 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #16640 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.2, Si<=0.3) [RHS<=2]` | #16824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16657 `Ba <- (Al<=0, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #16774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16681 `Ba <- (ID<=12, K<=0.4, Si<=1.2) [RHS<=2]` | #16663, #16741, #16837 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16676 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #16677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16680 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16683, #16691, #16692, #16761 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16703 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #16760, #16797 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16848 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #16733 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16783 `Ba <- (Ca<=3, ID<=12, K<=0.1) [RHS<=2]` | #16758, #16821 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16780 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16853 `Ba <- (Al<=0.8, ID<=8, Na<=0) [RHS<=1]` | #16854, #17335, #17424, #17574 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16856 `Ba <- (Al<=0.1, ID<=3, Na<=1.2) [RHS<=1]` | #16989, #17227, #17336 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17427 `Ba <- (ID<=1, K<=1.2, Na<=0.6) [RHS<=1]` | #16857, #17409, #17486 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16858 `Ba <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1]` | #17576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16860, #16939, #17045, #17464 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16909 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #16862, #16914, #16971, #17112, #17113, #17209, #17399, #17490 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16951 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #16863, #16864, #16952, #16960, #17305, #17543, #17544, #17546 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16968 `Ba <- (Al<=0.7, ID<=12, Mg<=0.9, Na<=0.1) [RHS<=1]` | #16865, #16879, #16963, #17298, #17395 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17248 `Ba <- (Al<=0.2, ID<=12, Na<=0.5, Si<=0.5) [RHS<=1]` | #16866, #16981, #17061 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17352 `Ba <- (ID<=12, K<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16867, #16868, #16869 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #16875, #17092, #17109, #17111, #17141, #17144, #17565 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16872 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #17156, #17332, #17423, #17569 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16876 `Ba <- (Al<=0, Na<=0, Si<=1) [RHS<=1]` | #17288 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16877 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #17322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17072 `Ba <- (Ca<=2, ID<=11, Na<=0.2, Si<=1.2) [RHS<=1]` | #16880, #16956, #16967, #17059, #17230, #17285, #17455 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16881 `Ba <- (Ca<=1, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #16882, #17284, #17396 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16883, #16899, #16911, #16913, #16940, #16974, #17082, #17085, #17090, #17218, #17265, #17328, #17330, #17331, #17385, #17412, #17416, #17417, #17580, #17583, #17591 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17013 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #16884, #16887, #17278, #17446, #17447, #17448, #17452, #17497, #17516 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17325 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #16885, #16927, #17027, #17028, #17030, #17031, #17042, #17117, #17123, #17124, #17125, #17126, #17134, #17165, #17175, #17177, #17199, #17301, #17324, #17361, #17374, #17376, #17421, #17444, #17450, #17458 | condizione ridondante × 24; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17345 `Ba <- (Ca<=0, Mg<=1.2, Na<=0.6) [RHS<=1]` | #16886, #16907, #16972, #17029, #17032, #17034, #17037, #17043, #17120, #17127, #17128, #17133, #17137, #17139, #17167, #17173, #17176, #17268, #17300, #17364, #17366, #17369, #17372, #17378, #17445, #17465, #17466 | condizione ridondante × 27 |
| RHS=Ba, soglia 1 | #17531 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #16888, #17273 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17323 `Ba <- (Al<=0.1, Ca<=0, Na<=1.2) [RHS<=1]` | #16891, #16892, #17078, #17202, #17355, #17356, #17415, #17436, #17498, #17518 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16893 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #16946, #17456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16895, #16896, #16938, #17495 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17329 `Ba <- (K<=1.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16897, #17083, #17108, #17347, #17419, #17493 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17014 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #16898, #16948, #17453, #17500, #17502 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16900 `Ba <- (ID<=10, K<=1.2, Mg<=0.3, Si<=0.2) [RHS<=1]` | #16987, #17389 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16901 `Ba <- (ID<=10, K<=0.4, Mg<=0.3, Si<=0.4) [RHS<=1]` | #17193, #17525 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16902 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16978, #16979, #16980, #17191, #17192 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17557 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #16903, #16920, #17271, #17471, #17552 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #16905 `Ba <- (Ca<=1, Mg<=1.2, Na<=0.8, Si<=0.4) [RHS<=1]` | #17110, #17205 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #16944, #16973, #17004, #17184, #17317, #17462 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #16908 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #16910, #17010 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17506 `Ba <- (Al<=0.3, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #16912, #17046, #17212, #17499, #17507 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17213 `Ba <- (Al<=1.2, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #16915, #17146, #17589 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17020, #17044, #17314, #17320 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #16922 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #16921, #17003, #17008, #17197, #17269, #17311, #17481, #17553, #17554 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16923 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #17435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16924 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16941, #16943, #17007, #17104, #17270, #17315, #17469 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16925 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #17000, #17001, #17002, #17009, #17312 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16926, #17143, #17216, #17217, #17310, #17434, #17572 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17283 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #16929, #17053, #17058, #17065, #17188, #17232, #17235, #17247, #17274, #17340, #17384, #17392, #17394 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #16930, #17255, #17538 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16932 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Na<=1.2, Si<=1.2) [RHS<=1]` | #16931, #16933 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #16934, #17060, #17073, #17250, #17252, #17281, #17341, #17484 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #17242 `Ba <- (Al<=0.4, ID<=12, Na<=0.5, Si<=0.4) [RHS<=1]` | #16935 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16936, #16988, #17532 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17080 `Ba <- (K<=0.8, Mg<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16937, #17087, #17100, #17101, #17102, #17581, #17586, #17587, #17588 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16942, #16945, #17307, #17308 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17575 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #16950, #17231 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17425 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #16953, #16990, #17068, #17224, #17228, #17233, #17578 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16954 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #16955, #16966, #17229, #17251, #17303, #17545, #17550 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16957 `Ba <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17186, #17390, #17393 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17337 `Ba <- (Al<=0.2, ID<=12, K<=0.7, Na<=0.3) [RHS<=1]` | #16958, #17243 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16959 `Ba <- (Al<=0.4, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #17245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17339 `Ba <- (Al<=0.1, ID<=11, K<=0.7, Na<=0.5) [RHS<=1]` | #16961, #16962, #17246 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16969 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #17348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17279 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.2) [RHS<=1]` | #16970, #17519 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17079 `Ba <- (K<=0.6, Mg<=1.2, Na<=0.8, Si<=1.2, Type<=0) [RHS<=1]` | #16975, #17084, #17098, #17114, #17582, #17584 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17286 `Ba <- (Ca<=1, ID<=11, K<=0.5, Na<=0.6) [RHS<=1]` | #16976, #17189, #17391, #17526, #17547, #17548 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977, #17190 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17070 `Ba <- (Ca<=1, ID<=11, Na<=0.8, Si<=1.2) [RHS<=1]` | #16982, #17054, #17150, #17152, #17306, #17351 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17514 `Ba <- (Ca<=1, ID<=12, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16984, #16985, #16986, #17388 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17067 `Ba <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.4) [RHS<=1]` | #16991, #17254 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17095 `Ba <- (Ca<=0, ID<=12, Si<=0.5) [RHS<=1]` | #16992, #17056, #17057, #17074, #17075, #17076, #17096, #17259, #17260, #17261, #17477, #17529, #17579 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16993, #17535, #17539, #17540, #17541, #17542 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16994, #17275, #17536, #17537 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16995 `Ba <- (Ca<=1, ID<=11, K<=0.4, Si<=0.5) [RHS<=1]` | #17262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16996, #17479 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17239 `Ba <- (Al<=0.7, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #16997, #17071, #17249 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17405 `Ba <- (Al<=0.3, ID<=10, Si<=0.9) [RHS<=1]` | #16998, #17256 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16999 `Ba <- (Al<=0.1, ID<=12, Si<=1.2, Type<=0) [RHS<=1]` | #17533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17343 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #17005, #17222, #17287, #17418 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #17006, #17011, #17398 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17567 `Ba <- (Al<=0.2, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17555 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17210, #17501 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #17017, #17019, #17316 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17018 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #17183 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17318 `Ba <- (Al<=0.4, K<=0.3, Na<=1.2, Si<=0.1) [RHS<=1]` | #17021, #17145 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17468 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #17022, #17135, #17136, #17140, #17185, #17381 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17023 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1]` | #17441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17025 `Ba <- (Al<=1.2, Ca<=0, Na<=0.8, Si<=0.4) [RHS<=1]` | #17116, #17370 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17562 `Ba <- (Ca<=0, Na<=0.8, Si<=0.3) [RHS<=1]` | #17033, #17171, #17470 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17035 `Ba <- (Al<=0.6, Ca<=0, Na<=1, Si<=0.2) [RHS<=1]` | #17174 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17459 `Ba <- (Ca<=0, Na<=0.3, Type<=5) [RHS<=1]` | #17038, #17041, #17302, #17420, #17449, #17560 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17457 `Ba <- (Ca<=0, Na<=0.6, Type<=3) [RHS<=1]` | #17039, #17118, #17121, #17122, #17129, #17130, #17131, #17132, #17138, #17159, #17160, #17161, #17162, #17163, #17164, #17166, #17168, #17178, #17180, #17181, #17194, #17196, #17198, #17266, #17267, #17358, #17359, #17360, #17362, #17363, #17365, #17367, #17368, #17371, #17375, #17379, #17467, #17472 | condizione ridondante × 38 |
| RHS=Ba, soglia 1 | #17327 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #17040, #17451 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17504 `Ba <- (Al<=0.4, Mg<=1.2, Si<=0.5, Type<=0) [RHS<=1]` | #17047, #17051 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17049, #17050, #17505 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17234 `Ba <- (Al<=0.7, ID<=9, Na<=0.4, Si<=1) [RHS<=1]` | #17052, #17069, #17240, #17338, #17454, #17487 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #17055, #17062, #17264 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17257 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.2) [RHS<=1]` | #17063, #17480 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17521 `Ba <- (Al<=0.8, ID<=2, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17064, #17511 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17503 `Ba <- (Al<=0.8, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17088, #17106 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17293 `Ba <- (Al<=1.1, K<=0, Si<=0) [RHS<=1]` | #17091, #17386 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17157 `Ba <- (K<=0, Na<=1.2, Si<=0) [RHS<=1]` | #17093, #17387, #17510, #17571 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17295, #17400 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17520 `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | #17119, #17169, #17170, #17179, #17182, #17195, #17373, #17377, #17380 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #17290 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #17147, #17309, #17564 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17220 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #17148, #17272, #17478, #17534 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17149 `Ba <- (Al<=0.1, ID<=10, Mg<=1.2) [RHS<=1]` | #17527, #17528, #17551 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17263 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.2) [RHS<=1]` | #17151 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17153 `Ba <- (K<=1.2, Na<=0.4, Si<=0) [RHS<=1]` | #17333 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17155 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #17313, #17334 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17563 `Ba <- (Ca<=0, Na<=1, Si<=0.1) [RHS<=1]` | #17172, #17200 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17410 `Ba <- (ID<=8, K<=0.1, Mg<=1.2) [RHS<=1]` | #17187, #17211 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17561 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #17201, #17439, #17474 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17206 `Ba <- (Al<=0, Ca<=2, Mg<=1.2, Si<=0.5) [RHS<=1]` | #17508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17207 `Ba <- (Al<=0, Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #17494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17294 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #17214, #17319, #17440 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17219 `Ba <- (Al<=0.1, ID<=10, K<=0.2) [RHS<=1]` | #17408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17429 `Ba <- (ID<=9, K<=0.1, Na<=1.2) [RHS<=1]` | #17221, #17282, #17342, #17475, #17530 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17225 `Ba <- (Al<=0.4, Ca<=3, ID<=4, Na<=0.6) [RHS<=1]` | #17226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17431 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #17237, #17488, #17489 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17401 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #17253 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #17357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17577 `Ba <- (Ca<=1, ID<=3, Na<=0.6) [RHS<=1]` | #17280, #17299, #17428 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #17403, #17485 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17512 `Ba <- (Ca<=2, ID<=7, Mg<=0.3, Si<=0.3) [RHS<=1]` | #17304, #17523 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17344 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #17483 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17353 `Ba <- (Al<=0, Ca<=1, Mg<=1.2, Type<=5) [RHS<=1]` | #17442, #17496, #17517 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17513 `Ba <- (Ca<=1, ID<=7, Mg<=0.3, Si<=1.2) [RHS<=1]` | #17522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17593 `Ba <- (Al<=0, ID<=12, Na<=0.5) [RHS<=0]` | #17677, #17701, #17740, #17794, #17880 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #17868 `Ba <- (Al<=0.3, ID<=2, Na<=0.5, Si<=0.1) [RHS<=0]` | #17596, #17597, #17612, #17805 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #17869 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #17598, #17672, #17734 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17665 `Ba <- (Al<=0.2, ID<=8, K<=1.2, Na<=0.8, Si<=0.1) [RHS<=0]` | #17599, #17666, #17670, #17694, #17730, #17731, #17733, #17735, #17786, #17856 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #17602 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #17762, #17766 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17603 `Ba <- (Al<=0, Na<=0, Si<=0.6) [RHS<=0]` | #17627, #17646, #17765 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17604 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #17618, #17715, #17729, #17779, #17818, #17838, #17840 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #17609 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #17644, #17760, #17761 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17849 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #17610, #17634, #17635, #17682, #17684, #17809, #17843, #17890 | condizione ridondante × 8 |
| RHS=Ba, soglia 0 | #17704 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #17611, #17650 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17614 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #17775, #17776 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17619 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #17841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17620 `Ba <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #17837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17621 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #17723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17622 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #17712, #17722 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17624 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #17714 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17632 `Ba <- (Al<=0.2, ID<=12, K<=1.2, Na<=0) [RHS<=0]` | #17633, #17656, #17858, #17859, #17874 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17636 `Ba <- (Al<=0.1, ID<=12, K<=0.7, Na<=0.1) [RHS<=0]` | #17678, #17857 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #17703 `Ba <- (Al<=0, Ca<=1, ID<=3) [RHS<=0]` | #17637, #17638, #17659, #17660, #17673, #17674, #17698, #17699, #17737, #17790, #17793, #17799, #17800, #17846, #17847, #17850, #17851, #17878, #17885 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17645 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #17759, #17879 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17652 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #17690, #17693, #17696, #17788 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #17657 `Ba <- (Al<=0.1, ID<=12, K<=1.2, Mg<=1.2, Na<=0.1) [RHS<=0]` | #17736, #17798 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17658 `Ba <- (Al<=0.1, ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0]` | #17664, #17685, #17886 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17848 `Ba <- (Al<=0, ID<=12, K<=0.3) [RHS<=0]` | #17661, #17662, #17675, #17676, #17738, #17739, #17791, #17792, #17801, #17811, #17812, #17813, #17814, #17845, #17884 | condizione ridondante × 15 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17667, #17668, #17689, #17692, #17695, #17732, #17787, #17855, #17863 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17806 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.8) [RHS<=0]` | #17671, #17697 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17781 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #17687, #17688, #17707, #17783, #17833, #17852, #17853, #17854 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #17705 `Ba <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #17822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17711 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #17718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17750, #17866, #17873 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17747 `Ba <- (Al<=0, Ca<=1, K<=0.2, Mg<=0.9) [RHS<=0]` | #17746, #17755, #17888 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #17871 `Ba <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0]` | #17795 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17797 `Ba <- (Al<=0.6, ID<=1, Mg<=0.2, Si<=0.1) [RHS<=0]` | #17810, #17883 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 1 | #17897 `Fe <- (RI<=1.2) [RHS<=1]` | #17892, #17894, #17896, #17898, #17900 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #18015 `Fe <- (Al<=0.2, ID<=11, K<=0.7) [RHS<=0]` | #17902, #17982, #17991, #18016, #18139 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18010 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #17903, #18062, #18091 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18009 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #17904, #17953, #18018, #18079 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #18102, #18164 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17906 `Fe <- (Al<=0.7, ID<=4, Na<=0.5) [RHS<=0]` | #18168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17907 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #17908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17909 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #17913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17912 `Fe <- (Al<=1.2, Na<=0.3, Si<=0.2) [RHS<=0]` | #17999, #18153 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17940 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #17914, #17927, #17944, #17945 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17915 `Fe <- (Al<=1.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #17996, #18152 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17917 `Fe <- (Mg<=0.1, Na<=1.2) [RHS<=0]` | #18113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17980 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17919 `Fe <- (Mg<=1.2, Si<=0.1, Type<=2) [RHS<=0]` | #17930, #17942, #17947, #18131 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17920 `Fe <- (Mg<=1.2, Si<=0.4, Type<=0) [RHS<=0]` | #17929, #18132 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17921, #17925, #17943, #17974, #18005, #18019, #18021, #18041, #18054, #18104 | condizione ridondante × 10 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17922, #17950, #17995, #18014, #18047, #18093, #18095, #18112 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17941 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #17928, #17946 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18050 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #17931, #18085 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17938 `Fe <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0]` | #17932, #17933, #17937, #17977, #18096, #18151, #18155 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #17934 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #17986 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17935 `Fe <- (Ca<=1, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=0]` | #18087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18039 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #17948 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18081 `Fe <- (ID<=7, K<=0.7, Mg<=1.2) [RHS<=0]` | #17949, #17990, #17993 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17951 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #17958, #18057, #18127 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18119 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #17952, #18017, #18028, #18121, #18165 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17954, #17962, #17976, #17978, #17987, #18003, #18022, #18031, #18107, #18115, #18130, #18133, #18134, #18147, #18148, #18149 | condizione ridondante × 16 |
| RHS=Fe, soglia 0 | #17955 `Fe <- (Ca<=0, K<=0.7, Si<=0.3, Type<=3) [RHS<=0]` | #17963, #17965, #17985, #18006, #18105, #18111, #18116 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18128 `Fe <- (Ca<=2, ID<=9, Si<=0.6, Type<=0) [RHS<=0]` | #17956, #17957, #17960, #17971, #18024, #18025, #18103, #18122, #18123, #18126, #18144, #18173 | sbilanciata × 9; condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17972 `Fe <- (Ca<=2, ID<=12, Na<=1.1, Si<=0.4) [RHS<=0]` | #17959, #17961, #18023, #18046, #18142 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #17966 `Fe <- (Al<=0.7, Ca<=1, Na<=0, Si<=1.2) [RHS<=0]` | #17967, #18004, #18032, #18082, #18099 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17969 `Fe <- (Ca<=1, ID<=9, Na<=0.8, Si<=1.2) [RHS<=0]` | #17968 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18086 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #17970, #18045 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18171 `Fe <- (ID<=12, Na<=0.4, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18075, #18083 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17979, #18117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17988, #18059, #18069, #18138 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #17989 `Fe <- (Al<=0.4, K<=0.1, Mg<=1.2, Si<=1.2) [RHS<=0]` | #18013, #18097, #18106, #18108 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17992 `Fe <- (Al<=0.4, ID<=6, Mg<=1.2) [RHS<=0]` | #18030 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #18026, #18145 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #17997, #18053 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18002 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #18146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18007 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #18070 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18008 `Fe <- (Al<=0, ID<=12) [RHS<=0]` | #18159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18011 `Fe <- (Al<=0.7, ID<=1) [RHS<=0]` | #18055, #18080 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18163 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #18027 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18040 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #18089, #18174 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18042 `Fe <- (Al<=0.4, K<=0, Si<=1.2) [RHS<=0]` | #18044, #18052 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #18051, #18124, #18143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #18136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18067, #18135 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18071 `Fe <- (Al<=0.2, ID<=12, Si<=0.5) [RHS<=0]` | #18073, #18141 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18078 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #18101, #18118, #18120 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18084 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #18172 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18090 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #18140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18169 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #18125 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18129 `Fe <- (Al<=0.4, K<=0, Na<=1.2) [RHS<=0]` | #18157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #18179 `Type <- (Ca<=12) [RHS<=6]` | #18177, #18181, #18182, #18183, #18184 | sbilanciata × 5 |
| RHS=Type, soglia 6 | #18178 `Type <- (Na<=1.2) [RHS<=6]` | #18180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #18185 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #18187, #18193, #18196, #18199 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #18195 `Type <- (Ba<=0, Na<=0.1, Si<=0.2) [RHS<=5]` | #18186, #18197, #18200 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #18194 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #18201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #18209 `Type <- (Ca<=0, Mg<=0.4, Na<=0) [RHS<=4]` | #18203, #18204, #18205, #18207, #18208, #18211, #18212, #18213, #18214, #18215, #18216, #18217, #18218, #18219, #18220, #18221 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 3 | #18224 `Type <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=3]` | #18222, #18226 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #18231 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #18228, #18229, #18232, #18233, #18234, #18235, #18236, #18237, #18238, #18239, #18241, #18242, #18243, #18244, #18246, #18247, #18248, #18251, #18252, #18254, #18256, #18259, #18260, #18262, #18263, #18264, #18265, #18266, #18267, #18268, #18270, #18271, #18272, #18273, #18274, #18275, #18278, #18279, #18280, #18281, #18282, #18284, #18285, #18286, #18287, #18288, #18290, #18291, #18292, #18295, #18297, #18298, #18300, #18301, #18302, #18304, #18305 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18350 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18409 `Type <- (Al<=1, ID<=3, Si<=1.2) [RHS<=1]` | #18309, #18327, #18352 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #18310 `Type <- (Al<=1.2, ID<=7, Na<=0.5) [RHS<=1]` | #18329, #18344, #18455 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #18330 `Type <- (ID<=8, K<=1.2, Na<=0.3) [RHS<=1]` | #18311, #18345, #18432, #18446 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18312 `Type <- (Al<=0.9, ID<=8, Na<=0.4) [RHS<=1]` | #18336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18340 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #18313, #18328, #18343 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18314 `Type <- (Al<=1.2, ID<=3, Na<=0.8) [RHS<=1]` | #18332, #18346, #18434, #18454 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18315 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #18316, #18320, #18323, #18333, #18347, #18436, #18452, #18459 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18417, #18440, #18442 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18318 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #18319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18384 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #18324, #18357 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18365 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #18325, #18358, #18370, #18435 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #18331 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #18371, #18431 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18368, #18394, #18410, #18426, #18439, #18449 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18339 `Type <- (Ca<=1, ID<=9, K<=0.3, Na<=0.5) [RHS<=1]` | #18361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18406 `Type <- (Al<=1.2, ID<=1) [RHS<=1]` | #18341, #18364, #18385, #18420 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18351 `Type <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.7, Si<=1.2) [RHS<=1]` | #18381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18353 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #18411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18355 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #18396 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18359 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #18367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18360 `Type <- (Ca<=1, ID<=9, Na<=0.6, Si<=0.4) [RHS<=1]` | #18366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18362, #18380, #18424 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18373 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #18392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18408 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #18377, #18388 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18378 `Type <- (Al<=0.4, ID<=12, K<=0, Na<=0.5) [RHS<=1]` | #18393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18383 `Type <- (ID<=2, K<=0.3) [RHS<=1]` | #18404, #18430 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18395 `Type <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.6) [RHS<=1]` | #18398 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18402 `Type <- (Al<=0.4, ID<=12, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #18399, #18401 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18419 `Type <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.4) [RHS<=1]` | #18400 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18415 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #18429, #18445 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18421 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #18425 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18450 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #18437 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18460 `Type <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=0]` | #18496, #18579, #18610, #18626, #18629, #18634, #18638, #18648, #18656, #18694, #18704, #18712, #18723, #18738 | condizione ridondante × 7; sbilanciata × 7 |
| RHS=Type, soglia 0 | #18628 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #18461, #18739 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #18706 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #18462, #18465, #18468, #18469, #18472, #18474, #18479, #18489, #18507, #18510, #18511, #18512, #18513, #18515, #18516, #18517, #18518, #18519, #18521, #18523, #18524, #18525, #18526, #18529, #18532, #18534, #18535, #18543, #18545, #18546, #18548, #18551, #18552, #18553, #18557, #18558, #18559, #18560, #18562, #18563, #18565, #18568, #18570, #18571, #18572, #18573, #18587, #18590, #18591, #18592, #18601, #18607, #18608, #18609, #18614, #18616, #18617, #18618, #18620, #18622, #18623, #18624, #18632, #18640, #18641, #18642, #18653, #18658, #18660, #18662, #18663, #18666, #18667, #18680, #18684, #18686, #18687, #18688, #18689, #18690, #18691, #18692, #18695, #18696, #18697, #18699, #18703, #18705, #18709, #18711, #18713, #18719, #18720, #18722, #18725, #18730, #18734, #18735, #18737, #18742 | condizione ridondante × 100 |
| RHS=Type, soglia 0 | #18520 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #18463, #18464, #18630, #18639 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18466 `Type <- (Al<=1.2, ID<=2, Na<=0.2) [RHS<=0]` | #18613, #18633, #18743 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18490 `Type <- (ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #18467, #18470, #18567, #18736 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18476 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18471, #18477, #18484, #18485, #18491, #18492, #18508, #18729 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18475 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18483, #18500, #18599 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18740 `Type <- (Ca<=1, ID<=3, Na<=0.2) [RHS<=0]` | #18478, #18486, #18504, #18714 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18612 `Type <- (ID<=2, Mg<=0, Na<=0.7) [RHS<=0]` | #18493, #18494, #18495, #18509, #18530, #18538, #18539, #18540, #18541, #18542, #18544, #18547, #18549, #18550, #18561, #18577, #18578, #18584, #18585, #18594, #18595, #18604, #18605, #18606, #18615, #18643, #18644, #18645, #18646, #18654, #18655, #18665, #18670, #18677, #18678, #18679, #18681, #18682, #18683, #18685, #18721, #18733 | condizione ridondante × 42 |
| RHS=Type, soglia 0 | #18497 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.2) [RHS<=0]` | #18580, #18726, #18728 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #18499 `Type <- (ID<=5, K<=0, Mg<=0.1, Na<=1.2) [RHS<=0]` | #18581, #18727 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18501 `Type <- (ID<=6, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0]` | #18602, #18732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #18502 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=1.2) [RHS<=0]` | #18625 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18528 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #18503, #18533, #18693 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #18531 `Type <- (Ca<=2, ID<=4, K<=0, Mg<=0.2, Si<=0.1) [RHS<=0]` | #18554, #18556, #18566, #18569, #18619 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #18635 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #18564, #18657, #18701 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18583 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #18582 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18717 `Type <- (ID<=2, Na<=0.2, Si<=1.2) [RHS<=0]` | #18596, #18600, #18741 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18597 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18647, #18710, #18731 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18716 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #18650, #18659 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18715 `Type <- (ID<=5, Na<=0.1, Si<=0.7) [RHS<=0]` | #18718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ca, soglia RHS=10) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10755 | `Ca <- (Si<=1.2) [RHS<=10]` | 1474 |
| 10756 | `Ca <- (K<=1.2) [RHS<=10]` | 1713 |

Copertura: Cov(A→B) = 99.61%, Cov(B→A) = 78.69%; il minimo è 78.69%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 9231 regole riduce il termine quadratico di circa **4.1 volte** ((18747/9231)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5391 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_2/soglia_12/rfd_potate_glass_86_2_soglia_12.csv`
